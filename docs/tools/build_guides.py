from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.utils import ImageReader
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from xml.sax.saxutils import escape
from PIL import Image, ImageDraw, ImageFont
import textwrap, shutil, json
BASE=Path(__file__).resolve().parents[2]; DOC=BASE/'docs'; IMG=DOC/'screenshots'; PRINT=DOC/'print'
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
pdfmetrics.registerFont(TTFont('DV',FONT));pdfmetrics.registerFont(TTFont('DV-B',BOLD))
NAVY=colors.HexColor('#15233e'); ORANGE=colors.HexColor('#ff8f31'); GRAY=colors.HexColor('#42516a'); LIGHT=colors.HexColor('#edf2f8')
# Each tuple: title, subtitle, numbered directions, visual, caution
pages=[
("Before you begin","What JiggaLive does — and what it does not do",[
"Use JL as an at-a-glance pit display on a dedicated laptop and optional external monitor. It does not control the robot, edit the official schedule, track private scouting, or replace field volunteers.",
"Coach: gather the approved 2027.1.0 ZIP, a laptop running Python 3.10 or newer, power supply, browser, and optional wired HDMI display. For live mode, obtain a private team TBA read-key TXT file and an optional separate Nexus key.",
"Operator: start with historical replay if this is your first day. It runs without internet or real keys.",
"JL is local to this laptop. It is not JG or JS; there is no Bluetooth pairing or Junction setup in JL."
],"01-replay-landscape.png","Practice captures show historical Belleville 2026 and simulated queue/disconnect states. They are not live event measurements."),
("Install or upgrade","Coach / installer • use the official release ZIP",[
"Visit https://github.com/Team6344/JiggaLive/releases/tag/v2027.1.0 on the coach laptop. Download JiggaLive-2027.1.0.zip and extract it to a stable folder you can find again, such as Documents.",
"Open the extracted JiggaLive-2027.1.0 folder. It should contain server.py, start.sh, background.sh, model.py, web/ and docs/. Do not run scripts directly from inside the ZIP.",
"Open a terminal in that folder using your desktop's file manager. Run pwd and ls if unsure which folder is open; the listed folder should contain background.sh and server.py.",
"Run python3 --version; Python 3.10 or later is required, with no extra packages. If Python is absent, ask the coach to install it using the OS package manager.",
"If an older Lab instance runs, stop it from the old Lab folder with bash background.sh stop (or Ctrl+C in its old foreground terminal). Do not delete old data or overwrite the production folder."
],None,"Production header has no LAB ribbon. Stable configuration is separate from Lab; do not copy Lab config or publish the key."),
("Start in the background","Linux / Omarchy • recommended competition launch",[
"In the extracted production folder's terminal, run: bash background.sh start",
"Wait for “JL ready: http://127.0.0.1:8765 (you can close this terminal)” or the already-running message. If ready, open that address in your browser.",
"Look for JiggaLive and version 2027.1.0 in the header/footer. On first launch, the screen displays HISTORICAL REPLAY.",
"You may close the terminal when the background service is ready. Leave the laptop awake and browser open while needed.",
"To see whether the process is running, open the same folder's terminal and enter bash background.sh status. To stop, use bash background.sh stop. Start again manually after reboot."
],None,"Background requires a working systemd user session. “Ready” is a local server check, not proof of competition internet or current event data."),
("Foreground fallback","Linux • also useful for first-time practice",[
"If background start fails, first check whether a foreground JL or Lab instance already occupies port 8765. Stop the old instance normally.",
"In the extracted folder run bash start.sh. Wait for the printed local URL and open it in the browser.",
"Keep this terminal open. Closing it can stop the dashboard. Ctrl+C in that terminal stops the server; then close the browser tab.",
"For an isolated second foreground instance, use bash start.sh --port 8766 and browse http://127.0.0.1:8766. Do not run on the same port with another JL.",
"On Windows/macOS with Python 3.10+, use python server.py or python3 server.py in the extracted folder. The bundled background helper is Linux only."
],None,"Do not expose port 8765 to the LAN or internet; JL binds to the laptop's localhost. Ask the coach if the browser cannot reach it."),
("Display at the pit","Turn the laptop into your at-a-glance monitor",[
"Connect the monitor or television by an approved video cable, if used. Select its input and configure the laptop display to mirror or extend as appropriate.",
"Open http://127.0.0.1:8765 in the browser. Press F11 to enter full-screen (F11 again to exit; browser behavior may vary). Set OS display scaling/readability with the coach.",
"Use landscape for pit display. Check the top bar, right Next match card and lower standings are visible without browser scrolling at normal viewing distance.",
"Plug the laptop into approved AC power. Arrange the cable safely and keep the display awake using approved OS settings.",
"Do not show Settings, key file names or private desktop windows on the pit-facing monitor while configuring; exit full-screen and configure privately."
],"16-pit-monitor-1080p.png","This is a 1920×1080 local-browser capture. Laptop resolutions 1280×720 and 1366×768 were also tested; real HDMI and distance remain physical checks."),
("Read the dashboard in 15 seconds","Student operator • identify the next match, not a guessed queue",[
"Top bar: read the event and status. Replay is a historical exercise; Connected means a successful recent source fetch, not verified field time; Offline means data is not live.",
"Upper-right Next match: read the match number, station, scheduled or estimated time, and the three teams on each alliance. Your team number is visually emphasized.",
"Matches before ours is the count of unplayed scheduled matches ahead of your team's next match. Never treat it as a queue call; confirm with a queuer.",
"Middle-right: rank, W–L–T (wins/losses/ties), RP average when TBA identifies that field. Below: rotating standings. For replay these standings are unofficial W–L–T, not official RP.",
"Left: webcast if available; below it, last posted result, unplayed match count and scored/total event progress. Video is delayed and last result is the last scored match in schedule order."
],"01-replay-landscape.png","Example: QUAL 8, station RED 1, one unplayed match before ours. This is historical, not a current call."),
("Replay from first launch","Run a practice event before entering any key",[
"On a clean production launch the default event is 2026mibel, team 6344, Historical replay. Initial cursor is after six of the first 20 Belleville qualifying matches.",
"Observe QUAL 8 and Matches before ours = 1. At bottom click Next once and confirm progress 7/20; click Next again to reach QUAL 16, progress 8/20 and W–L–T 2–0–0.",
"Click Previous to step back one recorded result. The replay stops at 20/20 or cannot step before 0/20.",
"Click Advance automatically to increase replay by one match every five seconds; click Pause replay to stop. If the replay reaches 20 or you simulate offline, auto advance stops.",
"Use the archived video only as an optional independent recording; it is not synchronized with the replay clock. No real key or connection is required for replay results."
],"08-after-two-matches.png","The event's replay standings rank only the 20-match subset by win rate with deterministic tie ordering. Do not compare replay rank or RP to official standings."),
("Change event and team","Coach • only once per event; configure privately",[
"Open ⚙ Settings at the upper-right. Under Mode, choose Event data (The Blue Alliance) for real public event information, or leave Historical replay (no key required) for practice.",
"Enter your team number (6344 for Yale Jiggawattz) and the exact TBA event key, from the event URL following /event/. Example 2026mibel is historical Belleville, not a 2027 competition.",
"An event key must contain a four-digit year beginning 20 and 2–20 letters/digits afterward; team number 1–999999. Do not guess a future season key.",
"Before Apply settings in event mode, ensure approved internet and import a TBA read key as shown next. A Nexus key is optional.",
"If setting up for practice, keep replay. The supplied replay is always the 2026 Belleville data; entering another event key does not turn it into a different historical replay."
],"21-settings-top-crop.png","Changing team/event prevents a wrong cached event/team from being displayed. With no matching data, expect Loading or Offline; don't assume missing schedule means an empty competition."),
("Import the private TBA read key","Coach • small TXT file; no hard-coded key",[
"In Settings, find TBA read key file (.txt). Click Choose File/Browse and select the coach's local TXT containing only the key, no labels or quotes.",
"Use a small plain-text file (at most 2048 bytes). The key text itself must be 8–256 letters, digits, underscores or hyphens; surrounding whitespace/newline is accepted.",
"Confirm the chosen file name, not its contents. Click Apply settings at the bottom of Settings. In Event data mode the server checks the key when it fetches public event data.",
"Reopen Settings: Key saved locally means the file was accepted and saved, not necessarily that the API recognized the key. Look for a correct event and Connected; HTTP 401/403 needs a coach to verify the key.",
"Leave the file input blank later to retain the key. To replace, select a new private TXT; to remove it, check Remove saved TBA key and Apply settings."
],"23-key-file-crop.png","Screenshot uses a dummy key in replay. Never send a real key in screenshots, chat, GitHub, logs or student files."),
("Nexus is separate","Coach • optional current queue data",[
"Ask the event's coach/queuer whether the event uses Nexus and whether you have an approved Nexus read key.",
"In Settings locate Optional Nexus API key file (.txt), choose that separate key file and click Apply settings. Do not reuse the TBA key for Nexus.",
"Reopen Settings to confirm optional key saving. If not configured, the dashboard correctly shows Queue not configured / Check official queuer when using live event data.",
"If the event has no Nexus or its key fails, the app should still show TBA schedule and ranks when TBA is available. Nexus cannot replace TBA and is not mandatory.",
"To update or remove a Nexus key, use its own file picker or Remove saved Nexus key checkbox, then Apply settings."
],"24-key-saved-crop.png","The browser only shows whether keys are saved locally; the original secret is not returned in the configuration API."),
("Confirm event data","Coach • acceptance, not replay",[
"Select Event data (The Blue Alliance), correct team and event key, choose TBA read key TXT if no key is saved, and Apply settings.",
"Wait for the application to fetch. It polls TBA every 30 seconds; the browser reads local state about every 2.5 seconds. Check status and Last fetch time, and compare event to the official schedule.",
"Verify our next match, station, alliance and team numbers against TBA or official event results; compare current rank and record too.",
"A completed historical event can legitimately display NO MATCH; an event before schedule publication can show Awaiting schedule or Awaiting rankings.",
"If mode is Event data and no TBA key is configured, Offline and the prompt Import your TBA key in Settings. are expected. Configure the key or return to Replay."
],"13-live-mode-no-key.png","No live credentials were used for documentation testing. Connected does not guarantee webcast, current queues, or real-time FMS synchronization."),
("How live information flows","Look at the source before making a decision",[
"TBA is trusted for the displayed public match schedule, alliance station order, scores, qualification rank and published webcast listings. It is read-only.",
"Nexus (when configured and current) supplies queue calls. JL checks event identity, match label and lineup/order; it retains TBA schedule data when the sources disagree.",
"The local server stores the last successful TBA snapshot for its active event and team. The browser displays it; no student records, uploads or AI processing are part of JL.",
"Use official volunteers as the final authority. JL cannot score, move a robot, approve inspection or order queuing."
],"19-source-diagram.png","No live Bluetooth relationship with JG/JS. Each app has its own job; JL only needs permitted internet for public live updates and video."),
("Handle a queue disagreement","Student • stop guessing; ask an official queuer",[
"In Event data mode, a red warning such as lineup differs, replay, TBA shows result or schedule not verified means the sources do not line up.",
"Do not change your alliance or station based on Nexus. Read the original TBA Next match card and check with the official queuer immediately.",
"If queue is unavailable, not current, or unconfigured, treat it as no verified live queue. Another team's normal queue call is not itself a conflict.",
"Practice: from Replay click Simulate conflict. Verify red SIMULATION: lineup differs appears while Next match stays the same. Click Clear conflict to restore normal replay."
],"09-simulated-conflict.png","The red example is simulated. The app does not modify either service, and official instructions always override the local display."),
("Rotate standings","Make the ranking readable from across the pit",[
"Open Settings and scroll to Standings rotation. Automatically rotate standings is enabled by default.",
"Set Full-list scroll (seconds) 20 by default (range 2–180), Pause at top/bottom 2 (0–60), Pause on our team 45 (2–600). Apply settings.",
"JL centers your team's row, moves to first place, pauses, moves down through the full standings, pauses at last place, then returns to your team. It repeats.",
"Practice faster: set 2, 1, 2 to observe a whole cycle within seconds, then restore 20, 2, 45 for pit use. Deactivate the rotation checkbox and Apply if you want a stationary centered list.",
"Rotation resets around your team's row on resize, changing data/context, returning to visible tab, or closing Settings."
],"22-settings-bottom-crop.png","Full-list scroll is the time for moving across the whole list; shorter segments take proportionally less. If all rows fit, no scrolling is necessary."),
("What a rotation looks like","Watch it; don't chase the scrolling",[
"First place: JL scrolls to rank 1 and pauses for the top/bottom interval.",
"Last place: JL sweeps down the list and pauses again.",
"Your team: JL returns to the highlighted team row and holds it for the configured team interval.",
"Other rows remain readable while passing. The highlighted row is your configured team, not necessarily the best-ranked team."
],"20-rotation-visual.png","Shown using the released app and an accelerated 2/1/2 second replay configuration. Restore your intended settings before competition."),
("Webcast on the display","Optional • internet is required to play video",[
"When the event has a supported official webcast listed, the left card shows AVAILABLE and the matching action. Play muted starts a supported YouTube embed.",
"For Twitch or if the embedded player cannot load, click Open webcast to open its provider in another tab. JL currently uses the first supported listing, not a separate channel selector.",
"Use the provider's own controls to choose quality and audio. Keep it muted if the pit needs to hear official announcements. Lower quality saves cellular data.",
"Click Stop video to unload the embedded player; if you opened the provider tab, close that tab separately.",
"In replay the optional archived Q8 video is not a live broadcast and does not follow replay timing. Without network or a supported feed, video will not play."
],"01-replay-landscape.png","Embedded playback and external provider timing require physical acceptance. Video may lag actual field action; never make queue decisions from the video."),
("When the laptop loses internet","Student • Offline is a clear warning",[
"JL keeps the last matching successful event/team snapshot; on a fetch error or data more than 90 seconds old it marks that snapshot Offline.",
"Check the header and Last fetch time (local fetch, not official field time), CACHED tag and queue message. Queue not live means follow officials only.",
"JL stops embedded video when offline and hides video actions. An external video tab is separate; close it yourself. Unplayed match counts can be stale.",
"Check that the permitted internet link is still connected. Wait for the next fetch; JL retries automatically. Once Connected, check the date/time and official lineup before trusting information again.",
"Practice: click Simulate offline in Replay, observe Offline and disabled advance controls; click Reconnect replay to resume."
],"10-simulated-offline.png","If no snapshot ever succeeded for this event/team, there is no cached schedule to show. An offline dashboard is not a substitute for the official queue."),
("Approved connection and iPhone tethering","Coach • before any competition networking",[
"Review current season's FIRST wireless rules at kickoff and confirm the intended connection with the FTA/event staff. Never create a team Wi-Fi hotspot at competition or join reserved field/webcast networks.",
"Use an explicitly permitted wired internet path if available. Wired iPhone tethering on Linux may work with compatible kernel/user-space support, carrier plan and data allowance; the target laptop must prove it.",
"Pre-event at home, test a known data-capable cable from iPhone to Linux laptop. Follow the phone's trust/tethering prompts and carrier settings only in that test environment; confirm the laptop sees a working wired network.",
"At competition use only the method and settings approved by event staff. Ensure no team-generated wireless network is operating. If the phone cannot provide USB-only connectivity without an unwanted hotspot, do not use it there.",
"Unplug/reconnect during a supervised pre-event test. Confirm JL goes Offline, keeps its cached schedule, resumes after reconnection, and measure actual cellular/video data usage."
],None,"2027 rules were not yet available at documentation drafting. USB tethering, live video, and physical systemd startup are not confirmed; no internet workaround is required for Replay."),
("If the dashboard fails","Choose the least disruptive recovery",[
"Browser connection refused / blank: check production folder and local URL. If JL worked recently and suddenly fails, restart the laptop normally and relaunch once before changing settings.",
"Wrong version or port occupied: stop the old Lab service/foreground session; start production. For background diagnostics: bash background.sh status and journalctl --user -u jiggalive.service -n 30.",
"Key rejected or HTTP 401/403: ask coach to import valid private key in the appropriate picker; saved-key status does not establish API success.",
"Wrong event or NO MATCH: verify exact key/team and whether the schedule is published or complete. Offline: check approved network and last fetch; allow automatic retry.",
"Queue missing or red disagreement: follow official queuer. Video unavailable: confirm official feed listing, permitted connectivity; use Open webcast when shown or keep display without video."
],None,"Never clear or expose configuration to debug a temporary network failure. Report a reproducible symptom without secrets via the team's GitHub issue tracker."),
("Privacy, shutdown and handoff","Student operator and coach",[
"JL uses only public event data; no student logins, private scouting notes or individual profiles are part of the display.",
"Coach: keys are stored locally in config.json (mode 0600) under ~/.local/share/jiggalive/ or $XDG_DATA_HOME/jiggalive/. Never publish or share that folder; public cache is separate.",
"At end of shift, confirm official queue handoff, stop embedded video, close external video tab, close full-screen browser if not leaving display for another operator.",
"If ending the day: stop JL with bash background.sh stop in the production folder, or Ctrl+C in foreground terminal. Close laptop only after saving any unrelated work.",
"After reboot start manually. This release does not automatically start JL at login."
],None,"Internet requests only use required read-key headers to fixed TBA/Nexus hosts; browser webcast playback connects to the provider separately. No runtime AI or remote data upload."),
("Student practice challenge","Do this with a partner and no coaching",[
"Start a clean practice launch (ask coach for an isolated replay instance), enter full-screen, and show your partner event, mode, next match, station, rank and unplayed count.",
"Press Next twice; report QUAL 16 and the 2–0–0 record. Explain why replay RP is absent. Use Previous then Next to demonstrate reversibility.",
"Simulate conflict. Say what you would do in the pit; clear it. Simulate offline. Identify what is retained and which controls are disabled; reconnect replay.",
"Set accelerated rotation to 2/1/2 seconds; observe first, last and your highlighted rank. Restore the team's settings. Do not import real keys into practice.",
"Explain how to stop the foreground/background process appropriately and how to recover if the display stops. Have your coach tick the acceptance checklist."
],"11-reconnected.png","Pass when a first-time student follows these directions and can explain queue authority and offline data; automated tests do not prove human usability."),
("Coach's pre-event acceptance","Do all physical checks before trusting a live display",[
"On the target Omarchy laptop start production in background; close terminal and verify dashboard continues. Reboot, restart explicitly, verify stop.",
"Confirm an approved wired internet method with FTA and test live TBA read-key import, event, schedule and rank against official results. Test optional Nexus if event supports it.",
"Test supported webcast playback, provider fallback and video audio/quality without disrupting pit communications. Check sustained cellular data usage if applicable.",
"Disconnect the internet while on a known populated event: Offline, matching cached data, no live queue or video; reconnect and verify updated timestamps and values.",
"Confirm readability at intended monitor distance, power/cable safe, and continuous operation through a normal shift. Have a new student complete practice using only the guide."
],None,"Do not declare live readiness from simulation. Sign off these checks with date, coach and event; leave any untested item open.")
]
# Visuals using explicit diagrams and released screenshots, not fabricated UI.
def diagram():
    im=Image.new('RGB',(1600,900),'#f4f7fb');d=ImageDraw.Draw(im)
    ft=ImageFont.truetype(BOLD,44);f=ImageFont.truetype(FONT,32);small=ImageFont.truetype(FONT,26)
    def box(x,y,w,h,title,body,bg='#15233e'):
        d.rounded_rectangle((x,y,x+w,y+h),radius=24,fill=bg)
        d.text((x+25,y+22),title,font=ft,fill='#ff9c4a')
        for i,line in enumerate(textwrap.wrap(body,width=max(16,int((w-45)/17)))):d.text((x+25,y+86+i*41),line,font=f,fill='white')
    def arrow(x1,y1,x2,y2,lab):
        d.line((x1,y1,x2,y2),fill='#45536c',width=8)
        import math
        a=math.atan2(y2-y1,x2-x1);d.polygon([(x2,y2),(x2-24*math.cos(a-.5),y2-24*math.sin(a-.5)),(x2-24*math.cos(a+.5),y2-24*math.sin(a+.5))],fill='#45536c')
        if lab: d.text(((x1+x2)//2+15,(y1+y2)//2-44),lab,font=small,fill='#15233e')
    box(35,65,690,225,'The Blue Alliance','Public schedule, scores, ranking, lineups, listed webcasts.')
    box(875,65,690,225,'Nexus (optional)','Current queue call; verify event, match and station order.')
    box(425,380,750,230,'JiggaLive laptop','Read-only requests; local cache. TBA retained on disagreement.')
    arrow(380,290,600,380,'');arrow(1220,290,990,380,'')
    box(425,700,750,165,'Pit screen','Current or cached data; status clearly indicated.')
    arrow(800,610,800,700,'Local')
    d.text((40,712),'Official queuer',font=small,fill='#15233e');d.text((40,750),'is final authority.',font=small,fill='#15233e')
    im.save(IMG/'19-source-diagram.png')
    out=Image.new('RGB',(1600,610),'#f4f7fb');dr=ImageDraw.Draw(out)
    for idx,(file,label) in enumerate([('05-standings-first.png','1 · FIRST PLACE'),('06-standings-last.png','2 · LAST PLACE'),('07-standings-own.png','3 · OUR TEAM')]):
        src=Image.open(IMG/file).convert('RGB');crop=src.crop((998,540,1590,850));crop.thumbnail((492,710));x=30+idx*525
        dr.text((x,35),label,font=ImageFont.truetype(BOLD,36),fill='#15233e');out.paste(crop,(x,105))
    dr.text((35,510),'Actual screen crops — accelerated replay cycle (2s / 1s / 2s)',font=f,fill='#15233e')
    out.save(IMG/'20-rotation-visual.png')
    for n,src,box in [('21-settings-top-crop.png','02-settings-top.png',(480,45,1120,783)),('22-settings-bottom-crop.png','03-settings-bottom.png',(480,400,1120,855)),('23-key-file-crop.png','04-key-file-selected.png',(480,115,1120,735)),('24-key-saved-crop.png','12-key-saved.png',(480,160,1120,775))]:
        Image.open(IMG/src).crop(box).save(IMG/n)
diagram()

# Stylish consistent printable booklet; page title, steps, image, caution.
style=ParagraphStyle('body',fontName='DV',fontSize=11,leading=15,textColor=NAVY,spaceAfter=0)
sub=ParagraphStyle('sub',fontName='DV',fontSize=10.5,leading=14,textColor=GRAY)
note=ParagraphStyle('note',fontName='DV',fontSize=10,leading=14,textColor=NAVY)
def pdraw(c,txt,x,y,w,sty=style):
    p=Paragraph(escape(txt),sty);ww,h=p.wrap(w,1000);p.drawOn(c,x,y-h);return y-h
def frame(c,n,short='Operations & training manual'):
    c.setFillColor(NAVY);c.rect(0,718,612,74,fill=1,stroke=0)
    c.setFillColor(colors.white);c.roundRect(30,733,60,44,5,fill=1,stroke=0);c.drawImage(str(DOC/'brand/logo.png'),34,735,width=52,height=42,preserveAspectRatio=True,anchor='c',mask='auto')
    c.setFont('DV-B',23);c.setFillColor(colors.white);c.drawString(99,753,'Jigga');c.setFillColor(ORANGE);c.drawString(163,753,'Live')
    c.setFont('DV',9);c.setFillColor(colors.white);c.drawString(100,736,'YALE JIGGAWATTZ  |  FRC TEAM 6344  |  2027.1.0')
    c.setStrokeColor(ORANGE);c.setLineWidth(3);c.line(0,718,612,718);c.setStrokeColor(LIGHT);c.setLineWidth(1);c.line(36,42,576,42)
    c.setFillColor(GRAY);c.setFont('DV',8);c.drawString(36,24,'JiggaLive 2027.1.0  •  Team 6344   |   '+short);c.drawRightString(576,24,str(n))
def title(c,t,s):
    c.setFont('DV-B',19);c.setFillColor(NAVY);c.drawString(36,680,t)
    return pdraw(c,s,36,663,540,sub)-18
def page(c,row,n,short):
    t,s,steps,img,warn=row;frame(c,n,short); y=title(c,t,s)
    for i,step in enumerate(steps,1):
        c.setFillColor(NAVY);c.roundRect(36,y-17,20,18,5,fill=1,stroke=0);c.setFont('DV-B',10);c.setFillColor(colors.white);c.drawCentredString(46,y-13,str(i))
        y=pdraw(c,step,66,y,510)-9
    if img:
        path=IMG/img; im=Image.open(path);w,h=im.size
        # Use remaining space with max image width; preserve aspect, don't crop.
        avail=y-145; ww=min(540,avail*w/h);hh=ww*h/w
        if hh<120:raise RuntimeError(f'Not enough image room: {t} {hh}')
        c.drawImage(str(path),(612-ww)/2,y-hh,width=ww,height=hh);y-=hh+11
    p=Paragraph(escape(warn),note);_,nh=p.wrap(516,1000);bottom=64;top=bottom+nh+18
    if y<top: raise RuntimeError(f'Overlap {t} {y}<{top}')
    c.setFillColor(LIGHT);c.roundRect(36,bottom,540,nh+18,6,fill=1,stroke=0);c.setFillColor(ORANGE);c.rect(36,bottom,4,nh+18,fill=1,stroke=0);p.drawOn(c,48,bottom+9)
    c.showPage()
def booklet(name,sel,short):
    c=canvas.Canvas(str(PRINT/name),pagesize=(612,792));c.setTitle('JiggaLive '+short+' | 2027.1.0')
    frame(c,1,short);y=title(c,short,'Start here. Choose a workflow below or follow the full sequence.')
    for idx,ri in enumerate(sel):
        row=pages[ri];c.setFillColor(NAVY);c.setFont('DV',10);c.drawString(42,y,row[0]);c.drawRightString(565,y,str(idx+2));c.linkRect('',f'p{idx}',(36,y-4,576,y+13),relative=0,thickness=0);y-=23
    if y<80:raise RuntimeError('TOC overflow')
    c.setFillColor(GRAY);c.setFont('DV',9);c.drawString(42,65,'Actual release UI; historical/simulated examples. Physical acceptance still required.')
    c.showPage()
    for idx,ri in enumerate(sel):
        c.bookmarkPage(f'p{idx}');c.addOutlineEntry(pages[ri][0],f'p{idx}',level=0);page(c,pages[ri],idx+2,short)
    c.save()
def checklist():
    c=canvas.Canvas(str(PRINT/'JiggaLive-2027.1.0-Setup-Checklist.pdf'),pagesize=(612,792));c.setTitle('JiggaLive 2027.1.0 | setup and acceptance checklist')
    frame(c,1,'Setup & acceptance checklist');y=title(c,'Pit setup checklist','Coach: check each item on the actual laptop, before competition.')
    for group,items in [
('Before leaving for event',['Current rules and FTA approval for wired internet; no team hotspot','Production ZIP extracted, Python 3.10+, power, display and approved cable','Start background; close terminal; verify local dashboard; reboot/relaunch','Private TBA read-key TXT and optional distinct Nexus key ready']),
('At setup in pit',['Connect approved power/display; keep laptop awake; F11 landscape','Settings: exact team/event, Event data, TBA file; Apply, verify Connected + Last fetch','Compare next match, station, score/rank to official sources; Nexus if available','Test webcast/fallback muted and approved bandwidth; no need for video to run JL']),
('Rehearse recovery',['Student identifies next match, station and actual official queue authority','Replay: move two matches; simulate conflict; explain TBA retained; clear','Replay: simulate offline/reconnect; explain cached data and video unavailable','Live approved link disconnect/reconnect; verify cache, freshness and update']),
('End of day',['Stop video, close separate external webcast tab; stop local server','Keys/config remain private; coach verifies status and records unresolved checks'])]:
        c.setFillColor(NAVY);c.setFont('DV-B',11);c.drawString(36,y,group);y-=19
        for item in items:
            c.setStrokeColor(NAVY);c.rect(39,y-5,10,10,stroke=1,fill=0);y=pdraw(c,item,58,y+7,517,sub)-9
        y-=6
    c.setFont('DV',9);c.setFillColor(GRAY);c.drawString(36,58,'Event: __________________  Date: __________  Coach: __________________')
    c.save()
def operator():
    c=canvas.Canvas(str(PRINT/'JiggaLive-2027.1.0-Pit-Quick-Reference.pdf'),pagesize=(612,792));c.setTitle('JiggaLive 2027.1.0 | pit quick reference');frame(c,1,'Pit quick reference')
    y=title(c,'Pit quick reference','Post beside the screen. Students normally watch rather than change settings.')
    for title_,body in [('START','Open http://127.0.0.1:8765; F11 full-screen. Confirm correct event, team, Event data, and recent Last fetch.'),('READ NEXT MATCH','Station + lineup + match number are in the right card. Matches before ours is not a queue call. Confirm official queue.'),('CONNECTED','Recent public fetch; verify official queue. Replay means historical practice.'),('RED WARNING','Sources differ. Do not guess or change assignments; retain TBA lineup and ask the official queuer.'),('OFFLINE','Cached information is not live. No confirmed live queue/video. Follow official staff and restore approved connection.'),('END','Stop video, close separate webcast tab. Coach stops background server or presses Ctrl+C in foreground.')]:
        c.setFillColor(NAVY);c.setFont('DV-B',12);c.drawString(36,y,title_);y=pdraw(c,body,36,y-10,540,style)-16
    im=Image.open(IMG/'14-laptop-1280.png');w,h=im.size;ww=min(540,(y-57)*w/h);hh=ww*h/w;c.drawImage(str(IMG/'14-laptop-1280.png'),(612-ww)/2,y-hh,width=ww,height=hh);c.save()
booklet('JiggaLive-2027.1.0-Operations-and-Training-Manual.pdf',list(range(len(pages))),'Operations & training manual')
booklet('JiggaLive-2027.1.0-Setup-and-Recovery-Guide.pdf',[0,1,2,3,4,7,8,9,10,11,12,16,17,18,19,21],'Setup & recovery guide')
checklist();operator()

# Browser and GitHub-readable text equivalents. Same content as printed guides.
groups={
'INSTALL.md':('Install and upgrade',[0,1,2,3,4,7,8,9,10]),
'OPERATION.md':('Pit operator and replay workflow',[5,6,12,13,14,15,19,20]),
'DATA-AND-CONNECTIVITY.md':('Data, offline operation and privacy',[11,12,16,17,19]),
'TROUBLESHOOTING.md':('Troubleshooting and recovery',[10,12,16,18]),
'TESTING.md':('Pre-event acceptance and testing',[20,21])
}
for fname,(heading,inds) in groups.items():
    lines=[f'# {heading} · JiggaLive 2027.1.0','','[Operations manual](print/JiggaLive-2027.1.0-Operations-and-Training-Manual.pdf) · [Setup checklist](print/JiggaLive-2027.1.0-Setup-Checklist.pdf)','']
    for i in inds:
        t,s,steps,img,warn=pages[i];lines += ['## '+t,'',s,'']+[f'{j}. {step}' for j,step in enumerate(steps,1)]+['']
        if img:lines+= [f'![{t} — historical/simulated release UI or labeled diagram](screenshots/{img})','']
        lines += ['> '+warn,'']
    (DOC/fname).write_text('\n'.join(lines)+'\n')
(DOC/'SCREENSHOTS.md').write_text('# Actual JiggaLive 2027.1.0 release UI\n\nEvery screen below was captured from an isolated local instance of the released app. Historical replay and simulations, not live event data. The source diagram is an illustration and rotation visual is a montage of actual crops.\n\n'+ '\n'.join(f'![{p.stem}](screenshots/{p.name})\n' for p in sorted(IMG.glob('*.png')) if p.name[:2].isdigit())+'\n')
