# NFC Steam Launcher

A lightweight Python application that launches Steam games by scanning NFC cards.

Each registered card UID is associated with a Steam App ID. When a known card is placed on the NFC reader, the corresponding game is automatically launched.

## Features

* Read NFC cards using a compatible reader.
* Launch Steam games automatically.

---

## Requirements

* Windows
* Python 3.10 or later
* Steam installed
* A compatible NFC reader (I use the ACR122U).

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/nfc-steam-launcher.git
cd nfc-steam-launcher
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

The project currently depends on:

* `pyscard`

---

## Configuration

Game mappings are stored in `games.json`.

Example:

```json
{
    "0471452A7B1391": "steam://rungameid/1817070",
    "04FD7D2A7B1390": "steam://rungameid/1903340",
    "04F64A2A7B1390": "steam://rungameid/553850"
}
```

* **Key:** NFC card UID (uppercase hexadecimal string)
* **Value:** Steam URI (`steam://rungameid/<APP_ID>`)

To add a new game:

1. Scan your NFC card to obtain its UI (Using the app NFC21-Reader or NFC Tools on mobile).
2. Find the Steam App ID of the game (In the URL in the store page of the game).
3. Add a new entry to `games.json`.
4. Save the file and rebuild / restart the application.

---

## Build

Install PyInstaller:

```bash
pip install pyinstaller
```

Generate a standalone executable:

```bash
python -m PyInstaller --onefile --noconsole nfc_steam.py
```

The executable will be generated in:

```text
dist/
└── nfc_steam.exe
```

> **Note:** Make sure `games.json` is located in the same directory as the executable (`dist/`) so the application can load the game mappings.

---

## Running at Windows Startup

To automatically start the application when Windows starts:

1. Open **Task Scheduler**.
2. Create a new task.
3. Set the trigger to **At startup**.
4. Add an action **Start a program**.
5. Select the executable generated in the `dist` folder.

The application will then run silently in the background and continuously monitor the NFC reader.

---

## How It Works

1. Start the executable.
2. Wait for an NFC card.
3. Place a registered card on the reader.
4. The application reads the card UID.
5. If the UID exists in `games.json`, the associated Steam game is launched.
6. The game is launched only once while the card remains on the reader.

---

## Project Structure

```text
nfc-steam-launcher/
│
├── nfc_steam.py        # Main application
├── dist/
│   └── games.json      # UID → Steam game mapping
├── requirements.txt
└── README.md
```

---

## Future Improvements

* Launch non-Steam applications.

---

