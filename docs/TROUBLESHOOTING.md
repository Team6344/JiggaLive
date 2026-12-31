# Troubleshooting · 2027.1.0

| Symptom | What to do |
| --- | --- |
| Browser says connection refused | Start JL from the extracted production folder; verify port and URL. If the service had worked and failed suddenly, restart the laptop/service normally first. |
| Port already in use | Stop any old Lab/foreground server, or run foreground with `--port 8766` and use that URL. Do not run two builds on the same port. |
| Terminal closing stops JL | Foreground mode is intended for testing. On Linux with systemd user session, use `bash background.sh start`. If no user service manager is available, keep the foreground terminal open. |
| Background startup fails | Run `bash background.sh status`; inspect `journalctl --user -u jiggalive.service -n 30`. Follow the documented foreground fallback. |
| Wrong event or no schedule | Verify event key (e.g. 2026mibel for historical Belleville) and team number; some events have not published matches. Historical events may be complete. |
| HTTP 401/403 | Import valid TBA read key file for your account; Nexus key is a different credential. Keys are not included in ZIP. Do not paste keys in public logs or issues. |
| Offline / no update | Confirm approved internet access. Check last fetch and allow automatic retry. Old data stays visible and is not live. |
| Queue not available | Confirm the event uses Nexus and the optional key is configured. Follow official queuers. |
| Red schedule discrepancy | Confirm match and lineup with event volunteers. TBA schedule remains unchanged. Do not override volunteer direction. |
| Video unavailable / embed blocked | If a supported event webcast is available, use Open webcast. Set quality and volume in provider player. No video is available offline. |
| Standings not moving | Check automatic rotation toggle and timing in Settings. It pauses on your team's rank and at the endpoints. |
| Old LAB banner still visible | Stop the Lab server and launch the extracted production folder. Stored Lab preferences remain separate. |

Report bugs through [GitHub Issues](https://github.com/Team6344/JiggaLive/issues) using reproduction steps and screenshots without keys or private student data.
