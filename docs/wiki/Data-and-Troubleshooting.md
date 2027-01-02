# Data and troubleshooting
TBA supplies published schedule, lineup, scores, ranks and webcast listing. Nexus supplies current queue calls if configured and verifiable. On disagreement the TBA schedule remains displayed; official queuer decides.

![Simulated offline](https://raw.githubusercontent.com/Team6344/JiggaLive/main/docs/screenshots/10-simulated-offline.png)

Offline after errors or stale fetch: last matching snapshot retained; no live queue or embedded video. If no snapshot, no schedule. Reconnect approved network, wait and compare timestamp/official lineup.
- Connection refused: verify local server and URL; restart normal laptop/service if recently working.
- Wrong event/NO MATCH: confirm exact event/team and published or completed schedule.
- HTTP 401/403: coach verifies correct private key, not just file-save status.
- Webcast missing: use official supported link when available or operate without video.
- Network: check current season rules and FTA; do not create team Wi-Fi hotspots. Wired phone tethering requires local and event-approved testing.

[Connectivity and privacy](https://github.com/Team6344/JiggaLive/blob/main/docs/DATA-AND-CONNECTIVITY.md) · [Recovery guide](https://github.com/Team6344/JiggaLive/blob/main/docs/TROUBLESHOOTING.md).
