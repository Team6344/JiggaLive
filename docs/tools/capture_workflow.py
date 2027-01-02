from pathlib import Path
from playwright.sync_api import sync_playwright
import subprocess, tempfile, json, urllib.request, time, os
src=Path(__file__).resolve().parents[2]; out=src/'docs/screenshots'; out.mkdir(exist_ok=True); CH=os.environ.get('CHROME_PATH')
with tempfile.TemporaryDirectory(prefix='jl-guide-') as tmp:
    # Actual released foreground launcher. Isolated storage & alternate local port.
    p=subprocess.Popen(['bash','start.sh','--port','18766','--data-dir',tmp],cwd=src,stdout=subprocess.PIPE,text=True)
    try:
        assert 'http://127.0.0.1:18766' in p.stdout.readline()
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path=CH or None,args=['--no-sandbox']); pg=b.new_page(viewport={'width':1600,'height':900}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
            def shot(name): pg.screenshot(path=str(out/(name+'.png')),animations='disabled')
            def click(i): pg.locator('#'+i).click()
            def wait(text,selector): pg.locator(selector).filter(has_text=text).wait_for()
            pg.goto('http://127.0.0.1:18766'); wait('QUAL 8','#next'); shot('01-replay-landscape')
            assert pg.locator('#ahead').inner_text()=='1'; assert pg.locator('#near-rows tr').count()==39
            click('settings'); pg.locator('#settings-panel').wait_for(); shot('02-settings-top'); pg.locator('#scroll-seconds').scroll_into_view_if_needed(); shot('03-settings-bottom')
            pg.locator('#scroll-seconds').fill('2'); pg.locator('#end-pause').fill('1'); pg.locator('#team-pause').fill('2'); pg.locator('#tba-file').set_input_files({'name':'practice-key.txt','mimeType':'text/plain','buffer':b'dummy-practice-key-123\n'}); pg.locator('#tba-file').scroll_into_view_if_needed(); shot('04-key-file-selected'); pg.locator('#config-form button[type=submit]').click(); pg.locator('#settings-panel').wait_for(state='hidden')
            measure=lambda:pg.locator('#standings-scroll').evaluate('(e)=>({top:e.scrollTop,max:e.scrollHeight-e.clientHeight,highlight:e.querySelector(".highlight").getBoundingClientRect().top-e.getBoundingClientRect().top,height:e.clientHeight})')
            got_top=got_end=got_return=False
            for i in range(130):
                pg.wait_for_timeout(100); m=measure()
                if not got_top and m['top']<2: got_top=True;shot('05-standings-first')
                if got_top and not got_end and m['max']-m['top']<2: got_end=True;shot('06-standings-last')
                if got_end and m['highlight']>=20 and m['highlight']<m['height']-20 and abs(m['top']-m['max'])>10: got_return=True;shot('07-standings-own');break
            assert got_top and got_end and got_return
            click('next-replay'); wait('7/20','#progress');click('next-replay');wait('QUAL 16','#next');assert pg.locator('#record').inner_text()=='2–0–0';shot('08-after-two-matches')
            click('simulate-conflict');pg.locator('.queue.conflict').wait_for();assert pg.locator('#next').inner_text()=='QUAL 16';shot('09-simulated-conflict')
            click('simulate-conflict');pg.locator('.queue.conflict').wait_for(state='hidden');click('offline');wait('Offline','#conn');assert pg.locator('#next-replay').is_disabled();assert pg.locator('#watch').is_hidden();shot('10-simulated-offline');click('offline');wait('Replay','#conn');shot('11-reconnected')
            click('settings');pg.locator('#settings-panel').wait_for();assert 'Key saved locally' in pg.locator('#tba-status').inner_text();shot('12-key-saved');pg.locator('#clear-tba').check();pg.locator('#config-mode').select_option('live');pg.locator('#config-form button[type=submit]').click();pg.locator('#settings-panel').wait_for(state='hidden');wait('Offline','#conn');wait('Import your TBA key','#updated');shot('13-live-mode-no-key')
            click('settings');pg.locator('#settings-panel').wait_for();pg.locator('#config-mode').select_option('replay');pg.locator('#scroll-enabled').uncheck();pg.locator('#config-form button[type=submit]').click();pg.locator('#settings-panel').wait_for(state='hidden');wait('Replay','#conn')
            for w,h,name in [(1280,720,'14-laptop-1280'),(1366,768,'15-laptop-1366'),(1920,1080,'16-pit-monitor-1080p'),(600,960,'17-portrait-reference')]:
                pg.set_viewport_size({'width':w,'height':h});pg.wait_for_timeout(250);dims=pg.evaluate('({w:document.documentElement.scrollWidth,h:document.documentElement.scrollHeight})');assert dims['w']<=w;assert w<1100 or dims['h']<=h;shot(name)
            pg.locator('#settings').click();pg.locator('#settings-panel').wait_for();shot('18-portrait-settings');click('dismiss'); assert not errs,errs
            cfg=json.load(urllib.request.urlopen('http://127.0.0.1:18766/api/config'));assert cfg['version']=='2027.1.0' and not cfg['hasTba'] and not cfg['hasNexus'];assert not cfg['scrollEnabled'];assert cfg['mode']=='replay';assert 'tbaKey' not in cfg
            b.close()
        print('18 new captures, actual release UI. Passed rotation endpoints/own return, next/record, simulated conflict/offline, redacted key import/removal, missing-key event mode, 1280/1366/1920 landscape and 600 portrait. No provider calls or credentials, no console exceptions.')
    finally:
        p.terminate();p.wait(timeout=8)
