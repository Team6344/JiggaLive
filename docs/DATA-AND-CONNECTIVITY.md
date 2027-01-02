# Data, offline operation and privacy · JiggaLive 2027.1.0

[Operations manual](print/JiggaLive-2027.1.0-Operations-and-Training-Manual.pdf) · [Setup checklist](print/JiggaLive-2027.1.0-Setup-Checklist.pdf)

## How live information flows

Look at the source before making a decision

1. TBA is trusted for the displayed public match schedule, alliance station order, scores, qualification rank and published webcast listings. It is read-only.
2. Nexus (when configured and current) supplies queue calls. JL checks event identity, match label and lineup/order; it retains TBA schedule data when the sources disagree.
3. The local server stores the last successful TBA snapshot for its active event and team. The browser displays it; no student records, uploads or AI processing are part of JL.
4. Use official volunteers as the final authority. JL cannot score, move a robot, approve inspection or order queuing.

![How live information flows — historical/simulated release UI or labeled diagram](screenshots/19-source-diagram.png)

> No live Bluetooth relationship with JG/JS. Each app has its own job; JL only needs permitted internet for public live updates and video.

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

## Approved connection and iPhone tethering

Coach • before any competition networking

1. Review current season's FIRST wireless rules at kickoff and confirm the intended connection with the FTA/event staff. Never create a team Wi-Fi hotspot at competition or join reserved field/webcast networks.
2. Use an explicitly permitted wired internet path if available. Wired iPhone tethering on Linux may work with compatible kernel/user-space support, carrier plan and data allowance; the target laptop must prove it.
3. Pre-event at home, test a known data-capable cable from iPhone to Linux laptop. Follow the phone's trust/tethering prompts and carrier settings only in that test environment; confirm the laptop sees a working wired network.
4. At competition use only the method and settings approved by event staff. Ensure no team-generated wireless network is operating. If the phone cannot provide USB-only connectivity without an unwanted hotspot, do not use it there.
5. Unplug/reconnect during a supervised pre-event test. Confirm JL goes Offline, keeps its cached schedule, resumes after reconnection, and measure actual cellular/video data usage.

> 2027 rules were not yet available at documentation drafting. USB tethering, live video, and physical systemd startup are not confirmed; no internet workaround is required for Replay.

## Privacy, shutdown and handoff

Student operator and coach

1. JL uses only public event data; no student logins, private scouting notes or individual profiles are part of the display.
2. Coach: keys are stored locally in config.json (mode 0600) under ~/.local/share/jiggalive/ or $XDG_DATA_HOME/jiggalive/. Never publish or share that folder; public cache is separate.
3. At end of shift, confirm official queue handoff, stop embedded video, close external video tab, close full-screen browser if not leaving display for another operator.
4. If ending the day: stop JL with bash background.sh stop in the production folder, or Ctrl+C in foreground terminal. Close laptop only after saving any unrelated work.
5. After reboot start manually. This release does not automatically start JL at login.

> Internet requests only use required read-key headers to fixed TBA/Nexus hosts; browser webcast playback connects to the provider separately. No runtime AI or remote data upload.

