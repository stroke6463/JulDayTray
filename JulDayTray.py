import time
import threading
from datetime import datetime
from PIL import Image, ImageDraw
import pystray

SEGMENTS = {
    "0": "ABCDEF",
    "1": "BC",
    "2": "ABGED",
    "3": "ABGCD",
    "4": "FGBC",
    "5": "AFGCD",
    "6": "AFGECD",
    "7": "ABC",
    "8": "ABCDEFG",
    "9": "AFGBCD",
}

def day_of_year():
    return datetime.now().timetuple().tm_yday

def draw_digit(draw, x, y, digit, color):
    seg = SEGMENTS.get(digit, "")

    # Taller layout (4x11 pixels per digit)
    coords = {
        "A": [(x+1, y), (x+2, y)],
        "B": [(x+3, y+1+i) for i in range(4)],
        "C": [(x+3, y+6+i) for i in range(4)],
        "D": [(x+1, y+10), (x+2, y+10)],
        "E": [(x, y+6+i) for i in range(4)],
        "F": [(x, y+1+i) for i in range(4)],
        "G": [(x+1, y+5), (x+2, y+5)],
    }

    for s in seg:
        for px, py in coords[s]:
            draw.point((px, py), fill=color)

def create_icon(text):
    img = Image.new("RGB", (16, 16), "black")
    draw = ImageDraw.Draw(img)

    digit_width = 4
    spacing = 1
    digit_height = 11

    total_width = len(text) * digit_width + (len(text) - 1) * spacing
    start_x = (16 - total_width) // 2
    start_y = (16 - digit_height) // 2

    for i, digit in enumerate(text):
        x = start_x + i * (digit_width + spacing)
        draw_digit(draw, x, start_y, digit, (255, 255, 0))

    return img

def update_icon(icon):
    while True:
        jjj = f"{day_of_year():03d}"
        icon.icon = create_icon(jjj)
        icon.title = f"Julian Day (DDD format)\n{jjj}"
        time.sleep(60)

def quit_app(icon, item):
    icon.stop()

icon = pystray.Icon(
    "JJJ",
    create_icon("000"),
    "Julian Day (DDD)",
    menu=pystray.Menu(
        pystray.MenuItem("Exit", quit_app)
    )
)

threading.Thread(target=update_icon, args=(icon,), daemon=True).start()
icon.run()
