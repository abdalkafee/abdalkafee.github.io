import json, re, urllib.request, datetime, os
UA_BROWSER = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36"
def get(url, ua=UA_BROWSER):
    req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept-Language": "en-US,en"})
    return urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
def num(s):
    s = s.replace(",", "").strip(); m = 1
    if s[-1:] in "KkMm":
        m = 1000 if s[-1] in "Kk" else 1000000; s = s[:-1]
    return int(round(float(s) * m))
def yt(h):
    t = get(f"https://www.youtube.com/@{h}")
    return num(re.search(r'"content":"([0-9.,]+[KM]?) subscribers', t).group(1))
def tg(c):
    t = get(f"https://t.me/{c}")
    return num(re.search(r'tgme_page_extra">([0-9 ,.KM]+) (?:subscribers|members)', t).group(1).replace(" ", ""))
def fb(u):
    t = get(f"https://www.facebook.com/{u}", ua="facebookexternalhit/1.1")
    return num(re.search(r'([0-9.,]+[KM]?) followers', t).group(1))
def ig(u):
    t = get(f"https://www.instagram.com/{u}/embed/", ua="HarkPanels/1.0")
    return int(re.search(r'followers_count\\?":(\d+)', t).group(1))
SOURCES = [
    ("youtube_gamer", "YouTube · Jawhar Gamer", lambda: yt("jawhargamer")),
    ("youtube_solidworks", "YouTube · Jawhar SolidWorks", lambda: yt("jawhar_solidworks")),
    ("telegram_solidworks", "Telegram · SolidWorks 3D", lambda: tg("solidworks3Di")),
    ("telegram_mechanical", "Telegram · Mechanical Power", lambda: tg("mechanical_Power_Aj")),
    ("instagram", "Instagram · abd_alkafi_jawhar", lambda: ig("abd_alkafi_jawhar")),
    ("instagram_solidworks", "Instagram · jawhar_solidworks", lambda: ig("jawhar_solidworks")),
    ("telegram_3d", "Telegram · Jawhar 3D", lambda: tg("Jawhar_3D")),
    ("instagram_3d", "Instagram · jawhar_3d", lambda: ig("jawhar_3d")),
    ("instagram_hidaya", "Instagram · hidaya_hj1", lambda: ig("hidaya_hj1")),
    ("facebook", "Facebook · abd.alkafi.jawhar", lambda: fb("abd.alkafi.jawhar")),
]
path = os.path.join(os.path.dirname(__file__), "..", "stats.json")
try: old = {i["id"]: i for i in json.load(open(path))["items"]}
except Exception: old = {}
items = []
for sid, label, fn in SOURCES:
    try: v = fn()
    except Exception as e:
        print("fail", sid, e); v = old.get(sid, {}).get("count")
    if v is not None: items.append({"id": sid, "label": label, "count": v})
data = {"total": sum(i["count"] for i in items), "items": items,
        "updated": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")}
json.dump(data, open(path, "w"), ensure_ascii=False, indent=1)
print(data)
