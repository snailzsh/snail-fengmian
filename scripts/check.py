"""Usage:
  python3 check.py <cover.png> <ratio>                     量宽高比（如 3:4、4:3、16:9、21:9、9:16、1:1、2:3），独占生成 25% 缩略图
  python3 check.py --sheet <out.jpg> <img1> <label1> ...   独占拼对比图（不覆盖已有文件）
所有读写路径必须位于本次授权根目录（FENGMIAN_WORK_ROOT 或当前工作目录）内，拒绝符号链接越界。
"""
import sys, os, glob, io
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _pathguard import get_work_root, resolve_input_file, resolve_new_output_file, open_exclusive

CJK_FONTS = [
    '/System/Library/Fonts/STHeiti Medium.ttc', '/System/Library/Fonts/PingFang.ttc',
    '/System/Library/Fonts/Hiragino Sans GB.ttc',
    '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc', '/usr/share/fonts/noto-cjk/NotoSansCJK-Regular.ttc',
    '/usr/share/fonts/truetype/wqy/wqy-microhei.ttc', 'C:/Windows/Fonts/msyh.ttc',
] + glob.glob('/usr/share/fonts/**/*CJK*.tt[cf]', recursive=True)


def font(size):
    for p in CJK_FONTS:
        if os.path.exists(p):
            try: return ImageFont.truetype(p, size)
            except OSError: pass
    return ImageFont.load_default()


def save_image_exclusive(im, path, fmt, **kwargs):
    buf = io.BytesIO()
    im.save(buf, format=fmt, **kwargs)
    with open_exclusive(path, binary=True) as f:
        f.write(buf.getvalue())


if len(sys.argv) < 3:
    print(__doc__); sys.exit(1)

root = get_work_root()

if sys.argv[1] == '--sheet':
    if len(sys.argv) < 5 or (len(sys.argv) - 3) % 2 != 0:
        print(__doc__); sys.exit(1)
    out = resolve_new_output_file(sys.argv[2], root=root, auto_version=False)
    rest = sys.argv[3:]
    items = [(resolve_input_file(p, root=root), lab) for p, lab in zip(rest[::2], rest[1::2])]
    H, pad = 720, 24
    ims = [Image.open(p).convert('RGB') for p, _ in items]
    ims = [im.resize((int(im.width * H / im.height), H), Image.LANCZOS) for im in ims]
    S = Image.new('RGB', (pad + sum(im.width + pad for im in ims), H + pad * 2 + 60), (245, 243, 238))
    d = ImageDraw.Draw(S); f = font(34); x = pad
    for im, (_, lab) in zip(ims, items):
        S.paste(im, (x, pad)); d.text((x, H + pad + 12), lab, fill=(30, 30, 30), font=f); x += im.width + pad
    save_image_exclusive(S.convert('RGB'), out, 'JPEG', quality=90)
    print(out, S.size); sys.exit(0)

p = resolve_input_file(sys.argv[1], root=root)
ratio = sys.argv[2]
a, b = map(float, ratio.split(':'))
if a <= 0 or b <= 0:
    print('无效比例:', ratio, file=sys.stderr); sys.exit(2)
im = Image.open(p); w, h = im.size
target = a / b; actual = w / h
err = abs(actual - target) / target
ok = err <= 0.03
print(f'{p}: {w}x{h}  actual {actual:.3f} vs target {ratio} ({target:.3f}, err {err*100:.1f}%)  {"OK 比例对" if ok else "WRONG 比例不对"}')
tp = resolve_new_output_file(os.path.splitext(p)[0] + '_thumb.png', root=root, auto_version=True)
save_image_exclusive(im.resize((max(1, w // 4), max(1, h // 4)), Image.LANCZOS), tp, 'PNG')
print('thumbnail（目视检查标题和主体能否一眼认出）:', tp)
sys.exit(0 if ok else 3)
