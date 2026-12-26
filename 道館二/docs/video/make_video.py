# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow", "edge-tts", "imageio-ffmpeg"]
# ///
"""產生道館二的一分鐘介紹影片。

流程：用 Pillow 畫投影片 → 用 edge-tts 產生每張投影片的旁白 →
用 imageio-ffmpeg 附的 ffmpeg 配上旁白，再接成一支 mp4。
同時把旁白與實際秒數寫成 script.md。

在 repo 根目錄執行：
    uv run 道館二/docs/video/make_video.py                 # 產生影片
    uv run 道館二/docs/video/make_video.py --slides-only   # 只畫投影片

注意：edge-tts 會把旁白文字送到 Microsoft 的語音合成服務。
"""

import asyncio
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import edge_tts
import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = Path(__file__).resolve().parent
PREVIEW = OUT_DIR / "preview"
VIDEO = OUT_DIR / "gym2-intro.mp4"
SCRIPT = OUT_DIR / "script.md"
VOICE = "zh-TW-HsiaoChenNeural"
RATE = "+18%"
PAUSE = 0.5  # 每張投影片旁白結束後多停的秒數

W, H = 1920, 1080
LEFT, RIGHT = 140, 1780
BG = (24, 28, 38)
CARD = (38, 44, 58)
FG = (236, 239, 244)
MUTED = (150, 160, 178)
ACCENT = (255, 184, 76)
BLUE = (120, 180, 250)
GOOD = (120, 200, 140)
BAD = (240, 120, 110)

FONT_DIRS = [Path("/mnt/c/Windows/Fonts"), Path("C:/Windows/Fonts"), Path("/usr/share/fonts")]


def find_font(names):
    for d in FONT_DIRS:
        for n in names:
            hits = list(d.rglob(n)) if d.exists() else []
            if hits:
                return str(hits[0])
    sys.exit(f"找不到字型：{names}")


REG = find_font(["msjh.ttc", "NotoSansTC-VF.ttf", "NotoSansCJK-Regular.ttc"])
BOLD = find_font(["msjhbd.ttc", "NotoSansTC-VF.ttf", "NotoSansCJK-Bold.ttc"])


def text(d, xy, s, size=44, color=FG, face=REG, anchor="la"):
    d.text(xy, s, font=ImageFont.truetype(face, size), fill=color, anchor=anchor)


def card(d, box, outline=None):
    d.rounded_rectangle(box, radius=20, fill=CARD, outline=outline, width=4)


def arrow(d, x1, x2, y, color=MUTED):
    d.line([x1, y, x2 - 14, y], fill=color, width=6)
    d.polygon([(x2, y), (x2 - 20, y - 13), (x2 - 20, y + 13)], fill=color)


def slide_intro(d):
    text(d, (LEFT, 285), "自己做的 skill，用來創建和優化其他 skill", 52, ACCENT)
    items = [
        ("7 支", "skill primitives", "負責 skill 各部位的寫法和抽取"),
        ("3 支", "優化道館一的 skill", "雙鑽石、慣例式提交、主幹式開發"),
        ("1 支", "創建新的 skill", "skill-sync"),
    ]
    for i, (num, name, note) in enumerate(items):
        y = 420 + i * 175
        card(d, [LEFT, y, RIGHT, y + 145])
        text(d, (LEFT + 50, y + 72), num, 64, ACCENT, BOLD, "lm")
        text(d, (LEFT + 270, y + 72), name, 48, FG, BOLD, "lm")
        text(d, (LEFT + 830, y + 72), note, 42, MUTED, REG, "lm")


def slide_primitives(d):
    mid = (LEFT + RIGHT) // 2
    columns = [
        (LEFT, mid - 25, BLUE, "form 系列", "規定怎麼寫", [
            ("skill-form-sop", "流程"),
            ("skill-form-rule", "規則"),
            ("skill-form-template", "樣板"),
            ("skill-form-script", "腳本"),
        ]),
        (mid + 25, RIGHT, ACCENT, "derive 系列", "從 SOP 抽出來，再接回去", [
            ("skill-derive-rule", "抽出規則"),
            ("skill-derive-template", "抽出樣板"),
            ("skill-derive-script", "抽出腳本"),
        ]),
    ]
    for x1, x2, color, name, note, skills in columns:
        card(d, [x1, 290, x2, 930], color)
        text(d, (x1 + 45, 325), name, 56, color, BOLD)
        text(d, (x1 + 45, 412), note, 42, MUTED)
        for i, (skill, part) in enumerate(skills):
            y = 545 + i * 95
            text(d, (x1 + 45, y), skill, 44, FG, REG, "lm")
            text(d, (x2 - 45, y), part, 44, color, BOLD, "rm")


def slide_flow(d):
    steps = [
        ("找根因", "優化時才做", True),
        ("規劃", "SOP 和測試", True),
        ("動手", "調度七支 skill", False),
        ("測試", "沒過就找原因", False),
        ("收下", "才換成新版本", True),
    ]
    w, gap = 276, 65
    for i, (name, note, asks) in enumerate(steps):
        x = LEFT + i * (w + gap)
        card(d, [x, 310, x + w, 530], ACCENT if asks else None)
        text(d, (x + w // 2, 385), name, 56, FG, BOLD, "mm")
        text(d, (x + w // 2, 470), note, 34, MUTED, REG, "mm")
        if asks:
            text(d, (x + w // 2, 575), "等我同意", 38, ACCENT, BOLD, "mm")
        if i < len(steps) - 1:
            arrow(d, x + w + 8, x + w + gap - 8, 420)
    card(d, [LEFT, 660, RIGHT, 930], BLUE)
    text(d, (LEFT + 45, 690), "「動手」時的順序", 44, BLUE, BOLD)
    text(d, (LEFT + 45, 775), "1. 呼叫 form-sop 寫好流程", 44)
    text(d, (LEFT + 45, 845), "2. 哪一步需要，就呼叫對應的 derive；檔案內容交給 form 寫", 44)


def slide_before_after(d):
    cols = [LEFT + 40, 640, 1010]
    text(d, (cols[0], 300), "skill", 40, MUTED)
    text(d, (cols[1], 300), "主檔行數", 40, MUTED)
    text(d, (cols[2], 300), "行為的改變", 40, MUTED)
    rows = [
        ("慣例式提交", "129", "32", "沒看完整訊息就 commit", "先給我看完整訊息"),
        ("雙鑽石", "124", "30", "直接跳到下一個階段", "每個階段都停下來確認"),
        ("主幹式開發", "108", "18", "先給建議，最後才問人數", "缺資訊時先問"),
    ]
    for i, (name, a, b, before, after) in enumerate(rows):
        y = 370 + i * 165
        card(d, [LEFT, y, RIGHT, y + 145])
        text(d, (cols[0], y + 72), name, 48, FG, BOLD, "lm")
        text(d, (cols[1], y + 72), a, 52, BAD, BOLD, "lm")
        arrow(d, cols[1] + 110, cols[1] + 170, y + 74)
        text(d, (cols[1] + 190, y + 72), b, 52, GOOD, BOLD, "lm")
        text(d, (cols[2], y + 42), "前：" + before, 40, BAD, REG, "lm")
        text(d, (cols[2], y + 103), "後：" + after, 40, GOOD, REG, "lm")
    text(d, (LEFT, 885), "主檔只留流程，規則放 rules/，格式放 templates/", 44, ACCENT)


def slide_created(d):
    text(d, (LEFT, 285), "用 /skill-engineering 創建", 52, ACCENT)
    boxes = [(LEFT, "這台電腦"), (LEFT + 595, "GitHub repo"), (LEFT + 1190, "其他電腦")]
    for i, (x, name) in enumerate(boxes):
        card(d, [x, 440, x + 450, 640], ACCENT if i == 1 else None)
        text(d, (x + 225, 540), name, 54, FG, BOLD, "mm")
        if i < 2:
            arrow(d, x + 465, x + 580, 540, ACCENT)
    text(d, (LEFT, 730), "上傳前先檢查格式和私人內容，我同意才 push", 46)
    text(d, (LEFT, 830), "commit 2ecba91　feat(skills): 新增 skill-sync，在不同電腦之間同步 skill", 42, GOOD)


SLIDES = [
    ("道館二：我的 Skill Engineering", slide_intro,
     "道館二：我做出自己的 Skill Engineering，用它優化道館一的三支 skill，也用它創建新的 skill。"),
    ("七支 skill 的分工", slide_primitives,
     "它底下有七支 skill。form 系列四支，負責 SOP、規則、樣板和腳本的寫法；"
     "derive 系列三支，找出 SOP 的哪一步需要規則、樣板或腳本，抽出來再接回去。"),
    ("Skill Engineering 怎麼調度", slide_flow,
     "Skill Engineering 負責調度。優化時先找根因，跟我確認；接著規劃，"
     "我同意後才呼叫這七支 skill 動手。最後跑測試，我收下才算完成。"),
    ("三支 skill 優化前後", slide_before_after,
     "優化前，流程、規則和格式都擠在同一個檔案，超過一百行；優化後主檔只留流程，最多三十二行。"
     "現在，慣例式提交會先給我看完整訊息；雙鑽石每個階段都停下來確認；主幹式開發缺資訊時會先問。"),
    ("創建成果：skill-sync", slide_created,
     "我也用它創建了 skill-sync，在不同電腦之間同步 skill。"),
]


def draw_slides():
    PREVIEW.mkdir(exist_ok=True)
    paths = []
    for i, (title, draw, _) in enumerate(SLIDES, 1):
        img = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(img)
        d.rectangle([0, 0, 24, H], fill=ACCENT)
        text(d, (LEFT, 110), title, 92, FG, BOLD)
        draw(d)
        text(d, (RIGHT, H - 90), f"{i} / {len(SLIDES)}", 36, MUTED, REG, "ra")
        path = PREVIEW / f"slide-{i}.png"
        img.save(path)
        paths.append(path)
    return paths


def duration(ffmpeg, path):
    err = subprocess.run([ffmpeg, "-i", str(path)], capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err).groups()
    return int(h) * 3600 + int(m) * 60 + float(s)


def make_video(slides):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        segments, timings, t = [], [], 0.0
        for i, (png, (_, _, narration)) in enumerate(zip(slides, SLIDES)):
            mp3, seg = tmp / f"{i}.mp3", tmp / f"{i}.mp4"
            asyncio.run(edge_tts.Communicate(narration, VOICE, rate=RATE).save(str(mp3)))
            length = duration(ffmpeg, mp3) + PAUSE
            subprocess.run(
                [ffmpeg, "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-i", str(png),
                 "-i", str(mp3), "-af", "apad", "-t", f"{length:.2f}", "-c:v", "libx264",
                 "-tune", "stillimage", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "48000", str(seg)],
                check=True,
            )
            timings.append((t, t + length))
            t += length
            segments.append(seg)
        listing = tmp / "list.txt"
        listing.write_text("".join(f"file '{s}'\n" for s in segments))
        subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(listing),
                        "-c", "copy", "-movflags", "+faststart", str(VIDEO)], check=True)
    return timings, duration(ffmpeg, VIDEO)


def write_script(timings, total):
    rows = [
        "# 一分鐘介紹影片：旁白腳本",
        "",
        f"影片：[gym2-intro.mp4](gym2-intro.mp4)，全長約 {total:.0f} 秒。投影片畫面在 [preview/](preview/)。",
        "",
        "這份檔案由 `make_video.py` 產生，改旁白請改 `make_video.py` 的 `SLIDES` 後重跑。",
        "",
        "| 時間 | 畫面 | 旁白 |",
        "|---|---|---|",
    ]
    for (start, end), (title, _, narration) in zip(timings, SLIDES):
        rows.append(f"| {start:.0f}–{end:.0f}s | {title} | {narration} |")
    SCRIPT.write_text("\n".join(rows) + "\n", encoding="utf-8")


def main():
    slides = draw_slides()
    if "--slides-only" in sys.argv:
        return
    timings, total = make_video(slides)
    write_script(timings, total)
    print(f"{VIDEO.name}: {total:.1f} 秒")


if __name__ == "__main__":
    main()
