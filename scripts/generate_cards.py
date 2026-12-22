from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math
import json

ROOT = Path(__file__).resolve().parents[1]
W, H = 600, 900

FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"

def font(size):
    return ImageFont.truetype(FONT, size)

MAJOR = [
    "愚者", "魔術師", "女祭司", "皇后", "皇帝",
    "教皇", "戀人", "戰車", "力量", "隱者",
    "命運之輪", "正義", "倒吊人", "死神", "節制",
    "惡魔", "高塔", "星星", "月亮", "太陽",
    "審判", "世界"
]

SUITS = ["權杖", "聖杯", "寶劍", "錢幣"]

RANKS = [
    "一", "二", "三", "四", "五", "六", "七",
    "八", "九", "十", "侍者", "騎士", "皇后", "國王"
]

LENORMAND = [
    "騎士", "幸運草", "船", "房屋", "樹", "雲",
    "蛇", "棺材", "花束", "鐮刀", "鞭子", "鳥",
    "小孩", "狐狸", "熊", "星星", "鸛鳥", "狗",
    "高塔", "花園", "山", "道路", "老鼠", "心",
    "戒指", "書", "信", "男人", "女人", "百合",
    "太陽", "月亮", "鑰匙", "魚", "錨", "十字架"
]

MAJOR_SYMBOLS = [
    "✧", "∞", "☾", "♀", "♔", "✚", "♡", "♞",
    "♌", "✦", "◎", "⚖", "◇", "☠", "♒", "♑",
    "♜", "★", "☽", "☉", "♬", "⊕"
]

LENORMAND_SYMBOLS = [
    "♞", "♣", "⛵", "⌂", "♧", "☁", "∿", "▰",
    "❀", "☽", "≋", "♬", "✧", "◇", "♟", "★",
    "♩", "♘", "♜", "❁", "▲", "↗", "◌", "♥",
    "◎", "▤", "✉", "♂", "♀", "❀", "☉", "☾",
    "⚿", "♓", "⚓", "✚"
]

def centered(draw, xy, value, size, color):
    draw.text(
        xy, value, font=font(size),
        fill=color, anchor="mm"
    )

def star(draw, x, y, radius, color):
    points = []
    for i in range(8):
        a = -math.pi / 2 + i * math.pi / 4
        r = radius if i % 2 == 0 else radius * .25
        points.append((
            x + math.cos(a) * r,
            y + math.sin(a) * r
        ))
    draw.polygon(points, fill=color)

def base(light=False):
    bg = "#F5EFE2" if light else "#17151D"
    gold = "#A58A50" if light else "#D9C18D"
    ink = "#655133" if light else "#F4E7CC"

    image = Image.new("RGB", (W, H), bg)
    draw = ImageDraw.Draw(image)

    for inset, width in [(14, 3), (29, 2), (43, 1)]:
        draw.rounded_rectangle(
            (inset, inset, W-inset, H-inset),
            radius=18, outline=gold, width=width
        )

    for x, y in [
        (65, 65), (535, 65),
        (65, 835), (535, 835)
    ]:
        star(draw, x, y, 14, gold)

    for r in [170, 183, 200]:
        draw.ellipse(
            (300-r, 425-r, 300+r, 425+r),
            outline=gold, width=1
        )

    for i in range(24):
        a = i * math.pi / 12
        x = 300 + 215 * math.cos(a)
        y = 425 + 215 * math.sin(a)
        star(draw, x, y, 6, gold)

    return image, draw, gold, ink

def suit_symbol(draw, suit, x, y, scale, color):
    s = scale

    if suit == "錢幣":
        draw.ellipse(
            (x-s, y-s, x+s, y+s),
            outline=color, width=4
        )
        star(draw, x, y, s*.65, color)

    elif suit == "權杖":
        draw.line(
            (x-s*.6, y+s, x+s*.6, y-s),
            fill=color, width=9
        )
        draw.ellipse(
            (x+s*.3, y-s*1.2, x+s*.8, y-s*.6),
            fill=color
        )

    elif suit == "寶劍":
        draw.polygon([
            (x, y-s), (x+s*.2, y-s*.55),
            (x+s*.1, y+s*.35),
            (x-s*.1, y+s*.35),
            (x-s*.2, y-s*.55)
        ], fill=color)
        draw.line(
            (x-s*.5, y+s*.35, x+s*.5, y+s*.35),
            fill=color, width=5
        )
        draw.line(
            (x, y+s*.35, x, y+s),
            fill=color, width=7
        )

    elif suit == "聖杯":
        draw.arc(
            (x-s, y-s, x+s, y+s*.4),
            0, 180, fill=color, width=5
        )
        draw.line(
            (x, y+s*.4, x, y+s),
            fill=color, width=5
        )
        draw.line(
            (x-s*.6, y+s, x+s*.6, y+s),
            fill=color, width=5
        )

def make_card(name, number, symbol, light=False,
              suit=None, rank=None):
    image, draw, gold, ink = base(light)

    centered(draw, (300, 105), f"{number:02d}", 36, gold)

    if suit and rank is not None and rank < 10:
        count = rank + 1
        cols = min(count, 3)
        rows = math.ceil(count / cols)

        for i in range(count):
            row = i // cols
            col = i % cols
            row_count = min(cols, count-row*cols)
            x = 300 + (col-(row_count-1)/2)*90
            y = 425 + (row-(rows-1)/2)*85
            suit_symbol(draw, suit, x, y, 30, gold)

    elif suit:
        suit_symbol(draw, suit, 300, 450, 90, gold)
        centered(draw, (300, 335), "♔", 75, gold)

    else:
        centered(draw, (300, 425), symbol, 155, gold)

    draw.line((110, 705, 490, 705), fill=gold, width=2)
    centered(draw, (300, 765), name, 46, ink)

    centered(
        draw, (300, 820),
        "LENORMAND" if light else "TAROT",
        22, gold
    )

    return image

def make_back(light=False):
    image, draw, gold, ink = base(light)

    for i in range(12):
        a = i * math.pi / 6
        x = 300 + 100 * math.cos(a)
        y = 425 + 100 * math.sin(a)
        draw.ellipse(
            (x-80, y-80, x+80, y+80),
            outline=gold, width=2
        )

    star(draw, 300, 425, 70, gold)

    centered(
        draw, (300, 765),
        "LENORMAND" if light else "TAROT",
        32, ink
    )

    return image

def main():
    tarot_dir = ROOT / "tarot"
    lenormand_dir = ROOT / "lenormand"

    tarot_dir.mkdir(exist_ok=True)
    lenormand_dir.mkdir(exist_ok=True)

    index = {"tarot": {}, "lenormand": {}}

    def save_tarot(image, name, number):
        upright = f"tarot/{number:02d}.png"
        reversed_path = f"tarot/{number:02d}-reversed.png"

        image.save(ROOT / upright, optimize=True)
        image.rotate(180).save(
            ROOT / reversed_path, optimize=True
        )

        index["tarot"][name] = {
            "upright": upright,
            "reversed": reversed_path
        }

    for i, name in enumerate(MAJOR):
        image = make_card(name, i, MAJOR_SYMBOLS[i])
        save_tarot(image, name, i)

    number = 22

    for suit in SUITS:
        for rank, label in enumerate(RANKS):
            name = suit + label
            image = make_card(
                name, number, "",
                suit=suit, rank=rank
            )
            save_tarot(image, name, number)
            number += 1

    for i, name in enumerate(LENORMAND, 1):
        path = f"lenormand/{i:02d}.png"
        image = make_card(
            name, i, LENORMAND_SYMBOLS[i-1],
            light=True
        )
        image.save(ROOT / path, optimize=True)
        index["lenormand"][name] = path

    make_back().save(tarot_dir / "back.png")
    make_back(True).save(lenormand_dir / "back.png")

    index["backs"] = {
        "tarot": "tarot/back.png",
        "lenormand": "lenormand/back.png"
    }

    (ROOT / "cards.json").write_text(
        json.dumps(index, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    assert len(index["tarot"]) == 78
    assert len(index["lenormand"]) == 36
    assert len(list(tarot_dir.glob("*.png"))) == 157
    assert len(list(lenormand_dir.glob("*.png"))) == 37

    print("Generated 194 card images successfully.")

if __name__ == "__main__":
    main()
