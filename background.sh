#!/usr/bin/env bash
set -euo pipefail
here="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
unit=jiggalive.service
case "${1:-start}" in
 start)
    if systemctl --user is-active --quiet "$unit"; then
      echo "JL is already running. Open http://127.0.0.1:8765"
      exit 0
    fi
    if ! command -v python3 >/dev/null; then echo "Python 3 is required."; exit 1; fi
    systemd-run --user --unit="$unit" --collect --property=Type=exec --working-directory="$here" --setenv="XDG_DATA_HOME=${XDG_DATA_HOME:-$HOME/.local/share}" "$(command -v python3)" "$here/server.py"
    for i in {1..15}; do
      if python3 -c 'import urllib.request,json; r=json.load(urllib.request.urlopen("http://127.0.0.1:8765/api/config",timeout=1)); assert r.get("version")=="2027.1.0"' 2>/dev/null && systemctl --user is-active --quiet "$unit"; then
        echo "JL ready: http://127.0.0.1:8765 (you can close this terminal)"
        exit 0
      fi
      sleep 1
    done
    echo "JL did not start. Stop any foreground JL server and check: journalctl --user -u $unit -n 30" >&2
    exit 1
    ;;
 stop) systemctl --user stop "$unit"; echo "JL stopped.";;
 status) systemctl --user status "$unit" --no-pager;;
 *) echo "Usage: bash background.sh {start|stop|status}" >&2;exit 2;;
esac
