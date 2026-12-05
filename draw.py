#!/usr/bin/env python3
"""Draw the front page for Sunday 6 December 2026.

One lead story and eight smaller stories, each with a drawn scene,
a headline, sourced facts, and the source and date on the page.
Stories were reported by the named sources for this edition.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (24, 24, 28)
MUTED = (92, 88, 80)
RULE = (24, 24, 28)
RED = (164, 38, 32)
NAVY = (23, 48, 84)
TEAL = (18, 110, 112)
GOLD = (196, 138, 38)
SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    lines, line = [], ""
    for word in text.split():
        trial = word if not line else line + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            line = trial
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def text_block(draw, xy, text, fnt, width, fill, leading):
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def scene_lead(d, box):
    x, y = box[0], box[1]
    w, h = box[2] - x, box[3] - y
    d.rectangle(box, fill=(168, 205, 226))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(28, 92, 140))
    for i in range(7):
        yy = y + h * 0.68 + i * 13
        for j in range(5):
            xx = x + 14 + j * 88 + (i % 2) * 30
            d.arc([xx, yy, xx + 44, yy + 16], 180, 360, fill=(190, 225, 240), width=3)
    d.ellipse([x + w - 92, y + 18, x + w - 38, y + 72], fill=(246, 196, 84))
    # Jet silhouette with a smoke trail.
    for i in range(9):
        cx, cy = x + 70 + i * 30, y + 58 + i * 9
        r = 7 + i * 2
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(210, 214, 216))
    jx, jy = x + 300, y + 128
    d.polygon([(jx - 105, jy + 18), (jx + 82, jy - 16), (jx + 122, jy + 2),
               (jx + 70, jy + 22), (jx - 40, jy + 30)], fill=(52, 60, 72))
    d.polygon([(jx - 8, jy + 12), (jx - 62, jy + 58), (jx + 28, jy + 34)], fill=(52, 60, 72))
    d.polygon([(jx - 96, jy + 16), (jx - 132, jy - 26), (jx - 66, jy + 4)], fill=(52, 60, 72))
    d.ellipse([jx + 34, jy - 8, jx + 78, jy + 10], fill=(150, 205, 232))
    # Parachute and pilot.
    px, py = x + 150, y + 190
    d.pieslice([px - 42, py - 44, px + 42, py + 22], 180, 360, fill=RED)
    d.line([px - 40, py - 12, px, py + 26], fill=INK, width=2)
    d.line([px + 40, py - 12, px, py + 26], fill=INK, width=2)
    d.ellipse([px - 7, py + 24, px + 7, py + 38], fill=(232, 184, 140))
    d.line([px, py + 38, px, py + 62], fill=NAVY, width=7)
    # Drone boat.
    bx, by = x + 238, y + h - 58
    d.polygon([(bx, by), (bx + 150, by), (bx + 128, by + 30), (bx + 22, by + 30)], fill=(238, 240, 238))
    d.rectangle([bx + 48, by - 26, bx + 104, by], fill=(70, 84, 96))
    d.line([bx + 76, by - 26, bx + 76, by - 52], fill=INK, width=3)
    d.ellipse([bx + 68, by - 62, bx + 84, by - 46], fill=RED)
    d.text((bx + 34, by + 6), "RESCUE", font=font(SANS_B, 15), fill=NAVY)


def scene_ships(d, box):
    x, y = box[0], box[1]
    w, h = box[2] - x, box[3] - y
    d.rectangle(box, fill=(176, 216, 232))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(28, 104, 150))
    d.polygon([(x + 16, y + 58), (x + 92, y + 58), (x + 80, y + 78), (x + 28, y + 78)], fill=(240, 240, 238))
    d.rectangle([x + 42, y + 38, x + 70, y + 58], fill=NAVY)
    d.polygon([(x + 150, y + 62), (x + 224, y + 62), (x + 210, y + 80), (x + 162, y + 80)], fill=(220, 226, 228))
    d.rectangle([x + 178, y + 40, x + 204, y + 62], fill=RED)
    for i in range(4):
        d.arc([x + 78, y + 22 + i * 7, x + 178, y + 66 + i * 5], 300, 35, fill=(70, 160, 220), width=4)


def scene_mine(d, box):
    x, y = box[0], box[1]
    w, h = box[2] - x, box[3] - y
    d.rectangle(box, fill=(232, 205, 164))
    d.polygon([(x, y + h), (x + 80, y + 22), (x + 160, y + h)], fill=(150, 104, 66))
    d.polygon([(x + 110, y + h), (x + 190, y + 34), (x + w, y + h)], fill=(122, 82, 52))
    d.pieslice([x + 84, y + 48, x + 156, y + 112], 180, 360, fill=(40, 34, 30))
    d.rectangle([x + 84, y + 80, x + 156, y + h], fill=(40, 34, 30))
    d.ellipse([x + 104, y + 62, x + 136, y + 82], fill=GOLD)
    d.rectangle([x + 100, y + 76, x + 140, y + 84], fill=GOLD)
    for i in range(3):
        d.line([x + 28 + i * 14, y + 34, x + 28 + i * 14, y + 78], fill=INK, width=4)


def scene_tunnel(d, box):
    x, y = box[0], box[1]
    w, h = box[2] - x, box[3] - y
    d.rectangle(box, fill=(58, 58, 64))
    d.pieslice([x + 34, y + 8, x + w - 34, y + 118], 180, 360, fill=(18, 18, 20))
    d.rectangle([x + 34, y + 63, x + w - 34, y + h], fill=(18, 18, 20))
    d.rectangle([x + 58, y + 58, x + 138, y + 84], fill=(226, 160, 40))
    d.rectangle([x + 138, y + 66, x + 164, y + 84], fill=(180, 120, 36))
    for cx, cy, r, c in [(96, 48, 20, RED), (112, 38, 16, (240, 120, 36)), (126, 50, 13, GOLD)]:
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=c)
    for i in range(4):
        d.ellipse([x + 70 + i * 34, y + 8 + (i % 2) * 8, x + 104 + i * 34, y + 34 + (i % 2) * 8], fill=(150, 150, 152))


def scene_bitcoin(d, box):
    x, y = box[0], box[1]
    w, h = box[2] - x, box[3] - y
    d.rectangle(box, fill=(250, 246, 238))
    for i in range(4):
        yy = y + 16 + i * 20
        d.line([x + 12, yy, x + w - 12, yy], fill=(222, 216, 202), width=1)
    pts = [(x + 18, y + 24), (x + 62, y + 18), (x + 104, y + 38), (x + 146, y + 34), (x + 196, y + 72)]
    d.line(pts, fill=RED, width=5, joint="curve")
    d.polygon([(x + 196, y + 78), (x + 178, y + 70), (x + 196, y + 58)], fill=RED)
    d.ellipse([x + 20, y + 48, x + 66, y + 94], fill=(242, 148, 28))
    d.text((x + 33, y + 54), "B", font=font(SANS_B, 30), fill=(255, 255, 255))


def scene_vote(d, box):
    x, y = box[0], box[1]
    w, h = box[2] - x, box[3] - y
    d.rectangle(box, fill=(222, 238, 224))
    d.rectangle([x + 72, y + 36, x + 168, y + 80], fill=(246, 246, 242), outline=INK, width=3)
    d.rectangle([x + 96, y + 46, x + 144, y + 54], fill=INK)
    d.polygon([(x + 104, y + 8), (x + 140, y + 8), (x + 132, y + 44), (x + 112, y + 44)], fill=(255, 255, 255), outline=INK)
    d.line([x + 112, y + 26, x + 120, y + 34], fill=TEAL, width=5)
    d.line([x + 120, y + 34, x + 134, y + 16], fill=TEAL, width=5)
    for i, c in enumerate([RED, NAVY, TEAL, GOLD]):
        cx = x + 34 + i * 58
        d.ellipse([cx - 11, y + 56, cx + 11, y + 78], fill=(232, 184, 140))
        d.rectangle([cx - 14, y + 78, cx + 14, y + h], fill=c)


def scene_village(d, box):
    x, y = box[0], box[1]
    w, h = box[2] - x, box[3] - y
    d.rectangle(box, fill=(244, 224, 188))
    d.ellipse([x + w - 58, y + 10, x + w - 22, y + 46], fill=GOLD)
    for i, hx in enumerate([22, 92, 162]):
        d.rectangle([x + hx, y + 52, x + hx + 52, y + 82], fill=(188, 138, 92))
        d.polygon([(x + hx - 6, y + 52), (x + hx + 26, y + 28), (x + hx + 58, y + 52)], fill=(112, 72, 44))
    d.rectangle([x, y + 82, x + w, y + h], fill=(150, 116, 72))
    d.ellipse([x + 108, y + 62, x + 132, y + 86], fill=(240, 150, 48))


def scene_tanker(d, box):
    x, y = box[0], box[1]
    w, h = box[2] - x, box[3] - y
    d.rectangle(box, fill=(188, 218, 234))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(30, 100, 146))
    d.polygon([(x + 22, y + 62), (x + 218, y + 62), (x + 198, y + 84), (x + 44, y + 84)], fill=(44, 56, 68))
    d.rectangle([x + 52, y + 44, x + 178, y + 62], fill=(176, 70, 52))
    d.rectangle([x + 182, y + 34, x + 208, y + 62], fill=(238, 238, 234))
    d.line([x + 26, y + 14, x + 118, y + 48], fill=INK, width=4)
    for cx, cy, r, c in [(126, 50, 17, RED), (140, 42, 13, (240, 120, 36)), (152, 52, 10, GOLD)]:
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=c)


def scene_papua(d, box):
    x, y = box[0], box[1]
    w, h = box[2] - x, box[3] - y
    d.rectangle(box, fill=(206, 228, 214))
    d.polygon([(x, y + h), (x + 74, y + 26), (x + 148, y + h)], fill=(62, 118, 84))
    d.polygon([(x + 104, y + h), (x + 182, y + 40), (x + w, y + h)], fill=(44, 94, 68))
    for i in range(3):
        tx = x + 34 + i * 72
        d.polygon([(tx, y + 92), (tx + 26, y + 62), (tx + 52, y + 92)], fill=(244, 240, 228), outline=INK)
    d.ellipse([x + 26, y + 12, x + 58, y + 44], fill=(246, 196, 84))


CARDS = [
    ("ASIA", "China water cannon hits Philippine vessel",
     "China's coast guard used water cannon against a Philippine vessel near the research ship Tan Suo Er Hao.",
     "Reuters, 6 December 2026", scene_ships),
    ("PAKISTAN", "Five killed, hostages at Reko Diq mine",
     "Gunmen killed four civilians and a security officer. About two dozen hostages, including two Australians, were still held.",
     "AP, 6 December 2026", scene_mine),
    ("CHINA", "Tunnel truck fire kills 26 in Fujian",
     "A truck caught fire in the Jikeng tunnel, trapping vehicles in thick smoke. Most of the dead were bus passengers behind the truck.",
     "CCTV and Xinhua, 6 December 2026", scene_tunnel),
    ("MARKETS", "Bitcoin falls 13.8% to $41,399",
     "Bitcoin fell about 13.8% to $41,399.77 in Saturday trading, Reuters market data showed.",
     "Reuters, 6 December 2026", scene_bitcoin),
    ("AFRICA", "Gambia awaits Barrow third term result",
     "President Adama Barrow was favoured against six challengers in a single round vote. Results were expected on Sunday night.",
     "Reuters and AP, 6 December 2026", scene_vote),
    ("NIGERIA", "At least 30 killed in Plateau attacks",
     "Armed men attacked villages in central Plateau State, killing at least 30 people and burning dozens of houses, officials said.",
     "Reuters, 6 December 2026", scene_village),
    ("GULF", "Tanker hit by projectile off Fujairah",
     "A projectile struck a tanker 18 nautical miles east of Fujairah, starting a fire later put out, the UK agency said.",
     "Reuters and UKMTO, 6 December 2026", scene_tanker),
    ("INDONESIA", "Papua unrest toll rises to 62",
     "Police said 62 people died, 39 in Wamena, with 69 injured and 11,111 displaced. About 1,900 extra personnel were sent.",
     "AP, 6 December 2026", scene_papua),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=INK)
    d.text((512, 20), "THE WORLD TODAY", font=font(SERIF_B, 54), fill=INK, anchor="ma")
    d.text((512, 84), "Sunday 6 December 2026  |  World news in one page", font=font(SANS_B, 19), fill=RED, anchor="ma")
    d.line([28, 116, 996, 116], fill=RULE, width=3)
    d.line([28, 122, 996, 122], fill=RULE, width=1)

    # Lead story.
    d.text((28, 134), "LEAD STORY  |  STRAIT OF HORMUZ", font=font(SANS_B, 17), fill=RED)
    y = text_block(d, (28, 158), "F-16 down near Hormuz, pilot saved by drone boat",
                   font(SERIF_B, 40), 540, INK, 45)
    y = text_block(d, (28, y + 8),
                   "A US F-16 went down near the Strait of Hormuz and its pilot was rescued off Oman by a Saronic Corsair drone boat. CENTCOM said the pilot is in good condition and the cause is under investigation, while Iran blamed friendly fire.",
                   font(SANS, 18), 540, (44, 44, 48), 24)
    d.text((28, y + 8), "CNN and Reuters, 6 December 2026", font=font(SANS_B, 17), fill=NAVY)
    scene_lead(d, (592, 134, 996, 386))
    d.rectangle([592, 134, 996, 386], outline=INK, width=2)
    d.text((592, 392), "A drone boat reached the pilot first, officials said.",
           font=font(SANS, 15), fill=MUTED)
    d.line([28, 428, 996, 428], fill=RULE, width=2)

    # Eight cards, four across and two down.
    card_w, card_h, gap, top, left = 237, 272, 8, 440, 28
    for i, (kicker, headline, fact, source, scene) in enumerate(CARDS):
        cx = left + (i % 4) * (card_w + gap)
        cy = top + (i // 4) * (card_h + gap)
        scene(d, (cx, cy, cx + card_w, cy + 88))
        d.rectangle([cx, cy, cx + card_w, cy + 88], outline=(150, 144, 132), width=1)
        d.text((cx, cy + 94), kicker, font=font(SANS_B, 14), fill=RED)
        y = text_block(d, (cx, cy + 114), headline, font(SERIF_B, 20), card_w, INK, 24)
        y = text_block(d, (cx, y + 4), fact, font(SANS, 15), card_w, (52, 52, 56), 19)
        d.text((cx, cy + card_h - 22), source, font=font(SANS_B, 12), fill=NAVY)
        if i % 4:
            d.line([cx - 5, cy, cx - 5, cy + card_h], fill=(196, 190, 176), width=1)

    img.save("entry.png", optimize=True)
    print("entry.png written")


if __name__ == "__main__":
    main()
