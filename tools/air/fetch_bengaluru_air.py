"""Hourly data job for Bengaluru Air Watch.

Fetches CPCB's public CAAQMS feed (Bengaluru stations) and the Open-Meteo
CAMS air-quality model on a small grid, and writes data/latest.json in the
format the page reads. Standard library only.
Usage: python tools/air/fetch_bengaluru_air.py data/bengaluru-air/latest.json [data/bengaluru-air/history.json]
The optional second path keeps a rolling 42-day history (the page shows the last 7 days; the before-and-after check needs up to 37): one entry per model hour,
with station readings stored only when they change.
"""
import json, sys, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

IST = timezone(timedelta(hours=5, minutes=30))
CPCB = "https://airquality.cpcb.gov.in/caaqms/rss_feed"
LATS, LONS = [12.9, 13.0, 13.1, 13.2], [77.5, 77.6, 77.7, 77.8]
VARS = ["pm2_5", "pm10", "nitrogen_dioxide", "ozone", "carbon_monoxide", "sulphur_dioxide"]
KEY = {"pm2_5": "pm25", "pm10": "pm10", "nitrogen_dioxide": "no2", "ozone": "o3", "carbon_monoxide": "co_ug", "sulphur_dioxide": "so2"}

def get(url, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": "bengaluru-air-watch/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None

def stations():
    root = ET.fromstring(get(CPCB, timeout=25))
    out, t = [], None
    for st in root.iter("State"):
        if st.get("id") != "Karnataka":
            continue
        for c in st.iter("City"):
            if c.get("id") != "Bengaluru":
                continue
            for s in c.iter("Station"):
                name = s.get("id").replace(", Bengaluru", "")
                by = "CPCB" if name.endswith("- CPCB") else "KSPCB"
                name = name.replace(" - KSPCB", "").replace(" - CPCB", "").replace("_", ", ")
                p = {}
                for x in s.iter("Pollutant_Index"):
                    p[x.get("id")] = [num(x.get("Min")), num(x.get("Avg")), num(x.get("Max")), num(x.get("Hourly_sub_index"))]
                a = s.find("Air_Quality_Index")
                out.append({"n": name, "by": by, "lat": float(s.get("latitude")), "lon": float(s.get("longitude")),
                            "aqi": num(a.get("Value")) if a is not None else None,
                            "dom": (a.get("Predominant_Parameter") or None) if a is not None else None, "p": p})
                t = t or s.get("lastupdate")
    ts = datetime.strptime(t, "%d-%m-%Y %H:%M:%S").replace(tzinfo=IST).isoformat() if t else datetime.now(IST).isoformat()
    return out, ts

def model():
    lat = ",".join(str(a) for a in LATS for _ in LONS)
    lon = ",".join(str(b) for _ in LATS for b in LONS)
    url = ("https://air-quality-api.open-meteo.com/v1/air-quality?latitude=%s&longitude=%s&current=%s&timezone=Asia%%2FKolkata"
           % (lat, lon, ",".join(VARS)))
    res = json.loads(get(url))
    conc = {KEY[v]: [[None] * len(LONS) for _ in LATS] for v in VARS}
    for i, r in enumerate(res):
        a, b = divmod(i, len(LONS))
        for v in VARS:
            conc[KEY[v]][a][b] = r["current"][v]
    t = res[0]["current"]["time"]
    return {"lats": LATS, "lons": LONS, "conc": conc}, datetime.fromisoformat(t).replace(tzinfo=IST).isoformat()

def previous(path):
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}

KEEP = timedelta(days=42)
PK = ["PM2.5", "PM10", "NO2", "OZONE", "CO", "SO2"]

def compact(st, names):
    # One row per station in `names` order: [aqi, [hourly sub-index per pollutant in PK order]], or None if absent.
    by = {s["n"]: s for s in st}
    return [[by[n]["aqi"], [(by[n]["p"].get(k) or [None] * 4)[3] for k in PK]] if n in by else None for n in names]

def rint(a):
    return [[None if x is None else round(x) for x in r] for r in a]

def add_history(path, ts, st, tm, m):
    h = previous(path)
    if h.get("v") != 2:
        h = {}
    names = h.get("names", [])
    coords = h.get("coords", [])
    for s in st:
        if s["n"] not in names:
            names.append(s["n"])
            coords.append([round(s["lat"], 5), round(s["lon"], 5)])
    entries = h.get("entries", [])
    if entries and entries[-1]["tm"] == tm:
        return len(entries)
    last_s = next((e["ts"] for e in reversed(entries) if e.get("s") is not None), None)
    entries.append({"tm": tm, "ts": ts, "s": None if ts == last_s else compact(st, names),
                    "m": {k: rint(v) for k, v in m["conc"].items()}})
    newest = datetime.fromisoformat(tm)
    keep = [e for e in entries if newest - datetime.fromisoformat(e["tm"]) <= KEEP]
    # The oldest kept entry must carry station readings, since later ones may refer back to it.
    if keep and keep[0].get("s") is None:
        dropped = entries[:len(entries) - len(keep)]
        carry = next((e for e in reversed(dropped) if e.get("s") is not None), None)
        if carry:
            keep[0]["s"] = carry["s"]
    json.dump({"v": 2, "pk": PK, "names": names, "coords": coords, "lats": m["lats"], "lons": m["lons"], "entries": keep},
              open(path, "w"), separators=(",", ":"))
    return len(keep)

if __name__ == "__main__":
    out = sys.argv[1]
    prev = previous(out)
    # CPCB's feed often blocks servers outside India. When it does, keep the last
    # station readings (with their own time) and still refresh the model layer.
    try:
        st, ts = stations()
        src = "fresh"
    except Exception as e:  # network error, timeout or bad XML
        if not prev.get("stations"):
            raise
        st, ts = prev["stations"], prev.get("t_station")
        src = "kept from %s (CPCB feed unreachable: %s)" % (ts, type(e).__name__)
    m, tm = model()
    json.dump({"t_station": ts, "t_model": tm, "stations": st, "model": m}, open(out, "w"), separators=(",", ":"))
    print("wrote", out, len(st), "stations,", src, "; model", tm)
    if len(sys.argv) > 2:
        print("history:", add_history(sys.argv[2], ts, st, tm, m), "hours")
