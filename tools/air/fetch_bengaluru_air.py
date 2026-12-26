"""Hourly data job for Bengaluru Air Watch.

Fetches CPCB's public CAAQMS feed (Bengaluru stations) and the Open-Meteo
CAMS air-quality model on a small grid, and writes data/latest.json in the
format the page reads. Standard library only.
Usage: python tools/air/fetch_bengaluru_air.py data/bengaluru-air/latest.json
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
