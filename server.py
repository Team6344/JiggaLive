#!/usr/bin/env python3
"""JiggaLive 2027.1.0. GPL-3.0-only."""
import argparse, json, os, re, time, threading, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from model import replay, snapshot, reconcile_queue

VERSION="2027.1.0"
ROOT=Path(__file__).resolve().parent
STATE=Path(os.environ.get("XDG_DATA_HOME",Path.home()/".local/share"))/"jiggalive"
POLL_SECONDS=30
SCROLL_DEFAULTS={"scrollEnabled":True,"scrollSeconds":20,"endPauseSeconds":2,"teamPauseSeconds":45}

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs): return None

def read_json(url,header,key):
    req=urllib.request.Request(url,headers={header:key,"Accept":"application/json","User-Agent":"JiggaLive/"+VERSION})
    try:
        with urllib.request.build_opener(NoRedirect).open(req,timeout=10) as r:
            data=r.read(8_000_001)
            if len(data)>8_000_000: raise ValueError("Response too large")
            return json.loads(data)
    except urllib.error.HTTPError as e:
        raise ValueError(f"HTTP {e.code}") from None
    except (urllib.error.URLError,TimeoutError,OSError):
        raise ValueError("Network unavailable") from None

def tba(event,key):
    base="https://www.thebluealliance.com/api/v3/event/"+event
    with ThreadPoolExecutor(max_workers=3) as ex:
        tasks=[ex.submit(read_json,base+suffix,"X-TBA-Auth-Key",key) for suffix in ("","/matches/simple","/rankings")]
        e,m=tasks[0].result(),tasks[1].result()
        try:r=tasks[2].result()
        except ValueError as ex:
            if str(ex)=="HTTP 404":r={}
            else:raise
        if r is None:r={}
    if not isinstance(e,dict) or e.get("key")!=event or not isinstance(m,list) or not isinstance(r,dict):
        raise ValueError("Unexpected TBA response")
    return e,m,r

def get_queue(event,key,now,matches,team):
    if not key:return {"text":"Queue not configured","source":"Check official queuer","state":"unavailable"}
    try:
        n=read_json("https://frc.nexus/api/v1/event/"+event,"Nexus-Api-Key",key)
        return reconcile_queue(n,matches,team,now,event)
    except (ValueError,TypeError,AttributeError):return {"text":"Queue unavailable","source":"Check official queuer","state":"unavailable"}

def key_text(value):
    if not isinstance(value,str):raise ValueError("Invalid key file")
    value=value.strip().lstrip("\ufeff").strip()
    if not re.fullmatch(r"[A-Za-z0-9_\-]{8,256}",value):raise ValueError("Expected one API key in a plain-text file.")
    return value

def save_json(path,value):
    path.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
    tmp=path.with_suffix(".tmp")
    fd=os.open(tmp,os.O_WRONLY|os.O_CREAT|os.O_TRUNC,0o600)
    try:
        with os.fdopen(fd,"w") as f:json.dump(value,f);f.flush();os.fsync(f.fileno())
        os.chmod(tmp,0o600);os.replace(tmp,path)
    finally:
        if tmp.exists():tmp.unlink()

def load_json(path,default):
    try:return json.loads(path.read_text())
    except (OSError,ValueError):return default

class Dashboard:
    def __init__(self,state=STATE,fetch=tba,queue=get_queue,clock=time.time):
        self.state=state;self.fetch=fetch;self.queue=queue;self.clock=clock;self.lock=threading.RLock();self.wake=threading.Event()
        self.config={**SCROLL_DEFAULTS,"event":"2026mibel","team":6344,"tbaKey":"","nexusKey":"","mode":"replay",**load_json(state/"config.json",{})}
        self.revision=0;self.cursor=6;self.offline=False;self.conflict=False;self.cache=load_json(state/"cache.json",{})
        self.error=None;self.last_attempt=0
    def public_config(self):
        with self.lock:return {k:self.config[k] for k in ("event","team","mode",*SCROLL_DEFAULTS)}|{"hasTba":bool(self.config["tbaKey"]),"hasNexus":bool(self.config["nexusKey"]),"version":VERSION}
    def update(self,d):
        event=str(d.get("event","")).strip().lower();team=int(d.get("team",6344)); mode=d.get("mode")
        if not re.fullmatch(r"20\d{2}[a-z0-9]{2,20}",event) or not 1<=team<=999999 or mode not in ("live","replay"):
            raise ValueError("Enter a TBA event key (e.g. 2026mibel) and valid team number.")
        with self.lock:
            c=dict(self.config,event=event,team=team,mode=mode)
            for k,lo,hi in (("scrollSeconds",2,180),("endPauseSeconds",0,60),("teamPauseSeconds",2,600)):
                if k in d:
                    v=d[k]
                    if not isinstance(v,int) or isinstance(v,bool) or not lo<=v<=hi:raise ValueError("Invalid scroll timing")
                    c[k]=v
            if "scrollEnabled" in d:
                if not isinstance(d["scrollEnabled"],bool):raise ValueError("Invalid scroll setting")
                c["scrollEnabled"]=d["scrollEnabled"]
            for key in ("tbaKey","nexusKey"):
                if d.get(key):c[key]=key_text(d[key])
                if d.get("clear"+key[0].upper()+key[1:]):c[key]=""
            save_json(self.state/"config.json",c);self.config=c;self.revision+=1;self.error=None;self.offline=False;self.conflict=False
            self.last_attempt=0;self.wake.set()
        return self.public_config()
    def simulate(self,delta=0,offline=None,conflict=None):
        with self.lock:
            if self.config["mode"]!="replay":raise ValueError("Replay controls unavailable in event mode")
            self.cursor=max(0,min(20,self.cursor+int(delta)))
            if offline is not None:self.offline=bool(offline)
            if conflict is not None:self.conflict=bool(conflict)
    def refreshed(self):
        with self.lock:
            c=self.config.copy();rev=self.revision
            if c["mode"]!="live":return
            if not c["tbaKey"]:self.error="Import your TBA key in Settings.";return
            self.last_attempt=self.clock()
        try:
            e,m,r=self.fetch(c["event"],c["tbaKey"]);now=self.clock()
            snap=snapshot(e,m,r,c["team"],now,self.queue(c["event"],c["nexusKey"],now,m,c["team"]))
            with self.lock:
                if rev!=self.revision:return
                save_json(self.state/"cache.json",snap);self.cache=snap;self.error=None
        except Exception as ex:
            # No tracebacks, secrets, request headers, raw payloads or URLs exposed.
            with self.lock:
                if rev==self.revision:self.error=str(ex) if isinstance(ex,ValueError) and re.fullmatch(r"HTTP \d{3}|Network unavailable|Unexpected TBA response|Response too large",str(ex)) else "Event data unavailable"
    def run(self):
        while True:
            self.wake.clear();self.refreshed();self.wake.wait(POLL_SECONDS)
    def view(self):
        with self.lock:
            c=self.config
            if c["mode"]=="replay":
                snap=replay(self.cursor,c["team"])
                snap["simulatedConflict"]=self.conflict
                if self.offline:snap["status"]="offline";snap["queue"]={"text":"Replay · offline","source":"No live queue"}
                elif self.conflict:snap["queue"]={"text":"SIMULATION: lineup differs","source":"TBA / Nexus · confirm with queuer","state":"conflict"}
                return snap
            if self.cache.get("eventKey")==c["event"] and self.cache.get("team")==c["team"]:
                snap=dict(self.cache)
                if "state" not in (snap.get("queue") or {}):snap["queue"]={"text":"Awaiting queue verification","source":"Check official queuer","state":"unavailable"}
                stale=bool(self.error) or self.clock()-snap["updated"]>90
                if stale:
                    snap.update(status="offline",queue={"text":"Queue not live","source":"Check official queuer"},error=self.error or "Updates delayed")
                return snap
            return {"mode":"live","event":c["event"],"eventKey":c["event"],"team":c["team"],"status":"offline" if self.error else "loading",
                    "updated":None,"rankings":[],"next":None,"last":None,"ahead":None,"total":0,"completed":0,"webcasts":[],
                    "queue":{"text":"Queue unavailable","source":"Check official queuer"},"error":self.error,"rankLabel":"Event rank","rpLabel":"RP avg","source":"The Blue Alliance"}

ASSETS={"/":("index.html","text/html; charset=utf-8"),"/style.css":("style.css","text/css"),"/app.js":("app.js","application/javascript"),"/logo.png":("logo.png","image/png"),"/field.webp":("field.webp","image/webp")}
def handler(app,port):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*a): pass
        def send(self,code,data,mime):
            self.send_response(code);self.send_header("Content-Type",mime);self.send_header("Content-Length",str(len(data)))
            self.send_header("Cache-Control","no-store");self.send_header("X-Content-Type-Options","nosniff");self.send_header("Referrer-Policy","strict-origin-when-cross-origin")
            self.send_header("Content-Security-Policy","default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; frame-src https://www.youtube-nocookie.com; connect-src 'self'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'")
            self.end_headers();self.wfile.write(data)
        def json(self,code,data):self.send(code,json.dumps(data).encode(),"application/json")
        def trusted(self):return self.headers.get("Host") in (f"127.0.0.1:{port}",f"localhost:{port}")
        def do_GET(self):
            if not self.trusted():return self.json(403,{"error":"Local access only"})
            if self.path=="/api/state":return self.json(200,app.view()|{"display":{k:app.public_config()[k] for k in SCROLL_DEFAULTS}})
            if self.path=="/api/config":return self.json(200,app.public_config())
            if self.path in ASSETS:
                f,m=ASSETS[self.path];return self.send(200,(ROOT/"web"/f).read_bytes(),m)
            return self.json(404,{"error":"Not found"})
        def do_POST(self):
            origin=self.headers.get("Origin","")
            if not self.trusted() or origin not in (f"http://127.0.0.1:{port}",f"http://localhost:{port}") or self.headers.get("Content-Type")!="application/json":
                return self.json(403,{"error":"Local browser only"})
            try:
                size=int(self.headers.get("Content-Length",0))
                if not 0<size<=16384:raise ValueError("Invalid request size")
                d=json.loads(self.rfile.read(size))
                if not isinstance(d,dict):raise ValueError("Invalid request")
                if self.path=="/api/config":return self.json(200,app.update(d))
                if self.path=="/api/replay":app.simulate(d.get("delta",0),d.get("offline"),d.get("conflict"));return self.json(200,app.view()|{"display":{k:app.public_config()[k] for k in SCROLL_DEFAULTS}})
                return self.json(404,{"error":"Not found"})
            except (ValueError,TypeError,OverflowError,UnicodeError):return self.json(400,{"error":"Invalid settings or key file. Check the event, team and key format."})
            except OSError:return self.json(500,{"error":"Unable to save local settings"})
    return Handler

def main():
    p=argparse.ArgumentParser(description="JiggaLive "+VERSION+" local server");p.add_argument("--port",type=int,default=8765);p.add_argument("--data-dir",type=Path,default=STATE)
    args=p.parse_args(); app=Dashboard(args.data_dir)
    httpd=ThreadingHTTPServer(("127.0.0.1",args.port),handler(app,args.port))
    threading.Thread(target=app.run,daemon=True).start()
    print(f"JiggaLive {VERSION}: http://127.0.0.1:{args.port}",flush=True)
    try:httpd.serve_forever()
    except KeyboardInterrupt:pass
    finally:httpd.server_close()

if __name__=="__main__":main()
