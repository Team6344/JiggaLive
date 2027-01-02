# Troubleshooting and recovery · JiggaLive 2027.1.0

[Operations manual](print/JiggaLive-2027.1.0-Operations-and-Training-Manual.pdf) · [Setup checklist](print/JiggaLive-2027.1.0-Setup-Checklist.pdf)

## Confirm event data

Coach • acceptance, not replay

1. Select Event data (The Blue Alliance), correct team and event key, choose TBA read key TXT if no key is saved, and Apply settings.
2. Wait for the application to fetch. It polls TBA every 30 seconds; the browser reads local state about every 2.5 seconds. Check status and Last fetch time, and compare event to the official schedule.
3. Verify our next match, station, alliance and team numbers against TBA or official event results; compare current rank and record too.
4. A completed historical event can legitimately display NO MATCH; an event before schedule publication can show Awaiting schedule or Awaiting rankings.
5. If mode is Event data and no TBA key is configured, Offline and the prompt Import your TBA key in Settings. are expected. Configure the key or return to Replay.

![Confirm event data — historical/simulated release UI or labeled diagram](screenshots/13-live-mode-no-key.png)

> No live credentials were used for documentation testing. Connected does not guarantee webcast, current queues, or real-time FMS synchronization.

## Handle a queue disagreement

Student • stop guessing; ask an official queuer

1. In Event data mode, a red warning such as lineup differs, replay, TBA shows result or schedule not verified means the sources do not line up.
2. Do not change your alliance or station based on Nexus. Read the original TBA Next match card and check with the official queuer immediately.
3. If queue is unavailable, not current, or unconfigured, treat it as no verified live queue. Another team's normal queue call is not itself a conflict.
4. Practice: from Replay click Simulate conflict. Verify red SIMULATION: lineup differs appears while Next match stays the same. Click Clear conflict to restore normal replay.

![Handle a queue disagreement — historical/simulated release UI or labeled diagram](screenshots/09-simulated-conflict.png)

> The red example is simulated. The app does not modify either service, and official instructions always override the local display.

## When the laptop loses internet

Student • Offline is a clear warning

1. JL keeps the last matching successful event/team snapshot; on a fetch error or data more than 90 seconds old it marks that snapshot Offline.
2. Check the header and Last fetch time (local fetch, not official field time), CACHED tag and queue message. Queue not live means follow officials only.
3. JL stops embedded video when offline and hides video actions. An external video tab is separate; close it yourself. Unplayed match counts can be stale.
4. Check that the permitted internet link is still connected. Wait for the next fetch; JL retries automatically. Once Connected, check the date/time and official lineup before trusting information again.
5. Practice: click Simulate offline in Replay, observe Offline and disabled advance controls; click Reconnect replay to resume.

![When the laptop loses internet — historical/simulated release UI or labeled diagram](screenshots/10-simulated-offline.png)

> If no snapshot ever succeeded for this event/team, there is no cached schedule to show. An offline dashboard is not a substitute for the official queue.

## If the dashboard fails

Choose the least disruptive recovery

1. Browser connection refused / blank: check production folder and local URL. If JL worked recently and suddenly fails, restart the laptop normally and relaunch once before changing settings.
2. Wrong version or port occupied: stop the old Lab service/foreground session; start production. For background diagnostics: bash background.sh status and journalctl --user -u jiggalive.service -n 30.
3. Key rejected or HTTP 401/403: ask coach to import valid private key in the appropriate picker; saved-key status does not establish API success.
4. Wrong event or NO MATCH: verify exact key/team and whether the schedule is published or complete. Offline: check approved network and last fetch; allow automatic retry.
5. Queue missing or red disagreement: follow official queuer. Video unavailable: confirm official feed listing, permitted connectivity; use Open webcast when shown or keep display without video.

> Never clear or expose configuration to debug a temporary network failure. Report a reproducible symptom without secrets via the team's GitHub issue tracker.

