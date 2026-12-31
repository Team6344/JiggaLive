# Public data, offline operation and privacy

- **The Blue Alliance:** event details, published schedule, lineups, results and qualification ranks. Event data refreshes every 30 seconds with the local TBA read key. A prior event may have no upcoming matches.
- **Nexus:** optional current queue calls, verified against TBA lineup and match identity where possible. Missing/stale Nexus reports no live queue; normal calls for other teams are not conflicts. TBA is retained if the sources disagree. Qualifying queue calls, replays or ambiguous schedules require confirmation with officials.
- **Official webcast:** supported YouTube embeds and external provider links. Live video cannot be cached or played offline by JL; historic replay video is an optional provider link. Playback starts muted after user selection. Set quality in the external player; bandwidth depends on resolution.
- JL caches its most recent successful active-event snapshot locally. A TBA fetch error or delayed update beyond 90 seconds marks cached data Offline and suppresses live queue claims. Sources update after internet returns. The timestamp is local fetch time, not official field time.

![Offline replay simulation](screenshots/05-offline.png)

## Private data

No accounts, private Scout reports or personal student information are needed. The app sends keys only as read headers to fixed TBA/Nexus hosts in event mode, and blocks redirects of credentialed requests. Key file import is local; the browser does not receive stored key values, only whether each exists. The config file is private mode 0600 at `~/.local/share/jiggalive/config.json` (XDG override supported). The cache contains public match/ranking data, not keys. Browser video playback connects directly to its provider and may be subject to provider privacy terms. Do not publish or share local config/key files. No runtime AI, remote data upload or telemetry is built into JL.

## Competition networking

The intended pit display uses the laptop's permitted internet connection if available, not a team-created hotspot or field network. Wired iPhone tethering on Linux may work with the compatible kernel/userspace drivers and mobile plan; verify on the intended laptop and check the current season rules and event FTA before use. Do not use reserved field or webcast networks, create unauthorized Wi-Fi or interfere with other teams. A phone moving out of the pit may break tethering: JL remains available with cached data, but video/queue updates may stop.

Official references: [TBA](https://www.thebluealliance.com/apidocs), [Nexus](https://frc.nexus/api/v1/docs), [FIRST historical results](https://frc-events.firstinspires.org/2026/MIBEL/qualifications). Verify this season's game rules at kickoff.
