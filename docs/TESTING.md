# Development and test checklist

Python 3.10+ standard library runtime, no npm runtime dependency. Use a browser on localhost. Development checks:

```bash
python3 -m unittest discover -s tests -v
bash -n start.sh background.sh
```

For browser tests, install Playwright and Chromium in a development-only directory. For example, with Node.js and npm on the development computer:
```bash
npm install --prefix /tmp/jl-browser --no-save playwright
/tmp/jl-browser/node_modules/.bin/playwright install chromium
NODE_PATH=/tmp/jl-browser/node_modules node tests/browser.cjs
```
Optionally set CHROME_PATH to your compatible Chromium binary. Tests launch the localhost service on a separate port with a disposable config directory; existing production records are untouched. Browser tests write screenshots in docs/screenshots. Tests do not use any real credentials or open actual video playback.

Covered: 12 unit/model/HTTP tests (historical replay, TBA results mapping, queue conflict/availability, key-file parsing/redaction, cache and settings persistence, production identity, cross-origin request rejection), shell syntax, browser viewport, rotating standings, offline/reconnect, conflict display, and dummy key-file import/clear.

## Physical acceptance before competition

- [ ] Start production on the actual Omarchy laptop; close terminal with systemd background mode; stop/restart after reboot.
- [ ] Confirm approved internet connection/USB tethering, with Wi-Fi hotspot off; verify plan/data allowance and current event rules.
- [ ] Import real private TBA key; verify live event, next match and rank against official results.
- [ ] If event uses Nexus, import its separate key; compare queue calls against official announcements.
- [ ] Play official event webcast and provider fallback in full-screen, check data usage and readability from pit.
- [ ] Unplug reconnectable internet link: cached data marked stale, queue no longer live, automatic reconnect. No credentials in screen/logs.
- [ ] Test ordinary shift duration and confirm current event staff guidance.

Actual TBA and Nexus credentialed requests, provider video, physical tethering and target laptop systemd service are not claimed as verified by the automated test.
