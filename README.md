# <img src="web/logo.png" width="96" alt="Yale Jiggawattz"> JiggaLive · 2027.1.0

**Yale Jiggawattz · FRC Team 6344 · JiggaSuite · GPL-3.0-only**

JiggaLive is a read-only, locally hosted FIRST Robotics Competition pit dashboard. At a glance, see the next match, alliance station and partners, event ranking, queue status, and official webcast when available. No account, subscription, student record, or Docker is required. Internet is required for live event updates and video, but practice replay works offline.

[Download release 2027.1.0](https://github.com/Team6344/JiggaLive/releases/tag/v2027.1.0) · [Operations & training manual (PDF)](docs/print/JiggaLive-2027.1.0-Operations-and-Training-Manual.pdf) · [Setup checklist (PDF)](docs/print/JiggaLive-2027.1.0-Setup-Checklist.pdf) · [Pit quick reference (PDF)](docs/print/JiggaLive-2027.1.0-Pit-Quick-Reference.pdf) · [Wiki](https://github.com/Team6344/JiggaLive/wiki)

![Actual release dashboard on a 1600×900 landscape browser, historical Belleville replay](docs/screenshots/01-replay-landscape.png)

## Get started (coach)

1. Download and extract the production ZIP. Open a terminal in the extracted folder. Python 3.10+ is required.
2. On Linux/Omarchy, enter `bash background.sh start`. Wait for JL ready, then open **http://127.0.0.1:8765**. You may close the terminal after the background process starts. Stop with `bash background.sh stop`.
3. If the background helper is unavailable, `bash start.sh` launches in the foreground; keep that terminal open. Stop with Ctrl+C. Windows/macOS: use `python server.py` or `python3 server.py`.
4. Use F11 in your browser to enter full-screen. First launch is historical replay; practice with **Next**, **Simulate conflict** and **Simulate offline**.
5. Open **Settings**; choose **Event data (The Blue Alliance)**, team number, exact TBA event key, and select your private TBA read-key TXT file. Optional Nexus key is separate. **Apply settings** and check event, team, status and Last fetch. Verify values against official sources.

![Actual Settings, key file picker and rotation controls](docs/screenshots/02-settings-top.png)

## During a match day (students)

- **Next match:** read match number, alliance/station and scheduled/estimated time. **Matches before ours** is unplayed matches, not a queue call.
- **Standings:** your team is highlighted. The table scrolls to first, last and back to your team; timings are configurable.
- **Red queue warning:** TBA's schedule/lineup is retained; ask an official queuer. Never substitute a local display for an event volunteer.
- **Offline:** the last matching local snapshot is marked stale. Live queue claims are suppressed and embedded video stops. If no snapshot exists, there is no schedule to show. JL retries automatically.
- **Webcast:** play muted when a supported embed is available; choose Open webcast to use provider playback. Streams are delayed; video requires internet.

![Historical conflict simulation](docs/screenshots/09-simulated-conflict.png)

![Historical offline simulation](docs/screenshots/10-simulated-offline.png)

## Guides

| Start here | Reference |
| --- | --- |
| All student and coach workflows | [Illustrated operations manual (23 pages)](docs/print/JiggaLive-2027.1.0-Operations-and-Training-Manual.pdf) |
| New installation or event | [Setup and recovery (PDF)](docs/print/JiggaLive-2027.1.0-Setup-and-Recovery-Guide.pdf) · [Install and upgrade](docs/INSTALL.md) |
| Pit operator and practice | [Pit workflow](docs/OPERATION.md) · [One-page quick reference](docs/print/JiggaLive-2027.1.0-Pit-Quick-Reference.pdf) |
| Connectivity and sources | [Data, offline operation and privacy](docs/DATA-AND-CONNECTIVITY.md) |
| Problems | [Troubleshooting](docs/TROUBLESHOOTING.md) |
| Before trusting live data | [Testing and physical acceptance](docs/TESTING.md) |
| Actual UI at tested sizes | [Screenshots](docs/SCREENSHOTS.md) |

The preferred deployment is landscape on a dedicated laptop/monitor. A 600×960 portrait reference is included for responsive layout, not an Android app or LAN-hosted companion.

## Safety, privacy and readiness

Use only an event-approved network connection. Do not create team Wi-Fi hotspots at competition. Verify current FIRST rules and event FTA approval before using wired cellular tethering. Keys stay on the coach laptop, not in the release ZIP, browser response or printed materials. No private student information is needed. Official field/queue instructions take precedence.

The 2027.1.0 application is unchanged. Documentation update uses the exact release, with 12 local model/HTTP/unit tests, shell syntax and browser workflow tests passing. Screenshots are historical/simulated, not live authenticated data. Verify real Omarchy background service, permitted tethering, actual TBA/Nexus, provider video and novel student acceptance on target hardware before competition.

## AI-assisted development disclaimer

JiggaSuite is directed by Yale Jiggawattz (FRC Team 6344). AI-assisted tools, including ChatGPT, have been used to help develop, review, test and document portions of the software. Team 6344 sets requirements and approves releases. AI-assisted output and automated tests do not guarantee correctness; teams should independently review and test the software before use and follow current FIRST rules and school/team requirements. This disclosure concerns development, not runtime AI use.

## Source and attribution

Licensed [GPL-3.0-only](LICENSE). Team 6344 branding is used with its project; FIRST field illustration and third-party marks retain their own terms. [FIRST historical Belleville results](https://frc-events.firstinspires.org/2026/MIBEL/qualifications), [The Blue Alliance API](https://www.thebluealliance.com/apidocs), [Nexus API](https://frc.nexus/api/v1/docs). Archived Q8 recording is linked by [TBA](https://www.thebluealliance.com/match/2026mibel_qm8); no video is bundled.
