# Pit display workflow · 2027.1.0

## Start the day

Coach runs JL locally; students normally watch the display rather than configure it. Use the [setup guide](INSTALL.md). Open Settings and verify **Event data**, team number and event key. Select your private TBA key file on first setup. Add a Nexus key only if the event uses Nexus for queuing. Click Apply settings. Wait for Connected and check the timestamp, event and match. Never treat the status as proof the event is currently active.

![Pit display in replay](screenshots/01-dashboard.png)

## During competition

1. Read the **Next match** card for the team number, match, station, alliances and scheduled/estimated time. Check the official queue call separately.
2. Watch the ranking, win/loss/tie and ranking score below it. The full table scrolls to first place and down to last, then centers on your team. Default: 45-second team pause, 20-second full-list movement, 2-second pause at each end. Change timing or disable rotation in Settings.
3. Use the webcast card to play muted when a supported official YouTube stream is listed. Use Open webcast for playback at the provider (including Twitch). The video may lag the actual field.
4. Last Result is the last scored match in TBA's sorted schedule; event progress counts matches with posted results. Matches Before Ours counts unplayed preceding matches, not a queue announcement.
5. If a red schedule discrepancy appears, retain the displayed TBA assignments, **ask the official queuer**, and do not assume the dashboard supersedes volunteer direction. The app does not change TBA or Nexus data.

![Conflict simulation](screenshots/04-conflict.png)

## Replay practice

Replay has the first 20 actual qualification results from 2026 Belleville; advance manually, or automatically every five seconds. The replay ranking is unofficial win-rate order, not FIRST RP. The Q8 recording is optional and independent of the replay clock. Simulate conflict to preview a red discrepancy; simulate offline to validate the cached-display experience; reconnect afterwards. No key or online access is required except optional video.

## End the day

Stop the video, close the browser and stop JL's foreground or background server. Keep the key file private; do not export it to students or share the local config folder.
