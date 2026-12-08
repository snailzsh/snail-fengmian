"""Path safety, local-file enforcement, exclusive creation, and log redaction for snail-fengmian scripts."""
import os
import re
import stat
import sys

_PROTO_RE = re.compile(r'^[a-zA-Z][a-zA-Z0-9+.-]*://|^(?:http|https|rtsp|rtmp|rtmps|ftp|ftps|sftp|tcp|udp|mms|mmsh|hls|concat|pipe|data|subfile|crypto|fd):', re.I)
_SECRET_RE = re.compile(r'(?i)(bearer\s+[a-z0-9._\-+/=]{8,}|sk-[a-z0-9_\-]{12,}|(?:api[_-]?key|token|secret|password|cookie)\s*[:=]\s*\S+)')
_HOME_RE = re.compile(r'(?:/Users/[^/\s"\']+|/home/[^/\s"\']+|[A-Za-z]:\\Users\\[^\\\s"\']+)')
_EMAIL_RE = re.compile(r'[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}')


def get_work_root():
    raw = os.environ.get("FENGMIAN_WORK_ROOT") or os.getcwd()
    if not os.path.isdir(raw):
        raise ValueError(f"授权根目录不存在: {raw}")
    return os.path.realpath(raw)


def _check_not_url(raw_path):
    if not raw_path or "\x00" in raw_path or raw_path == "-":
        raise ValueError("拒绝空路径、非法字符或标准输入伪路径")
    if _PROTO_RE.match(raw_path):
        raise ValueError(f"拒绝网络或非本地协议路径: {raw_path}")


def _ensure_within_root(abs_path, root):
    real = os.path.realpath(abs_path)
    if os.path.commonpath([root, real]) != root:
        raise ValueError(f"路径越界（超出本次授权根目录）: {abs_path}")
    # Walk from root down to abs_path and reject symlinks escaping root
    cur = abs_path
    while True:
        if os.path.islink(cur):
            target_real = os.path.realpath(cur)
            if os.path.commonpath([root, target_real]) != root:
                raise ValueError(f"拒绝指向授权根目录外的符号链接: {cur}")
        parent = os.path.dirname(cur)
        if parent == cur or os.path.realpath(cur) == root:
            break
        cur = parent
    return real


def resolve_input_file(raw_path, root=None):
    """Resolve an existing local regular file strictly inside the authorized root."""
    root = root or get_work_root()
    _check_not_url(raw_path)
    abs_p = os.path.abspath(raw_path if os.path.isabs(raw_path) else os.path.join(root, raw_path))
    if os.path.islink(abs_p):
        raise ValueError(f"拒绝符号链接输入: {raw_path}")
    real = _ensure_within_root(abs_p, root)
    st = os.lstat(real)
    if not stat.S_ISREG(st.st_mode):
        raise ValueError(f"输入必须是本地普通文件: {raw_path}")
    return real


def resolve_dir_in_root(raw_path, root=None, create=False):
    """Resolve a directory strictly inside the authorized root (no symlink escape)."""
    root = root or get_work_root()
    _check_not_url(raw_path)
    abs_p = os.path.abspath(raw_path if os.path.isabs(raw_path) else os.path.join(root, raw_path))
    if os.path.islink(abs_p):
        raise ValueError(f"拒绝符号链接目录: {raw_path}")
    real = _ensure_within_root(abs_p, root)
    if os.path.exists(real):
        if not os.path.isdir(real):
            raise ValueError(f"目标路径不是目录: {raw_path}")
    elif create:
        os.makedirs(real, mode=0o700, exist_ok=True)
    else:
        raise ValueError(f"目录不存在: {raw_path}")
    return real


def resolve_new_output_file(raw_path, root=None, auto_version=False):
    """Resolve a non-existing output file strictly inside root; never follow symlink or overwrite."""
    root = root or get_work_root()
    _check_not_url(raw_path)
    abs_p = os.path.abspath(raw_path if os.path.isabs(raw_path) else os.path.join(root, raw_path))
    if os.path.islink(abs_p):
        raise ValueError(f"拒绝写入符号链接目标: {raw_path}")
    parent = os.path.dirname(abs_p)
    parent_real = resolve_dir_in_root(parent, root=root, create=True)
    base = os.path.basename(abs_p)
    if base in ("", ".", ".."):
        raise ValueError(f"无效输出文件名: {raw_path}")
    cand = os.path.join(parent_real, base)
    if os.path.lexists(cand):
        if not auto_version:
            raise FileExistsError(f"拒绝覆盖已有文件，请指定新文件名: {cand}")
        stem, ext = os.path.splitext(base)
        n = 2
        while True:
            cand = os.path.join(parent_real, f"{stem}-v{n}{ext}")
            if not os.path.lexists(cand):
                break
            n += 1
    return cand


def open_exclusive(path, binary=True, mode=0o600):
    """Open a file exclusively with O_CREAT|O_EXCL so existing files are never overwritten."""
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    fd = os.open(path, flags, mode)
    return os.fdopen(fd, "wb" if binary else "w", encoding=None if binary else "utf-8")


def atomic_link_exclusive(src_tmp, dst_path):
    """Atomically place src_tmp at dst_path without ever overwriting dst_path."""
    os.link(src_tmp, dst_path)
    os.unlink(src_tmp)


def redact_text(text):
    text = _SECRET_RE.sub("[REDACTED]", text)
    text = _HOME_RE.sub("<USER_HOME>", text)
    text = _EMAIL_RE.sub("<EMAIL>", text)
    return text


def verify_redacted(text):
    if _SECRET_RE.search(text) or _HOME_RE.search(text) or _EMAIL_RE.search(text):
        raise ValueError("脱敏校验未通过：仍检测到疑似敏感字段或路径")


def redact_export_exclusive(src_raw, dst_path):
    raw = open(src_raw, "r", encoding="utf-8", errors="replace").read()
    clean = redact_text(raw)
    verify_redacted(clean)
    with open_exclusive(dst_path, binary=False, mode=0o600) as f:
        f.write(clean)


def detect_self_contained_video(path):
    """Verify container magic bytes for self-contained local video formats before invoking ffprobe/ffmpeg."""
    with open(path, "rb") as f:
        head = f.read(256)
    if len(head) >= 12 and head[4:8] == b"ftyp":
        return "mp4"
    if len(head) >= 4 and head[:4] == b"\x1a\x45\xdf\xa3":
        return "matroska"
    if len(head) >= 12 and head[:4] == b"RIFF" and head[8:12] == b"AVI ":
        return "avi"
    if len(head) >= 189 and head[0] == 0x47 and head[188] == 0x47:
        return "mpegts"
    raise ValueError("拒绝非自包含或魔数不匹配的视频文件（仅允许真实 mp4/mov、mkv/webm、avi、mpegts）")


def _cli():
    if len(sys.argv) < 3:
        sys.exit("usage: _pathguard.py <input-file|dir|dir-create|new-file|new-file-ver|video-format|redact-export|atomic-place> <args...>")
    cmd = sys.argv[1]
    try:
        if cmd == "input-file":
            print(resolve_input_file(sys.argv[2]))
        elif cmd == "dir":
            print(resolve_dir_in_root(sys.argv[2], create=False))
        elif cmd == "dir-create":
            print(resolve_dir_in_root(sys.argv[2], create=True))
        elif cmd == "new-file":
            print(resolve_new_output_file(sys.argv[2], auto_version=False))
        elif cmd == "new-file-ver":
            print(resolve_new_output_file(sys.argv[2], auto_version=True))
        elif cmd == "video-format":
            p = resolve_input_file(sys.argv[2])
            print(detect_self_contained_video(p))
        elif cmd == "redact-export":
            src = resolve_input_file(sys.argv[2])
            dst = resolve_new_output_file(sys.argv[3], auto_version=True)
            redact_export_exclusive(src, dst)
            print(dst)
        elif cmd == "atomic-place":
            src = resolve_input_file(sys.argv[2])
            dst = resolve_new_output_file(sys.argv[3], auto_version=False)
            atomic_link_exclusive(src, dst)
            print(dst)
        else:
            raise ValueError(f"未知子命令: {cmd}")
    except Exception as e:
        print(f"路径安全校验失败: {e}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    _cli()
