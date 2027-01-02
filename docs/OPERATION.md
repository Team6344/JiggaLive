# Pit operator and replay workflow · JiggaLive 2027.1.0

[Operations manual](print/JiggaLive-2027.1.0-Operations-and-Training-Manual.pdf) · [Setup checklist](print/JiggaLive-2027.1.0-Setup-Checklist.pdf)

## Read the dashboard in 15 seconds

Student operator • identify the next match, not a guessed queue

1. Top bar: read the event and status. Replay is a historical exercise; Connected means a successful recent source fetch, not verified field time; Offline means data is not live.
2. Upper-right Next match: read the match number, station, scheduled or estimated time, and the three teams on each alliance. Your team number is visually emphasized.
3. Matches before ours is the count of unplayed scheduled matches ahead of your team's next match. Never treat it as a queue call; confirm with a queuer.
4. Middle-right: rank, W–L–T (wins/losses/ties), RP average when TBA identifies that field. Below: rotating standings. For replay these standings are unofficial W–L–T, not official RP.
5. Left: webcast if available; below it, last posted result, unplayed match count and scored/total event progress. Video is delayed and last result is the last scored match in schedule order.

![Read the dashboard in 15 seconds — historical/simulated release UI or labeled diagram](screenshots/01-replay-landscape.png)

> Example: QUAL 8, station RED 1, one unplayed match before ours. This is historical, not a current call.

## Replay from first launch

Run a practice event before entering any key

1. On a clean production launch the default event is 2026mibel, team 6344, Historical replay. Initial cursor is after six of the first 20 Belleville qualifying matches.
2. Observe QUAL 8 and Matches before ours = 1. At bottom click Next once and confirm progress 7/20; click Next again to reach QUAL 16, progress 8/20 and W–L–T 2–0–0.
3. Click Previous to step back one recorded result. The replay stops at 20/20 or cannot step before 0/20.
4. Click Advance automatically to increase replay by one match every five seconds; click Pause replay to stop. If the replay reaches 20 or you simulate offline, auto advance stops.
5. Use the archived video only as an optional independent recording; it is not synchronized with the replay clock. No real key or connection is required for replay results.

![Replay from first launch — historical/simulated release UI or labeled diagram](screenshots/08-after-two-matches.png)

> The event's replay standings rank only the 20-match subset by win rate with deterministic tie ordering. Do not compare replay rank or RP to official standings.

## Handle a queue disagreement

Student • stop guessing; ask an official queuer

1. In Event data mode, a red warning such as lineup differs, replay, TBA shows result or schedule not verified means the sources do not line up.
2. Do not change your alliance or station based on Nexus. Read the original TBA Next match card and check with the official queuer immediately.
3. If queue is unavailable, not current, or unconfigured, treat it as no verified live queue. Another team's normal queue call is not itself a conflict.
4. Practice: from Replay click Simulate conflict. Verify red SIMULATION: lineup differs appears while Next match stays the same. Click Clear conflict to restore normal replay.

![Handle a queue disagreement — historical/simulated release UI or labeled diagram](screenshots/09-simulated-conflict.png)

> The red example is simulated. The app does not modify either service, and official instructions always override the local display.

## Rotate standings

Make the ranking readable from across the pit

1. Open Settings and scroll to Standings rotation. Automatically rotate standings is enabled by default.
2. Set Full-list scroll (seconds) 20 by default (range 2–180), Pause at top/bottom 2 (0–60), Pause on our team 45 (2–600). Apply settings.
3. JL centers your team's row, moves to first place, pauses, moves down through the full standings, pauses at last place, then returns to your team. It repeats.
4. Practice faster: set 2, 1, 2 to observe a whole cycle within seconds, then restore 20, 2, 45 for pit use. Deactivate the rotation checkbox and Apply if you want a stationary centered list.
5. Rotation resets around your team's row on resize, changing data/context, returning to visible tab, or closing Settings.

![Rotate standings — historical/simulated release UI or labeled diagram](screenshots/22-settings-bottom-crop.png)

> Full-list scroll is the time for moving across the whole list; shorter segments take proportionally less. If all rows fit, no scrolling is necessary.

## What a rotation looks like

Watch it; don't chase the scrolling

1. First place: JL scrolls to rank 1 and pauses for the top/bottom interval.
2. Last place: JL sweeps down the list and pauses again.
3. Your team: JL returns to the highlighted team row and holds it for the configured team interval.
4. Other rows remain readable while passing. The highlighted row is your configured team, not necessarily the best-ranked team.

![What a rotation looks like — historical/simulated release UI or labeled diagram](screenshots/20-rotation-visual.png)

> Shown using the released app and an accelerated 2/1/2 second replay configuration. Restore your intended settings before competition.

## Webcast on the display

Optional • internet is required to play video

1. When the event has a supported official webcast listed, the left card shows AVAILABLE and the matching action. Play muted starts a supported YouTube embed.
2. For Twitch or if the embedded player cannot load, click Open webcast to open its provider in another tab. JL currently uses the first supported listing, not a separate channel selector.
3. Use the provider's own controls to choose quality and audio. Keep it muted if the pit needs to hear official announcements. Lower quality saves cellular data.
4. Click Stop video to unload the embedded player; if you opened the provider tab, close that tab separately.
5. In replay the optional archived Q8 video is not a live broadcast and does not follow replay timing. Without network or a supported feed, video will not play.

![Webcast on the display — historical/simulated release UI or labeled diagram](screenshots/01-replay-landscape.png)

> Embedded playback and external provider timing require physical acceptance. Video may lag actual field action; never make queue decisions from the video.

## Privacy, shutdown and handoff

Student operator and coach

1. JL uses only public event data; no student logins, private scouting notes or individual profiles are part of the display.
2. Coach: keys are stored locally in config.json (mode 0600) under ~/.local/share/jiggalive/ or $XDG_DATA_HOME/jiggalive/. Never publish or share that folder; public cache is separate.
3. At end of shift, confirm official queue handoff, stop embedded video, close external video tab, close full-screen browser if not leaving display for another operator.
4. If ending the day: stop JL with bash background.sh stop in the production folder, or Ctrl+C in foreground terminal. Close laptop only after saving any unrelated work.
5. After reboot start manually. This release does not automatically start JL at login.

> Internet requests only use required read-key headers to fixed TBA/Nexus hosts; browser webcast playback connects to the provider separately. No runtime AI or remote data upload.

## Student practice challenge

Do this with a partner and no coaching

1. Start a clean practice launch (ask coach for an isolated replay instance), enter full-screen, and show your partner event, mode, next match, station, rank and unplayed count.
2. Press Next twice; report QUAL 16 and the 2–0–0 record. Explain why replay RP is absent. Use Previous then Next to demonstrate reversibility.
3. Simulate conflict. Say what you would do in the pit; clear it. Simulate offline. Identify what is retained and which controls are disabled; reconnect replay.
4. Set accelerated rotation to 2/1/2 seconds; observe first, last and your highlighted rank. Restore the team's settings. Do not import real keys into practice.
5. Explain how to stop the foreground/background process appropriately and how to recover if the display stops. Have your coach tick the acceptance checklist.

![Student practice challenge — historical/simulated release UI or labeled diagram](screenshots/11-reconnected.png)

> Pass when a first-time student follows these directions and can explain queue authority and offline data; automated tests do not prove human usability.

