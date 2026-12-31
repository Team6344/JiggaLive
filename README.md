# <img src="web/logo.png" width="96" alt="Yale Jiggawattz"> JiggaLive · 2027.1.0

**Yale Jiggawattz · FRC Team 6344 · JiggaSuite · GPL-3.0-only**

JiggaLive is a locally hosted, read-only pit display for FIRST Robotics Competition. On a laptop or monitor, see the official webcast (when listed), your next match, alliance partners and opponents, ranking and record, queue status, and automatically rotating event standings. No hosted account, cloud subscription, Docker installation or student records required. Internet is required for live updates and video, not to start the application or practice in replay mode.

[Download 2027.1.0](https://github.com/Team6344/JiggaLive/releases/tag/v2027.1.0) · [Printable quick-start (PDF)](https://github.com/Team6344/JiggaLive/releases/download/v2027.1.0/JiggaLive-2027.1.0-Quick-Start.pdf) · [Setup guide](docs/INSTALL.md) · [Pit display workflow](docs/OPERATION.md) · [Troubleshooting](docs/TROUBLESHOOTING.md) · [Wiki](https://github.com/Team6344/JiggaLive/wiki)

![JiggaLive production interface running historical Belleville replay](docs/screenshots/01-dashboard.png)

The screenshots use recorded Belleville 2026 qualification results and simulated connection/queue states. They are not a live competition feed.

## AI-assisted development disclaimer

JiggaSuite is directed by Yale Jiggawattz (FRC Team 6344). AI-assisted tools, including ChatGPT, have been used to help develop, review, test and document portions of the software. Team 6344 sets the requirements and approves releases. AI-assisted output and automated tests do not guarantee correctness; teams should independently review and test the software before use and follow current FIRST rules and school/team requirements. This disclosure concerns development, not runtime AI use. Refer to each project's documentation for its actual data handling and network behavior.

## Get running

1. Download the release ZIP and extract **JiggaLive-2027.1.0**.
2. Open a terminal in that folder. Python 3.10+ is required.
3. On Omarchy/Linux with a working systemd user session:

   ```bash
   bash background.sh start
   ```

   Alternatively launch in the foreground: `bash start.sh`. Keep that terminal open while the foreground server runs. Windows/macOS can run `python server.py` or `python3 server.py`.

4. Open **http://127.0.0.1:8765** in your browser and press F11 for the full-screen dashboard.
5. First launch is historical replay, so no key or internet is needed. Under **Settings**, select Event data and enter your team and TBA event key; import your existing plain-text TBA read-key file. Optional Nexus key is separate.

![Production Settings with local key-file import and standings timing](docs/screenshots/02-settings.png)

Stop the foreground process with Ctrl+C, or background service with `bash background.sh stop`. Background mode survives closing the terminal but does not start automatically at reboot. Stop any Lab instance first: production uses separate settings, a separate service name, and the same default port. See [installation and upgrade](docs/INSTALL.md).

## The display

- **Next match:** match number, alliance/station, teams and count of unplayed matches before ours. Do not substitute this count for official queuing.
- **Event standings:** automatically center on our team (45 s), scroll upward to first place, pause (2 s), scroll the full list to last place (20 s), pause, then return to our team. Change all three times or disable rotation in Settings.
- **Public data sources:** The Blue Alliance provides the schedule, lineups, scores and official rankings. Optional Nexus provides current queue information. An inconsistent lineup, replay or unverified schedule produces a red discrepancy warning. It never overwrites TBA data. Another team's normal queue call is not a conflict.
- **Webcast:** play the supported event stream muted; use the official external player if embedding is unavailable. Choose a lower quality in the video player to conserve cellular data.
- **Offline:** last successful event snapshot stays on disk; the header changes to Offline, timestamps are shown, webcast playback is stopped, and live queue claims are suppressed. JL reconnects automatically.

![Historical simulation of a conflicting lineup; original TBA assignments stay visible](docs/screenshots/04-conflict.png)

## Documentation

| Audience | Guide |
| --- | --- |
| New operator | [Pit display workflow](docs/OPERATION.md) |
| Coach / installer | [Local setup and upgrade](docs/INSTALL.md) |
| Data and connectivity | [Sources, offline operation and privacy](docs/DATA-AND-CONNECTIVITY.md) |
| Troubleshooting | [Recovery checklist](docs/TROUBLESHOOTING.md) |
| Visual reference | [Screenshots](docs/SCREENSHOTS.md) |
| Maintainer | [Testing and development](docs/TESTING.md) |

## Verification and limitations

This release promotes the reviewed Beta 2 workflow with a production version, separate production state directory and service name. Local model/HTTP, browser replay, settings, offline and conflict checks were performed. Live authenticated TBA/Nexus, streamed video playback, wired cellular tethering and actual Omarchy systemd background startup must still be confirmed on the target hardware. Competition rules and official queuers take precedence. JL is not an official queue, field, inspection, safety or scoring system.

## Source and attribution

Licensed [GPL-3.0-only](LICENSE). Team 6344 branding used with its project; FIRST field illustration and third-party services retain their own terms and marks. [FIRST historical Belleville results](https://frc-events.firstinspires.org/2026/MIBEL/qualifications), [The Blue Alliance API](https://www.thebluealliance.com/apidocs), and [Nexus API](https://frc.nexus/api/v1/docs). The archived Q8 video is [linked by TBA](https://www.thebluealliance.com/match/2026mibel_qm8) and stays with its provider. No video recording is bundled.
