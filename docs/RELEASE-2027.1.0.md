# Release notes · JiggaLive 2027.1.0

Calendar version: year.release.patch. Promotes the existing working Lab Beta 2 into the first production release, retaining the compact display, automatic standings rotation, TBA/Nexus discrepancy safeguards, offline cache, TXT key import and historical replay. Production branding, state directory, version endpoint and systemd service are distinct from the Lab. No changes to event-data or queue interpretation in this promotion.

The normal production start is `bash start.sh` or `bash background.sh start` on a systemd user session. Stop an older Lab process using the same port. Production starts with fresh settings; use your existing private TXT key file as needed. No secrets or student data are shipped.

Documentation: current README, workflow, install, connectivity, recovery, test guide, screenshots, Wiki and printable quick-start. GPL-3.0-only; original source included.

Physical internet, webcast and wired tethering acceptance still pending. Verify current event rules and physical deployment before use.
