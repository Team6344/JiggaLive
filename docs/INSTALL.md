# Installation and upgrade · JiggaLive 2027.1.0

## Install on the dedicated pit laptop

- Linux with Python 3.10+ (Omarchy is Team 6344's target). A browser and display are required. No external Python libraries.
- Download the [2027.1.0 release ZIP](https://github.com/Team6344/JiggaLive/releases/tag/v2027.1.0) and extract it. Open the terminal in the extracted `JiggaLive-2027.1.0` folder.
- Stop an old foreground JL using Ctrl+C in its terminal. If Beta 2 is running in the background, run `bash background.sh stop` **from the old Lab folder**. Lab's unit is `jiggalive-lab.service`, production is `jiggalive.service`. Only one process can own port 8765.
- Launch production in the background (working Linux systemd user session):

  ```bash
  bash background.sh start
  ```

  Open http://127.0.0.1:8765. You may close the terminal once JL reports ready. To check or stop:
  ```bash
  bash background.sh status
  bash background.sh stop
  ```

- Alternative foreground launch: `bash start.sh`, then open the same URL. Keep the terminal open; Ctrl+C stops it. Windows/macOS: `python server.py` or `python3 server.py` with Python 3.10+. No Windows-specific background launcher is included.
- F11 makes the browser full-screen, Esc/F11 exits. Keep the laptop powered and screen awake according to your approved OS settings.

## Production vs Lab

The 2027.1.0 header has no LAB ribbon. Stable uses `~/.local/share/jiggalive/` (or `$XDG_DATA_HOME/jiggalive/`) for settings/key/cache. The Lab folder and data remain unchanged. Configure the stable event and team, then use the same private TXT key file you already have; do **not** copy the entire Lab data directory. No key is bundled. New stable installs start in replay.

Advanced foreground alternate port: `bash start.sh --port 8766` and open http://127.0.0.1:8766. The background helper uses 8765. The local server binds only to 127.0.0.1. Do not expose the server to a LAN or the internet. Background start does not automatically run at login; launch explicitly after a reboot.

## Verify before competition

1. Open historical replay and validate the displayed version. No network required.
2. Settings → Event data, team number, TBA event key, select private key TXT. Optional Nexus key is separate. Apply; allow a refresh. On a historical event, completed matches correctly show no remaining match.
3. Practice full-screen, actual wired internet permitted by the venue, and video playback when an event webcast exists.
4. Disconnect, verify stale/offline warnings and reconnect. Test on AC and confirm cellular data allowance.
5. Follow current FIRST rules and event staff instructions; a manual official source remains your fallback.
