import unittest,tempfile,sys,json,threading,urllib.request,urllib.error
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from model import replay,snapshot,ranking_rows,sorted_matches,webcast_view,reconcile_queue
from server import Dashboard,key_text,handler,VERSION,STATE
from http.server import ThreadingHTTPServer

def match(n,red,blue,score=(-1,-1),level="qm",setnum=1):
    return {"key":f"2026mibel_{level}{n}","comp_level":level,"set_number":setnum,"match_number":n,"time":1800000000+n*600,
            "alliances":{"red":{"team_keys":[f"frc{i}" for i in red],"score":score[0]},"blue":{"team_keys":[f"frc{i}" for i in blue],"score":score[1]}}}
event={"key":"2026mibel","name":"Belleville","webcasts":[{"type":"youtube","channel":"abcdefghijk"},{"type":"twitch","channel":"firstinspires"}]}
matches=[match(3,[6344,1,4],[3,5,7]),match(1,[6344,8,9],[1,2,3],(50,40)),match(2,[1,3,5],[7,9,11]),match(1,[2,3,4],[6344,11,12],level="f")]
ranks={"sort_order_info":[{"name":"Other"},{"name":"Ranking Score"}],"rankings":[{"team_key":"frc6344","rank":2,"record":{"wins":1,"losses":0,"ties":0},"sort_orders":[50,3.0]},{"team_key":"frc1","rank":1,"record":{"wins":2,"losses":0,"ties":0},"sort_orders":[50,3.5]}]}

class TestModel(unittest.TestCase):
    def test_replay_result(self):
        s=replay(6); self.assertEqual(s["next"]["name"],"QUAL 8");self.assertEqual(s["next"]["red"],[6344,4391,6120]);self.assertEqual(s["ahead"],1);self.assertEqual(s["last"]["score"],[56,142]);self.assertEqual(s["completed"],6)
    def test_replay_record(self):
        self.assertEqual(next(r for r in replay(8)["rankings"] if r["team"]==6344)["record"],[2,0,0])
        self.assertEqual(replay(20)["next"],None);self.assertEqual(replay(-1)["cursor"],0);self.assertEqual(replay(100)["cursor"],20)
    def test_snapshot(self):
        s=snapshot(event,matches,ranks,6344,100);self.assertEqual(s["next"]["name"],"QUAL 3");self.assertEqual(s["next"]["station"],"RED 1");self.assertEqual(s["ahead"],1);self.assertEqual(s["last"]["score"],[50,40]);self.assertEqual(s["rankings"][1]["rp"],3.0)
    def test_missing_rp(self):
        self.assertIsNone(ranking_rows({"rankings":ranks["rankings"]})[0]["rp"])
    def test_order(self):
        self.assertEqual([m["comp_level"] for m in sorted_matches(matches)],["qm","qm","qm","f"])
    def test_video(self):
        self.assertEqual(len(webcast_view(event)),2);self.assertEqual(webcast_view({"webcasts":[{"type":"youtube","channel":"evil.invalid/"}]}),[])
    def test_key_file(self):
        self.assertEqual(key_text("\ufeff  valid-key-123 \n"),"valid-key-123")
        for key in ("bad","a b c d e f","https://example.com","invalid\nnewline"):
            with self.assertRaises(ValueError):key_text(key)
    def test_cache(self):
        with tempfile.TemporaryDirectory() as td:
            calls=[]
            def f(e,k):
                calls.append((e,k))
                if len(calls)>1:raise ValueError("Network unavailable")
                return event,matches,ranks
            app=Dashboard(Path(td),fetch=f,queue=lambda *a:{"text":"Queue unavailable"},clock=lambda:100)
            app.update({"mode":"live","event":"2026mibel","team":6344,"tbaKey":"test-key-123"})
            self.assertNotIn("tbaKey",app.public_config());self.assertEqual(app.view()["status"],"loading")
            app.refreshed();self.assertEqual(app.view()["status"],"connected");app.refreshed();self.assertEqual(app.view()["status"],"offline");self.assertEqual(app.view()["next"]["name"],"QUAL 3");self.assertEqual(app.view()["queue"]["text"],"Queue not live")
            self.assertEqual((Path(td)/"config.json").stat().st_mode&0o777,0o600)
            app2=Dashboard(Path(td));self.assertEqual(app2.public_config()["hasTba"],True);self.assertEqual(app2.view()["status"],"offline")
            app.update({"mode":"live","event":"2026miot","team":6344});self.assertIsNone(app.view()["next"])
            app.update({"mode":"live","event":"2026mibel","team":123});self.assertIsNone(app.view()["next"])
            app.update({"mode":"replay","event":"2026mibel","team":6344,"clearTbaKey":True});self.assertFalse(app.public_config()["hasTba"])
            app.simulate(2,True);self.assertEqual(app.view()["status"],"offline");self.assertEqual(app.view()["cursor"],8)
    def test_queue_reconciliation(self):
        def nexus(m,label,status="Now queuing"):
            return {"label":label,"status":status,"redTeams":[k[3:] for k in m["alliances"]["red"]["team_keys"]],"blueTeams":[k[3:] for k in m["alliances"]["blue"]["team_keys"]]}
        q1,q2,q3=[nexus(next(m for m in matches if m["comp_level"]=="qm" and m["match_number"]==n),f"Qualification {n}") for n in (1,2,3)]
        def payload(label,rows,stamp=100000):
            return {"eventKey":"2026mibel","dataAsOfTime":stamp,"nowQueuing":label,"matches":rows}
        def rec(label,rows,stamp=100000):
            return reconcile_queue(payload(label,rows,stamp),matches,6344,100,"2026mibel")
        self.assertEqual(rec("Qualification 2",[q2,q3])["state"],"normal")
        self.assertEqual(rec("Qualification 3",[q2,q3])["state"],"ours")
        self.assertEqual(rec("Qualification 1",[q1,q3])["state"],"conflict") # completed in TBA
        bad=dict(q3,redTeams=["1","6344","4"])
        self.assertEqual(rec("Qualification 2",[q2,bad])["state"],"conflict")
        self.assertEqual(rec("Qualification 3",[bad])["state"],"conflict")
        self.assertEqual(rec("Qualification 5",[dict(q3,label="Qualification 5")])["state"],"conflict")
        self.assertEqual(rec("Qualification 3",[q3],-100000)["state"],"unavailable")
        self.assertEqual(rec(None,[q3])["state"],"normal")
        self.assertEqual(rec("Qualification 3 Replay",[dict(q3,label="Qualification 3 Replay",replayOf="Qualification 3")])["state"],"conflict")
        self.assertEqual(rec("Practice 1",[dict(q1,label="Practice 1")])["state"],"normal")
        self.assertEqual(rec("Qualification 3",[q3,q3])["state"],"unavailable")
        self.assertEqual(rec("Qualification 3",[dict(q3,blueTeams=[])])["state"],"conflict")
    def test_timing_persists(self):
        with tempfile.TemporaryDirectory() as td:
            d=Dashboard(Path(td));self.assertEqual(d.public_config()["teamPauseSeconds"],45)
            d.update({"mode":"replay","event":"2026mibel","team":6344,"scrollEnabled":False,"scrollSeconds":12,"endPauseSeconds":3,"teamPauseSeconds":35})
            n=Dashboard(Path(td));self.assertEqual(n.public_config()["scrollSeconds"],12);self.assertFalse(n.public_config()["scrollEnabled"])
            self.assertEqual(n.public_config()["endPauseSeconds"],3)
            with self.assertRaises(ValueError):n.update({"mode":"replay","event":"2026mibel","team":6344,"scrollSeconds":0})
            self.assertEqual(n.public_config()["scrollSeconds"],12)
            nxt=n.view()["next"];n.simulate(conflict=True); self.assertEqual(n.view()["queue"]["state"],"conflict");self.assertEqual(n.view()["next"],nxt);n.simulate(conflict=False);self.assertNotEqual(n.view()["queue"].get("state"),"conflict")

    def test_release_identity(self):
        self.assertEqual(VERSION,"2027.1.0")
        self.assertEqual(STATE.name,"jiggalive")
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual(Dashboard(Path(td)).public_config()["version"],VERSION)

    def test_http(self):
        with tempfile.TemporaryDirectory() as td:
            app=Dashboard(Path(td));server=ThreadingHTTPServer(("127.0.0.1",0),handler(app,0));port=server.server_address[1];server.RequestHandlerClass=handler(app,port)
            thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
            root=f"http://127.0.0.1:{port}"
            try:
                with urllib.request.urlopen(root+"/api/state") as r:self.assertEqual(json.load(r)["mode"],"replay")
                with urllib.request.urlopen(root+"/") as r:self.assertIn(b"JiggaLive",r.read())
                with self.assertRaises(urllib.error.HTTPError) as e:urllib.request.urlopen(urllib.request.Request(root+"/api/replay",data=b'{"delta":1}',headers={"Content-Type":"application/json","Origin":"https://example.com"}))
                self.assertEqual(e.exception.code,403)
                with urllib.request.urlopen(urllib.request.Request(root+"/api/replay",data=b'{"delta":1}',headers={"Content-Type":"application/json","Origin":root})) as r:self.assertEqual(json.load(r)["cursor"],7)
                with self.assertRaises(urllib.error.HTTPError) as e:urllib.request.urlopen(root+"/config.json")
                self.assertEqual(e.exception.code,404)
            finally:server.shutdown();server.server_close();thread.join()

if __name__=="__main__":unittest.main()
