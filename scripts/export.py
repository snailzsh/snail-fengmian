"""Usage: python3 export.py <cover.png> <dest.jpg>   独占转 JPG（质量 92，不覆盖已有文件）
所有读写路径必须位于本次授权根目录（FENGMIAN_WORK_ROOT 或当前工作目录）内，拒绝符号链接越界。
"""
import sys, os, io
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _pathguard import get_work_root, resolve_input_file, resolve_new_output_file, open_exclusive

if len(sys.argv) != 3:
    print(__doc__); sys.exit(1)

root = get_work_root()
src = resolve_input_file(sys.argv[1], root=root)
dst = resolve_new_output_file(sys.argv[2], root=root, auto_version=False)
buf = io.BytesIO()
Image.open(src).convert('RGB').save(buf, format='JPEG', quality=92)
with open_exclusive(dst, binary=True) as f:
    f.write(buf.getvalue())
print(dst)
