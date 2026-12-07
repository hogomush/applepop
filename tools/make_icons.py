"""사과 팝 앱 아이콘 생성 스크립트.

사용법 (저장소 최상위 폴더에서):
    pip install pillow
    python tools/make_icons.py .

icon-180.png(아이폰 홈 화면), icon-192.png, icon-512.png 를 만듭니다.
아이콘을 바꾼 뒤에는 sw.js 의 VERSION 도 올려야 합니다.
"""
import sys
from PIL import Image, ImageDraw

out = sys.argv[1] if len(sys.argv) > 1 else "."
BG = (232, 238, 223)
APPLE = (217, 83, 63)
LEAF = (95, 154, 60)


def make(size, path):
    s = 4  # 4배로 그린 뒤 줄여서 가장자리를 부드럽게
    S = size * s
    im = Image.new("RGB", (S, S), BG)
    d = ImageDraw.Draw(im)
    # 안드로이드 maskable 안전 영역(가운데 80%) 안에 사과 2개가 짝을 이룬 모습
    r = S * 0.135
    for cx, cy in ((S * 0.34, S * 0.56), (S * 0.66, S * 0.56)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=APPLE)
        lx, ly = cx + r * 0.4, cy - r * 0.95
        leaf = Image.new("RGBA", (int(r * 0.9), int(r * 0.38)), (0, 0, 0, 0))
        ImageDraw.Draw(leaf).ellipse([0, 0, leaf.width - 1, leaf.height - 1], fill=LEAF)
        leaf = leaf.rotate(35, expand=True)
        im.paste(leaf, (int(lx - leaf.width / 2), int(ly - leaf.height / 2)), leaf)
    # 두 사과를 감싸는 네모 (끌어서 고르는 모양)
    pad = S * 0.04
    d.rounded_rectangle([S * 0.34 - r - pad, S * 0.56 - r * 1.45 - pad, S * 0.66 + r + pad, S * 0.56 + r + pad],
                        radius=S * 0.05, outline=(31, 157, 85), width=int(S * 0.022))
    im.resize((size, size), Image.LANCZOS).save(path)


for n in (180, 192, 512):
    make(n, f"{out}/icon-{n}.png")
print("ok")
