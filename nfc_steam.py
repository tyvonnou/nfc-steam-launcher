import os
import time
import json
from smartcard.System import readers

with open("games.json", "r", encoding="utf-8") as f:
    GAMES = json.load(f)

reader = readers()[0]
print("Waiting for a card...")

current_uid = None

while True:
    try:
        connection = reader.createConnection()
        connection.connect()

        uid = connection.transmit(
            [0xFF, 0xCA, 0x00, 0x00, 0x00]
        )[0]

        uid_hex = ''.join(f'{x:02X}' for x in uid)

        # 🟢 CARD DETECTED (new detection)
        if current_uid is None:
            current_uid = uid_hex
            print(f"Card placed: {uid_hex}")

            if uid_hex in GAMES:
                os.startfile(GAMES[uid_hex])
                print("Game launched")

        # 🔵 CARD STILL PRESENT → no action
        time.sleep(0.5)

    except:
        # 🔴 CARD REMOVED
        if current_uid is not None:
            print(f"Card removed: {current_uid}")
            
        current_uid = None
        time.sleep(0.5)