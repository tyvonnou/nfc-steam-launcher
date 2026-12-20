# 🎮 NFC Steam Launcher 🎮

A lightweight Python application that launches Steam games by scanning NFC cards.

Each card's unique identifier (UID) is associated with a Steam application ID. When a known card is placed on the NFC reader, the corresponding game is automatically launched.

## 📁 Project Structure

```text
nfc-steam-launcher/
│
├── nfc_steam.py        # Main application
├── assets/        
│   ├── cards/          # Some designs for NFC cards, ready to be printed    
│   └── demo/           # Images for the README    
├── dist/
│   └── games.json      # UID → Steam game mapping
├── requirements.txt
└── README.md
```

## ✨ Features

* Read NFC cards using a compatible reader.
* Launch Steam games automatically.
* If the game is not installed, you will be prompted to install it.

## 📸 Demo

### 🧩 Setup overview

| NFC Cards | Hidden NFC Reader |
|----------|------------------|
| ![cards](assets/images/demo/1.jpg) | ![reader](assets/images/demo/2.jpg) |

A set of NFC cards is used to trigger different Steam games.
The NFC reader is integrated into the monitor stand for a clean desk setup.

### 🎮 Game launch

| Instant launch |
|------------|
 ![launch](assets/images/demo/4.jpg) |

If the game is already installed (e.g. Helldivers 2), it launches instantly upon scanning the corresponding card.

### 🚀 Game not installed

| Install prompt |
|----------------|
| ![install](assets/images/demo/3.jpg) |

When a card is scanned and the game is not installed (e.g. Spider-Man Remastered), Steam automatically shows an installation prompt.


## 📦 Requirements

* Windows
* Python 3.10 or later
* Steam installed
* A compatible NFC reader (I use the ACR122U).


## ⚙️ Configuration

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

Map your games in `dist/games.json`. Example:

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
3. Add a new entry to `dist/games.json`.
4. Save the file and rebuild / restart the application.

## 🚀 Build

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

## 🪟 Running at Windows Startup

To automatically start the application when Windows starts:

1. Open **Task Scheduler**.
2. Create a new task.
3. Set the trigger to **At log on**.
4. Add an action **Start a program**.
5. Select the executable generated in the `dist` folder.
6. Set the `dist` folder in **Start in**.
7. Make sure Steam is set to launch automatically on startup. You can enable this in Steam settings under Interface → “Run Steam when my computer starts”.

The application will then run silently in the background and continuously monitor the NFC reader.

---

## 🪶 Closing thoughts

> As gaming continues to shift toward fully digital ecosystems, physical ownership and collection are slowly disappearing. Games are no longer objects you own, but access rights controlled by platforms and ecosystems that are increasingly disregarding players’ interests.  
>
> This project brings a tangible dimension back to the experience. NFC cards become collectibles, each representing a game that you can hold in your hand, organize, and interact with.  
>
> Beyond its practical aspects, this solution restores the sense of ownership and collecting, thereby transforming a digital library into something tangible and personal.
