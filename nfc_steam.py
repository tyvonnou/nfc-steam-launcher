import json
import os
import re
import sys
import time
import tkinter as tk
from PIL import Image, ImageDraw, ImageTk
from smartcard.System import readers

base_dir = (
    os.path.dirname(sys.executable)
    if getattr(sys, "frozen", False)
    else os.path.dirname(os.path.abspath(__file__))
)

with open(os.path.join(base_dir, "games.json"), "r", encoding="utf-8-sig") as f:
    raw_games = json.load(f)

GAMES = {
    uid: (val["url"] if isinstance(val, dict) else val)
    for uid, val in raw_games.items()
}


def extract_game_id(target):
    if not isinstance(target, str):
        return None
    match = re.search(r"rungameid/(\d+)", target)
    return match.group(1) if match else None


def find_card_image(game_id):
    if not game_id:
        return None
    cards_dir = os.path.join(base_dir, "cards")
    for ext in (".jpg", ".jpeg", ".png", ".webp"):
        path = os.path.join(cards_dir, f"{game_id}{ext}")
        if os.path.isfile(path):
            return path
    return None


def make_rounded_card_image(
    image_path, max_w, max_h, radius_ratio=0.06, crop_ratio=0.08
):
    img = Image.open(image_path).convert("RGBA")

    # Rogner les 4 côtés pour réduire la bordure
    if crop_ratio > 0:
        w0, h0 = img.size
        dx = int(w0 * crop_ratio)
        dy = int(h0 * crop_ratio)
        if w0 - 2 * dx > 10 and h0 - 2 * dy > 10:
            img = img.crop((dx, dy, w0 - dx, h0 - dy))

    img.thumbnail((max_w, max_h), Image.Resampling.LANCZOS)

    w, h = img.size
    radius = max(12, int(min(w, h) * radius_ratio))

    mask = Image.new("L", (w, h), 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle((0, 0, w, h), radius=radius, fill=255)

    rounded = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    rounded.paste(img, (0, 0), mask)
    return rounded


# Fenêtre Tkinter unique masquée au démarrage
root = tk.Tk()
root.withdraw()
root.overrideredirect(True)
root.attributes("-topmost", True)
root.attributes("-alpha", 0.0)
img_label = tk.Label(root, bg="black", borderwidth=0)
img_label.pack()
current_photo = None


def show_fade_splash(image_path, duration=2.0, crop_ratio=0.08):
    global current_photo
    try:
        max_h = int(root.winfo_screenheight() * 0.65)
        max_w = int(root.winfo_screenwidth() * 0.45)

        card_rgba = make_rounded_card_image(
            image_path, max_w, max_h, radius_ratio=0.06, crop_ratio=crop_ratio
        )
        w, h = card_rgba.size

        key_color = "#FF00FF"
        bg_layer = Image.new("RGBA", (w, h), key_color)
        composed = Image.alpha_composite(bg_layer, card_rgba).convert("RGB")

        current_photo = ImageTk.PhotoImage(composed)
        img_label.config(image=current_photo, bg=key_color)
        root.configure(bg=key_color)
        root.wm_attributes("-transparentcolor", key_color)

        x = (root.winfo_screenwidth() - w) // 2
        y = (root.winfo_screenheight() - h) // 2
        root.geometry(f"{w}x{h}+{x}+{y}")

        root.attributes("-alpha", 0.0)
        root.deiconify()
        root.update()

        steps = 15
        fade_time = duration * 0.35
        hold_time = duration * 0.30
        step_delay = fade_time / steps

        for i in range(1, steps + 1):
            root.attributes("-alpha", i / steps)
            root.update()
            time.sleep(step_delay)

        time.sleep(hold_time)

        for i in range(steps - 1, -1, -1):
            root.attributes("-alpha", i / steps)
            root.update()
            time.sleep(step_delay)

    except Exception as e:
        print(f"Splash error: {e}")
    finally:
        try:
            root.attributes("-alpha", 0.0)
            root.withdraw()
            root.update()
        except Exception:
            pass


reader = readers()[0]
print("Waiting for a card...")

current_uid = None
last_played_uid = None
last_no_card_time = None
RESET_DELAY = 3

while True:
    try:
        connection = reader.createConnection()
        connection.connect()

        uid = connection.transmit(
            [0xFF, 0xCA, 0x00, 0x00, 0x00]
        )[0]

        uid_hex = "".join(f"{x:02X}" for x in uid)

        # 🟢 CARD DETECTED (new detection)
        if current_uid is None:
            current_uid = uid_hex
            print(f"Card placed: {uid_hex}")

            if uid_hex in GAMES and uid_hex != last_played_uid:
                target = GAMES[uid_hex]
                game_id = extract_game_id(target)
                img_path = find_card_image(game_id)
                if img_path:
                    show_fade_splash(img_path, duration=2.0, crop_ratio=0.04)
                else :                    
                    show_fade_splash(find_card_image("verso"), duration=2.0, crop_ratio=0.04)
                os.startfile(target)
                print("Game launched")
                last_played_uid = uid_hex

        # 🔵 CARD STILL PRESENT → no action
        time.sleep(0.5)

    except Exception:
        # 🔴 CARD REMOVED
        if current_uid is not None:
            print(f"Card removed: {current_uid}")
            last_no_card_time = time.time()

        current_uid = None

        if last_no_card_time and (time.time() - last_no_card_time) > RESET_DELAY:
            last_played_uid = None
            last_no_card_time = None

        time.sleep(0.5)