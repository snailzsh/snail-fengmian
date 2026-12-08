#!/usr/bin/env bash
# Usage: generate.sh <task_dir containing prompt.txt> [reference images...]
# 用官方 Codex CLI 在仅含已授权素材的独立临时沙箱目录中出 cover.png
# （调用前必须先经用户明确确认处理方、发送素材、预计张数与费用消耗）。
# 环境变量（可选）：
#   FENGMIAN_WORK_ROOT    本次授权根目录（未设时默认当前工作目录）
#   FENGMIAN_CODEX_MODEL  指定模型名
#   FENGMIAN_CODEX_EFFORT 推理强度（默认 low）
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
GUARD="$SCRIPT_DIR/_pathguard.py"

command -v codex >/dev/null || { echo "未检测到 Codex CLI（可改交 prompt.txt 自行生图，或安装官方 @openai/codex 并 codex login）" >&2; exit 2; }
[ $# -ge 1 ] || { echo "usage: $0 <task_dir> [reference images...]" >&2; exit 1; }

D="$(python3 "$GUARD" dir "$1")"; shift
PROMPT_FILE="$(python3 "$GUARD" input-file "$D/prompt.txt")"

SRC_IMGS=()
for f in "$@"; do
  SRC_IMGS+=("$(python3 "$GUARD" input-file "$f")")
done

# 拒绝符号链接 cover.png；独占归档已有旧图，不覆盖任何历史版本
if [ -L "$D/cover.png" ]; then
  echo "路径安全校验失败: 拒绝符号链接 cover.png" >&2; exit 2
fi
if [ -f "$D/cover.png" ]; then
  BACKUP="$(python3 "$GUARD" new-file-ver "$D/cover-v1.png")"
  python3 "$GUARD" atomic-place "$D/cover.png" "$BACKUP" >/dev/null
fi

# 创建 0700 独立临时沙箱目录：仅拷贝本次已授权的 prompt.txt 与参考图，退出自动销毁
STAGE_DIR="$(mktemp -d "$D/.codex-stage.XXXXXX")"
chmod 700 "$STAGE_DIR"
trap 'rm -rf "$STAGE_DIR"' EXIT

cp -p "$PROMPT_FILE" "$STAGE_DIR/prompt.txt"
STAGE_IMGS=()
idx=1
for src in "${SRC_IMGS[@]}"; do
  ext="${src##*.}"
  dst="$STAGE_DIR/ref_${idx}.${ext}"
  cp -p "$src" "$dst"
  STAGE_IMGS+=("$dst")
  idx=$((idx + 1))
done

# 原始日志仅留在临时沙箱内（退出自动销毁），绝不直接暴露到任务目录
RAW_LOG="$STAGE_DIR/raw.log"
: > "$RAW_LOG"
chmod 600 "$RAW_LOG"

ARGS=(exec --skip-git-repo-check -s workspace-write -C "$STAGE_DIR" -c "model_reasoning_effort=\"${FENGMIAN_CODEX_EFFORT:-low}\"")
[ -n "${FENGMIAN_CODEX_MODEL:-}" ] && ARGS+=(-m "$FENGMIAN_CODEX_MODEL")
ARGS+=(-)
[ ${#STAGE_IMGS[@]} -gt 0 ] && ARGS+=(-i "${STAGE_IMGS[@]}")   # -i 必须放最后

# 使用 env -i 精简子进程环境变量（仅保留运行与 Codex 登录态所需基础变量）
CODEX_BIN="$(command -v codex)"
set +e
(
  cd "$STAGE_DIR" && env -i \
    PATH="${PATH:-/usr/bin:/bin}" \
    HOME="${HOME:-}" \
    TMPDIR="$STAGE_DIR" \
    TERM="${TERM:-dumb}" \
    LANG="${LANG:-C.UTF-8}" \
    LC_ALL="${LC_ALL:-C.UTF-8}" \
    "$CODEX_BIN" "${ARGS[@]}" < "$STAGE_DIR/prompt.txt" > "$RAW_LOG" 2>&1
)
RC=$?
set -e

# 严格校验脱敏：仅在脱敏与二次复检全部通过时才独占写出日志，绝不忽略脱敏失败
LOG_SAVED=""
if LOG_OUT="$(python3 "$GUARD" redact-export "$RAW_LOG" "$D/codex-run.log" 2>/dev/null)"; then
  LOG_SAVED="$(basename "$LOG_OUT")"
fi

if [ "$RC" -eq 0 ] && [ -f "$STAGE_DIR/cover.png" ] && [ ! -L "$STAGE_DIR/cover.png" ]; then
  FINAL_OUT="$(python3 "$GUARD" atomic-place "$STAGE_DIR/cover.png" "$D/cover.png")"
  python3 -c "import sys;from PIL import Image;p=sys.argv[1];im=Image.open(p);print(p,im.size)" "$FINAL_OUT" 2>/dev/null || echo "$FINAL_OUT"
  if [ -n "$LOG_SAVED" ]; then
    echo "经校验的脱敏运行日志: $LOG_SAVED（留存于任务目录，用完可自行删除）"
  else
    echo "运行日志未通过脱敏复检，已自动丢弃未保存。"
  fi
else
  # 失败时仅显示通用诊断，绝不回显原始日志内容，也不宣称未校验日志已脱敏
  echo "未能生成 cover.png。请检查 Codex 登录态、额度与网络状态，或直接使用 prompt.txt 自行生图。" >&2
  exit 1
fi
