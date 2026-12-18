
"""Ambient computing planner core: invisible interfaces, sensors and consent.

Risk model (transparent, deterministic): each sensor starts from a base
sensitivity by kind, is scaled by consent state, grows with retention and
with cloud processing. Scores are 0..100 (higher = more privacy risk).
"""
SENSITIVITY={"camera":90,"microphone":85,"presence":55,"noise":45,"air":20,
 "temperature":15,"light":10,"humidity":12,"door":40,"wearable":70}
CONSENT_FACTOR={"granted":0.55,"pending":1.0,"refused":1.6}
def sensor_risk(s):
    kind=str(s.get("kind","presence")).lower()
    base=SENSITIVITY.get(kind,50)
    consent=str(s.get("consent","pending")).lower()
    factor=CONSENT_FACTOR.get(consent,1.0)
    days=max(0,int(s.get("retention_days",0)))
    retention=min(25.0,days/365.0*25.0)
    cloud=0.0 if s.get("local_only",True) else 15.0
    return round(min(100.0,base*factor*0.7+retention+cloud),1)
def band(score):
    return "low" if score<30 else "medium" if score<55 else "high" if score<75 else "critical"
def plan(data):
    sensors=list(data.get("sensors",[]))
    if not sensors: raise ValueError("sensors must be a non-empty list")
    rows=[]
    for s in sensors:
        if not s.get("name") or not s.get("room"): raise ValueError("each sensor needs name and room")
        r=sensor_risk(s)
        rows.append({"name":s["name"],"room":s["room"],"kind":str(s.get("kind","presence")).lower(),
          "consent":str(s.get("consent","pending")).lower(),"retention_days":int(s.get("retention_days",0)),
          "local_only":bool(s.get("local_only",True)),"purpose":s.get("purpose",""),
          "risk":r,"band":band(r)})
    rooms={}
    for r in rows: rooms.setdefault(r["room"],[]).append(r)
    room_rows=[{"room":k,"sensors":len(v),"risk":round(sum(x["risk"] for x in v)/len(v),1),
      "max_risk":max(x["risk"] for x in v)} for k,v in sorted(rooms.items())]
    overall=round(sum(r["risk"] for r in rows)/len(rows),1)
    granted=sum(1 for r in rows if r["consent"]=="granted")
    recs=[]
    for r in rows:
        if r["consent"]=="refused": recs.append({"code":"remove_refused","sensor":r["name"]})
        elif r["consent"]=="pending": recs.append({"code":"ask_consent","sensor":r["name"]})
        if not r["local_only"] and r["kind"] in ("camera","microphone"):
            recs.append({"code":"keep_local","sensor":r["name"]})
        if r["retention_days"]>90: recs.append({"code":"shorten_retention","sensor":r["name"]})
    if not recs: recs.append({"code":"all_clear","sensor":""})
    return {"reference_date":data.get("reference_date","2026-12-18"),"sensors":rows,
      "rooms":room_rows,"overall_risk":overall,"band":band(overall),
      "consent_coverage":round(granted/len(rows)*100,1),
      "local_share":round(sum(1 for r in rows if r["local_only"])/len(rows)*100,1),
      "recommendations":recs}
def demo_data():
    return {"reference_date":"2026-12-18","sensors":[
      {"name":"Presence radar","room":"Living","kind":"presence","consent":"granted","retention_days":7,"local_only":True,"purpose":"lights"},
      {"name":"Air quality","room":"Living","kind":"air","consent":"granted","retention_days":30,"local_only":True,"purpose":"ventilation"},
      {"name":"Kitchen camera","room":"Kitchen","kind":"camera","consent":"pending","retention_days":90,"local_only":False,"purpose":"cooking help"},
      {"name":"Mic array","room":"Bedroom","kind":"microphone","consent":"refused","retention_days":365,"local_only":False,"purpose":"voice"},
      {"name":"Temp + humidity","room":"Bedroom","kind":"temperature","consent":"granted","retention_days":14,"local_only":True,"purpose":"climate"},
      {"name":"Light sensor","room":"Hall","kind":"light","consent":"granted","retention_days":3,"local_only":True,"purpose":"night path"},
      {"name":"Noise meter","room":"Hall","kind":"noise","consent":"pending","retention_days":60,"local_only":True,"purpose":"quiet hours"}]}
def demo(): return plan(demo_data())
def grafico_svg(result=None):
    r=result or demo(); rooms=r["rooms"]; W,H=760,80+len(rooms)*46
    bars=""
    for i,rm in enumerate(rooms):
        y=56+i*46; w=rm["risk"]/100*430
        bars+=(f'<text x="24" y="{y+17}" fill="#e8eef7" font-family="monospace" font-size="14">{rm["room"]}</text>'
          f'<rect x="190" y="{y}" width="430" height="22" rx="11" fill="#ffffff" opacity=".08"/>'
          f'<rect x="190" y="{y}" width="{w:.1f}" height="22" rx="11" fill="#f59e0b"/>'
          f'<text x="634" y="{y+17}" fill="#f59e0b" font-family="monospace" font-size="14">{rm["risk"]:.1f}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">'
      f'<rect width="{W}" height="{H}" rx="18" fill="#0b0f17"/>'
      f'<text x="24" y="34" fill="#f5f7fb" font-family="monospace" font-size="17">ARA 2074 · room privacy risk (0-100)</text>{bars}</svg>\n')
