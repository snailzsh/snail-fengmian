#!/usr/bin/env bash
# Usage:
#   extract_frames.sh <local_video> <out_dir> [interval_sec=6]   -> 独占输出 contact.jpg（6 列网格）
#   extract_frames.sh <local_video> <out_dir> -t 30 36 ...       -> 独占输出 f30.png f36.png（全分辨率单帧）
# 安全边界：
#   1. 仅允许位于本次授权根目录（FENGMIAN_WORK_ROOT 或当前工作目录）内的本地普通文件，拒绝符号链接越界与网络媒体协议；
#   2. 严格仅放行自包含单文件视频容器（mp4/m4v/mov 强制 -enable_drefs 0 禁用外部文件引用；mkv/webm；avi；ts），
#      显式锁定 -f 解复用器与 -protocol_whitelist file，阻断媒体解析中的附带本地文件读取；
#   3. 全部输出通过临时目录原子硬链独占落盘，永不覆盖已有文件。
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
GUARD="$SCRIPT_DIR/_pathguard.py"

[ $# -ge 2 ] || { echo "usage: $0 <local_video> <out_dir> [interval|-t sec...]" >&2; exit 1; }
V="$(python3 "$GUARD" input-file "$1")"
O="$(python3 "$GUARD" dir-create "$2")"
shift 2

# 1. 扩展名白名单 + 容器魔数预检（在调用 ffprobe/ffmpeg 之前即拦截伪装成视频的 m3u8/concat/文本播放列表）
EXT="$(printf '%s' "${V##*.}" | tr '[:upper:]' '[:lower:]')"
case "$EXT" in
  mp4|m4v|mov|mkv|webm|avi|ts) ;;
  *) echo "拒绝非自包含或不支持的视频扩展名: .$EXT（仅允许 mp4/m4v/mov/mkv/webm/avi/ts）" >&2; exit 2 ;;
esac

MAGIC_FMT="$(python3 "$GUARD" video-format "$V")"
DEMUX_ARGS=()
case "$MAGIC_FMT" in
  mp4)      DEMUX_ARGS=(-f mov,mp4,m4a,3gp,3g2,mj2 -enable_drefs 0) ;;
  matroska) DEMUX_ARGS=(-f matroska) ;;
  avi)      DEMUX_ARGS=(-f avi) ;;
  mpegts)   DEMUX_ARGS=(-f mpegts) ;;
  *) echo "拒绝非自包含容器格式: $MAGIC_FMT" >&2; exit 2 ;;
esac

TMP_DIR="$(mktemp -d "$O/.extract-tmp.XXXXXX")"
chmod 700 "$TMP_DIR"
trap 'rm -rf "$TMP_DIR"' EXIT

if [ "${1:-}" = "-t" ]; then
  shift
  [ $# -ge 1 ] || { echo "请至少提供一个时间点（秒）" >&2; exit 1; }
  for t in "$@"; do
    [[ "$t" =~ ^[0-9]+([.][0-9]+)?$ ]] || { echo "非法时间点: $t" >&2; exit 2; }
    DEST="$(python3 "$GUARD" new-file-ver "$O/f$t.png")"
    TMP_OUT="$TMP_DIR/frame.png"
    rm -f "$TMP_OUT"
    ffmpeg -nostdin -v error -protocol_whitelist file "${DEMUX_ARGS[@]}" -ss "$t" -i "$V" -frames:v 1 -n "$TMP_OUT"
    python3 "$GUARD" atomic-place "$TMP_OUT" "$DEST"
  done
  exit 0
fi

N="${1:-6}"
[[ "$N" =~ ^[0-9]+([.][0-9]+)?$ ]] || { echo "非法抽帧间隔: $N" >&2; exit 2; }
D="$(ffprobe -v error -protocol_whitelist file "${DEMUX_ARGS[@]}" -show_entries format=duration -of csv=p=0 "$V")"
R="$(python3 -c "import math,sys;print(max(1,math.ceil(float(sys.argv[1])/float(sys.argv[2])/6)))" "$D" "$N")"

DEST="$(python3 "$GUARD" new-file-ver "$O/contact.jpg")"
TMP_OUT="$TMP_DIR/contact.jpg"
# drawtext 需要 ffmpeg 带 freetype；没有就退回不带时间码
ffmpeg -nostdin -v error -protocol_whitelist file "${DEMUX_ARGS[@]}" -i "$V" -vf "fps=1/$N,scale=384:-1,drawtext=text='%{pts\:hms}':x=6:y=6:fontsize=18:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=6x$R" -frames:v 1 -n "$TMP_OUT" 2>/dev/null \
 || { rm -f "$TMP_OUT"; ffmpeg -nostdin -v error -protocol_whitelist file "${DEMUX_ARGS[@]}" -i "$V" -vf "fps=1/$N,scale=384:-1,tile=6x$R" -frames:v 1 -n "$TMP_OUT"; }
python3 "$GUARD" atomic-place "$TMP_OUT" "$DEST"
echo "$DEST  (every ${N}s, left→right, top→bottom)"
