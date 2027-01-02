# Pre-event acceptance and testing · JiggaLive 2027.1.0

[Operations manual](print/JiggaLive-2027.1.0-Operations-and-Training-Manual.pdf) · [Setup checklist](print/JiggaLive-2027.1.0-Setup-Checklist.pdf)

## Student practice challenge

Do this with a partner and no coaching

1. Start a clean practice launch (ask coach for an isolated replay instance), enter full-screen, and show your partner event, mode, next match, station, rank and unplayed count.
2. Press Next twice; report QUAL 16 and the 2–0–0 record. Explain why replay RP is absent. Use Previous then Next to demonstrate reversibility.
3. Simulate conflict. Say what you would do in the pit; clear it. Simulate offline. Identify what is retained and which controls are disabled; reconnect replay.
4. Set accelerated rotation to 2/1/2 seconds; observe first, last and your highlighted rank. Restore the team's settings. Do not import real keys into practice.
5. Explain how to stop the foreground/background process appropriately and how to recover if the display stops. Have your coach tick the acceptance checklist.

![Student practice challenge — historical/simulated release UI or labeled diagram](screenshots/11-reconnected.png)

> Pass when a first-time student follows these directions and can explain queue authority and offline data; automated tests do not prove human usability.

## Coach's pre-event acceptance

Do all physical checks before trusting a live display

1. On the target Omarchy laptop start production in background; close terminal and verify dashboard continues. Reboot, restart explicitly, verify stop.
2. Confirm an approved wired internet method with FTA and test live TBA read-key import, event, schedule and rank against official results. Test optional Nexus if event supports it.
3. Test supported webcast playback, provider fallback and video audio/quality without disrupting pit communications. Check sustained cellular data usage if applicable.
4. Disconnect the internet while on a known populated event: Offline, matching cached data, no live queue or video; reconnect and verify updated timestamps and values.
5. Confirm readability at intended monitor distance, power/cable safe, and continuous operation through a normal shift. Have a new student complete practice using only the guide.

> Do not declare live readiness from simulation. Sign off these checks with date, coach and event; leave any untested item open.

## Reproduce the local release checks

From the exact extracted 2027.1.0 directory:

```bash
python3 -m unittest discover -s tests -v
bash -n start.sh background.sh
```

For optional browser development testing (Node.js, Playwright and compatible Chromium required; no browser-test dependency is part of the normal runtime):

```bash
npm install --prefix /tmp/jl-browser --no-save playwright
/tmp/jl-browser/node_modules/.bin/playwright install chromium
NODE_PATH=/tmp/jl-browser/node_modules node tests/browser.cjs
```

Use CHROME_PATH to point at a compatible installed Chrome/Chromium binary. The test uses disposable isolated config and a separate local port. It writes test screenshots to the existing docs/screenshots paths, not live data. The documentation-specific capture script is included under docs/tools.

## Evidence for documentation revision

- The authoritative original release ZIP was examined; application source/scripts/web assets untouched.
- 12 Python unit/model/HTTP tests pass, including replay, ranking mapping and queue policy, key parsing/redaction, cache persistence, settings, release identity.
- Shell syntax passed. Foreground start.sh exercised with an alternate loopback port and disposable state.
- Existing release browser suite passed, including rotation endpoints/own-team return, settings persistence/disable, dummy key import and clear, replay/offline, and landscape/portrait layouts with zero console errors.
- Additional workflow capture assertions passed: two replay matches, QUAL 16/2–0–0, red conflict retained schedule, simulated offline disabled replay advance and hid video actions, reconnection, dummy-key saved and removed, no-key live-mode failure (no real API call), no horizontal overflow at 1280×720, 1366×768, 1920×1080 and 600×960, no vertical overflow at tested landscape sizes, no unhandled page exceptions.
- 18 authentic new release captures, four focused Settings crops, a labeled source diagram and a montage of actual rotation crops.
- The local development environment has no accessible user systemd session. Actual background service operation, external provider playback, live credentialed network calls, physical tethering, display visibility and student usability remain unchecked.
