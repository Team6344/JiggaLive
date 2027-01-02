# Install and upgrade · JiggaLive 2027.1.0

[Operations manual](print/JiggaLive-2027.1.0-Operations-and-Training-Manual.pdf) · [Setup checklist](print/JiggaLive-2027.1.0-Setup-Checklist.pdf)

## Before you begin

What JiggaLive does — and what it does not do

1. Use JL as an at-a-glance pit display on a dedicated laptop and optional external monitor. It does not control the robot, edit the official schedule, track private scouting, or replace field volunteers.
2. Coach: gather the approved 2027.1.0 ZIP, a laptop running Python 3.10 or newer, power supply, browser, and optional wired HDMI display. For live mode, obtain a private team TBA read-key TXT file and an optional separate Nexus key.
3. Operator: start with historical replay if this is your first day. It runs without internet or real keys.
4. JL is local to this laptop. It is not JG or JS; there is no Bluetooth pairing or Junction setup in JL.

![Before you begin — historical/simulated release UI or labeled diagram](screenshots/01-replay-landscape.png)

> Practice captures show historical Belleville 2026 and simulated queue/disconnect states. They are not live event measurements.

## Install or upgrade

Coach / installer • use the official release ZIP

1. Visit https://github.com/Team6344/JiggaLive/releases/tag/v2027.1.0 on the coach laptop. Download JiggaLive-2027.1.0.zip and extract it to a stable folder you can find again, such as Documents.
2. Open the extracted JiggaLive-2027.1.0 folder. It should contain server.py, start.sh, background.sh, model.py, web/ and docs/. Do not run scripts directly from inside the ZIP.
3. Open a terminal in that folder using your desktop's file manager. Run pwd and ls if unsure which folder is open; the listed folder should contain background.sh and server.py.
4. Run python3 --version; Python 3.10 or later is required, with no extra packages. If Python is absent, ask the coach to install it using the OS package manager.
5. If an older Lab instance runs, stop it from the old Lab folder with bash background.sh stop (or Ctrl+C in its old foreground terminal). Do not delete old data or overwrite the production folder.

> Production header has no LAB ribbon. Stable configuration is separate from Lab; do not copy Lab config or publish the key.

## Start in the background

Linux / Omarchy • recommended competition launch

1. In the extracted production folder's terminal, run: bash background.sh start
2. Wait for “JL ready: http://127.0.0.1:8765 (you can close this terminal)” or the already-running message. If ready, open that address in your browser.
3. Look for JiggaLive and version 2027.1.0 in the header/footer. On first launch, the screen displays HISTORICAL REPLAY.
4. You may close the terminal when the background service is ready. Leave the laptop awake and browser open while needed.
5. To see whether the process is running, open the same folder's terminal and enter bash background.sh status. To stop, use bash background.sh stop. Start again manually after reboot.

> Background requires a working systemd user session. “Ready” is a local server check, not proof of competition internet or current event data.

## Foreground fallback

Linux • also useful for first-time practice

1. If background start fails, first check whether a foreground JL or Lab instance already occupies port 8765. Stop the old instance normally.
2. In the extracted folder run bash start.sh. Wait for the printed local URL and open it in the browser.
3. Keep this terminal open. Closing it can stop the dashboard. Ctrl+C in that terminal stops the server; then close the browser tab.
4. For an isolated second foreground instance, use bash start.sh --port 8766 and browse http://127.0.0.1:8766. Do not run on the same port with another JL.
5. On Windows/macOS with Python 3.10+, use python server.py or python3 server.py in the extracted folder. The bundled background helper is Linux only.

> Do not expose port 8765 to the LAN or internet; JL binds to the laptop's localhost. Ask the coach if the browser cannot reach it.

## Display at the pit

Turn the laptop into your at-a-glance monitor

1. Connect the monitor or television by an approved video cable, if used. Select its input and configure the laptop display to mirror or extend as appropriate.
2. Open http://127.0.0.1:8765 in the browser. Press F11 to enter full-screen (F11 again to exit; browser behavior may vary). Set OS display scaling/readability with the coach.
3. Use landscape for pit display. Check the top bar, right Next match card and lower standings are visible without browser scrolling at normal viewing distance.
4. Plug the laptop into approved AC power. Arrange the cable safely and keep the display awake using approved OS settings.
5. Do not show Settings, key file names or private desktop windows on the pit-facing monitor while configuring; exit full-screen and configure privately.

![Display at the pit — historical/simulated release UI or labeled diagram](screenshots/16-pit-monitor-1080p.png)

> This is a 1920×1080 local-browser capture. Laptop resolutions 1280×720 and 1366×768 were also tested; real HDMI and distance remain physical checks.

## Change event and team

Coach • only once per event; configure privately

1. Open ⚙ Settings at the upper-right. Under Mode, choose Event data (The Blue Alliance) for real public event information, or leave Historical replay (no key required) for practice.
2. Enter your team number (6344 for Yale Jiggawattz) and the exact TBA event key, from the event URL following /event/. Example 2026mibel is historical Belleville, not a 2027 competition.
3. An event key must contain a four-digit year beginning 20 and 2–20 letters/digits afterward; team number 1–999999. Do not guess a future season key.
4. Before Apply settings in event mode, ensure approved internet and import a TBA read key as shown next. A Nexus key is optional.
5. If setting up for practice, keep replay. The supplied replay is always the 2026 Belleville data; entering another event key does not turn it into a different historical replay.

![Change event and team — historical/simulated release UI or labeled diagram](screenshots/21-settings-top-crop.png)

> Changing team/event prevents a wrong cached event/team from being displayed. With no matching data, expect Loading or Offline; don't assume missing schedule means an empty competition.

## Import the private TBA read key

Coach • small TXT file; no hard-coded key

1. In Settings, find TBA read key file (.txt). Click Choose File/Browse and select the coach's local TXT containing only the key, no labels or quotes.
2. Use a small plain-text file (at most 2048 bytes). The key text itself must be 8–256 letters, digits, underscores or hyphens; surrounding whitespace/newline is accepted.
3. Confirm the chosen file name, not its contents. Click Apply settings at the bottom of Settings. In Event data mode the server checks the key when it fetches public event data.
4. Reopen Settings: Key saved locally means the file was accepted and saved, not necessarily that the API recognized the key. Look for a correct event and Connected; HTTP 401/403 needs a coach to verify the key.
5. Leave the file input blank later to retain the key. To replace, select a new private TXT; to remove it, check Remove saved TBA key and Apply settings.

![Import the private TBA read key — historical/simulated release UI or labeled diagram](screenshots/23-key-file-crop.png)

> Screenshot uses a dummy key in replay. Never send a real key in screenshots, chat, GitHub, logs or student files.

## Nexus is separate

Coach • optional current queue data

1. Ask the event's coach/queuer whether the event uses Nexus and whether you have an approved Nexus read key.
2. In Settings locate Optional Nexus API key file (.txt), choose that separate key file and click Apply settings. Do not reuse the TBA key for Nexus.
3. Reopen Settings to confirm optional key saving. If not configured, the dashboard correctly shows Queue not configured / Check official queuer when using live event data.
4. If the event has no Nexus or its key fails, the app should still show TBA schedule and ranks when TBA is available. Nexus cannot replace TBA and is not mandatory.
5. To update or remove a Nexus key, use its own file picker or Remove saved Nexus key checkbox, then Apply settings.

![Nexus is separate — historical/simulated release UI or labeled diagram](screenshots/24-key-saved-crop.png)

> The browser only shows whether keys are saved locally; the original secret is not returned in the configuration API.

## Confirm event data

Coach • acceptance, not replay

1. Select Event data (The Blue Alliance), correct team and event key, choose TBA read key TXT if no key is saved, and Apply settings.
2. Wait for the application to fetch. It polls TBA every 30 seconds; the browser reads local state about every 2.5 seconds. Check status and Last fetch time, and compare event to the official schedule.
3. Verify our next match, station, alliance and team numbers against TBA or official event results; compare current rank and record too.
4. A completed historical event can legitimately display NO MATCH; an event before schedule publication can show Awaiting schedule or Awaiting rankings.
5. If mode is Event data and no TBA key is configured, Offline and the prompt Import your TBA key in Settings. are expected. Configure the key or return to Replay.

![Confirm event data — historical/simulated release UI or labeled diagram](screenshots/13-live-mode-no-key.png)

> No live credentials were used for documentation testing. Connected does not guarantee webcast, current queues, or real-time FMS synchronization.

