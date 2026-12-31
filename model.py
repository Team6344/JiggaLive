"""JiggaLive dashboard state. GPL-3.0-only."""
from datetime import datetime, timezone
from pathlib import Path
import json, re

REPLAY = json.loads(Path(__file__).with_name("replay.json").read_text())
ORDER = {"qm":0,"ef":1,"qf":2,"sf":3,"f":4}

def number(key):
    m = re.fullmatch(r"frc(\d+)", str(key))
    return int(m[1]) if m else None

def format_match(m):
    level = m.get("comp_level")
    n, s = m.get("match_number",0), m.get("set_number",1)
    return f"QUAL {n}" if level=="qm" else f"FINAL {n}" if level=="f" else f"PLAYOFF {s}" + (f" · {n}" if n!=1 else "")

def is_complete(m):
    return bool(all(isinstance(m.get("alliances",{}).get(c,{}).get("score"),int) and m["alliances"][c]["score"] >= 0 for c in ("red","blue")))

def match_view(m, team):
    if m is None: return None
    a = m.get("alliances",{})
    red, blue = ([n for k in a.get(c,{}).get("team_keys",[]) if (n:=number(k)) is not None] for c in ("red","blue"))
    color = "red" if team in red else "blue" if team in blue else None
    pos = (red if color=="red" else blue).index(team)+1 if color else None
    return {"key":m.get("key"),"name":format_match(m),"red":red,"blue":blue,"station":f"{color.upper()} {pos}" if color else "",
            "time":m.get("predicted_time") or m.get("time"),"timeKind":"Estimated" if m.get("predicted_time") else "Scheduled",
            "score":[a.get(c,{}).get("score") for c in ("red","blue")] if is_complete(m) else None}

def sorted_matches(matches):
    return sorted((m for m in matches if m.get("comp_level") in ORDER),
                  key=lambda m:(ORDER[m["comp_level"]],m.get("set_number",0),m.get("match_number",0)))

def ranking_rows(rankings):
    info=rankings.get("sort_order_info") or []
    idx=next((i for i,r in enumerate(info) if str(r.get("name","")).lower() in ("ranking score","ranking points","ranking point average","ranking points average","rp average","rp","ranking score (rs)")),None)
    rows=[]
    for row in rankings.get("rankings") or []:
        team=number(row.get("team_key"))
        if team is None: continue
        rec=row.get("record") or {}
        scores=row.get("sort_orders") or []
        rp=scores[idx] if idx is not None and idx<len(scores) else None
        rows.append({"team":team,"rank":row.get("rank"),"record":[rec.get(k) for k in ("wins","losses","ties")],"rp":rp})
    return sorted(rows,key=lambda r:r["rank"] if isinstance(r["rank"],int) else 9999)

def webcast_view(event):
    out=[]
    for w in event.get("webcasts") or []:
        channel=str(w.get("channel",""))
        if w.get("type")=="youtube" and re.fullmatch(r"[A-Za-z0-9_-]{11}",channel):
            out.append({"label":"YouTube official event webcast","embed":"https://www.youtube-nocookie.com/embed/"+channel+"?autoplay=1&mute=1","url":"https://www.youtube.com/watch?v="+channel})
        elif w.get("type")=="twitch" and re.fullmatch(r"[A-Za-z0-9_]{1,50}",channel):
            out.append({"label":"Twitch event webcast","url":"https://www.twitch.tv/"+channel})
    return out


def nexus_label(m):
    """Map only unambiguous match types; older playoff formats can differ."""
    level=m.get("comp_level"); n=m.get("match_number"); st=m.get("set_number")
    if level=="qm":return f"Qualification {n}"
    if level=="f":return f"Final {n}"
    if level=="sf" and n==1:return f"Playoff {st}"
    return None

def reconcile_queue(payload,matches,team,now,event_key):
    """Read-only reconciliation. TBA stays authoritative for schedule/results."""
    unknown=lambda text:{"text":text,"source":"Check official queuer","state":"unavailable"}
    conflict=lambda text:{"text":text,"source":"TBA / Nexus · confirm with queuer","state":"conflict"}
    if not isinstance(payload,dict) or str(payload.get("eventKey","")).lower()!=event_key.lower():
        return unknown("Queue event not verified")
    stamp=payload.get("dataAsOfTime")
    if not isinstance(stamp,(int,float)) or not -15<=now-stamp/1000<180:
        return unknown("Queue not current")
    rows=payload.get("matches")
    if not isinstance(rows,list):return unknown("Queue schedule unavailable")
    rows=[m for m in rows if isinstance(m,dict)]
    tba=sorted_matches(matches)
    by_label={}
    for m in tba:
        label=nexus_label(m)
        if label:by_label.setdefault(label,[]).append(m)
    def compare(n):
        label=n.get("label",""); possibilities=by_label.get(label,[])
        if n.get("replayOf") or "Replay" in label:
            return "replay"
        if label.startswith("Practice "):return "practice"
        if len(possibilities)!=1:return "unverified"
        m=possibilities[0]
        try:
            for color in ("red","blue"):
                nts=n.get(color+"Teams")
                a=m.get("alliances",{}).get(color,{}).get("team_keys",[])
                if not isinstance(nts,list) or len(nts)!=3 or len(a)!=3 or not all(str(x).isdigit() for x in nts):return "unverified"
                # Compare station order too; incoming order is red/blue 1, 2, 3.
                if [int(x) for x in nts]!=[number(x) for x in a]:return "lineup"
        except (ValueError,TypeError):return "unverified"
        if is_complete(m) and n.get("status")=="Now queuing":return "completed"
        return "ok"
    target=next((m for m in tba if not is_complete(m) and any(f"frc{team}" in m.get("alliances",{}).get(c,{}).get("team_keys",[]) for c in ("red","blue"))),None)
    label=payload.get("nowQueuing")
    if label is not None and not isinstance(label,str):return unknown("Queue label unavailable")
    # Check the team's own next match independently; another team's queue call is normal.
    target_label=nexus_label(target) if target else None
    if target_label:
        target_rows=[n for n in rows if n.get("label")==target_label and not n.get("replayOf")]
        if len(target_rows)==1:
            check=compare(target_rows[0])
            if check=="lineup":return conflict(f"{target_label}: lineup differs")
        elif len(target_rows)>1:return unknown(f"{target_label}: queue ambiguous")
    if not label:return {"text":"No current Nexus queue call","source":"Nexus · check with queuer","state":"normal"}
    found=[n for n in rows if n.get("label")==label]
    if len(found)!=1:return unknown("Nexus call not verified")
    n=found[0]; check=compare(n)
    if check=="replay":return conflict(f"{label}: replay · confirm")
    if check=="lineup":return conflict(f"{label}: lineup differs")
    if check=="completed":return conflict(f"{label}: TBA shows result")
    if check=="unverified":return conflict(f"{label}: schedule not verified")
    if check=="practice":return {"text":f"Event queuing: {label}","source":"Nexus · practice not checked by TBA","state":"normal"}
    ours=any(str(team) in [str(x) for x in (n.get(c+"Teams") or [])] for c in ("red","blue"))
    if ours and target_label and label!=target_label:
        return conflict(f"{label}: differs from our next match")
    return {"text":f"{'Our team queuing' if ours else 'Event queuing'}: {label}","source":"Nexus · verified TBA lineup","state":"ours" if ours else "normal"}

def snapshot(event,matches,rankings,team,now,queue=None):
    matches=sorted_matches(matches)
    remaining=[m for m in matches if not is_complete(m)]
    target=next((m for m in remaining if any(f"frc{team}" in m.get("alliances",{}).get(c,{}).get("team_keys",[]) for c in ("red","blue"))),None)
    done=[m for m in matches if is_complete(m)]
    rows=ranking_rows(rankings)
    return {"mode":"live","event":event.get("name") or event.get("key"),"eventKey":event.get("key"),"team":team,"updated":now,
            "rankings":rows,"next":match_view(target,team),"last":match_view(done[-1],team) if done else None,
            "ahead":remaining.index(target) if target else None,"total":len(matches),"completed":len(done),"webcasts":webcast_view(event),
            "queue":queue or {"text":"Queue unavailable","source":"Check official queuer"},"rpLabel":"RP avg","rankLabel":"Event rank",
            "source":"The Blue Alliance","status":"connected"}

def replay(cursor=6,team=6344):
    cursor=max(0,min(len(REPLAY),int(cursor)))
    records={n:[0,0,0] for row in REPLAY for n in row[2:8]}
    matches=[]
    for i,row in enumerate(REPLAY):
        n,t,*vals=row; red,blue,rs,bs=vals[:3],vals[3:6],vals[6],vals[7]
        if i<cursor:
            for color,score,other in ((red,rs,bs),(blue,bs,rs)):
                for num in color: records[num][0 if score>other else 1 if score<other else 2]+=1
        stamp=int(datetime.fromisoformat("2026-03-20T"+t+":00-04:00").timestamp())
        matches.append({"key":f"2026mibel_qm{n}","comp_level":"qm","set_number":1,"match_number":n,"time":stamp,"actual_time":stamp if i<cursor else None,
                       "alliances":{c:{"team_keys":[f"frc{x}" for x in ids],"score":score if i<cursor else -1} for c,ids,score in (("red",red,rs),("blue",blue,bs))}})
    snap=snapshot({"name":"FIM District Belleville","key":"2026mibel"},matches,{},team,0)
    # Not official FIRST standings: W-L-T only for the replayed subset.
    rank=lambda it: (-(it[1][0]+.5*it[1][2])/max(1,sum(it[1])), -sum(it[1]),it[0])
    snap["rankings"]=[{"rank":i,"team":n,"record":r,"rp":None} for i,(n,r) in enumerate(sorted(records.items(),key=rank),1)]
    if snap["next"]:snap["next"]["timeKind"]="Recorded start"
    # Public match recording linked on the TBA Q8 result page, not live.
    snap["webcasts"]=[{"label":"Belleville Q8 archived match video","embed":"https://www.youtube-nocookie.com/embed/4s9vZBlxC_o?autoplay=1&mute=1","url":"https://www.youtube.com/watch?v=4s9vZBlxC_o"}]
    snap.update(mode="replay",source="FIRST historical results · first 20 qualifications",rankLabel="Replay rank",status="replay",
                queue={"text":"Replay · no live queue","source":"Historical data"},cursor=cursor)
    return snap
