"""Ishlatish: python ismlar.py data.txt tozalangan.txt  ->  ismli.txt
Keyin: python konvertor.py ismli.txt  ->  data.jsonl"""
import re, sys, random, collections

QARINDOSH = re.compile(r"\b(opa|aka|uka|singil|singl|ona|onam|oyi|dada|ota(?!bek)|xola|amaki|buvi|bobo|tog'a|jiyan|ustoz)", re.I)

def jonalish(ism):  # Aliga, Otabekka, Ishoqqa
    return "ka" if ism.endswith("k") else "qa" if ism.endswith("q") else "ga"

def naqsh(ism):
    return rf"(?<![\w']){re.escape(ism)}(ga|ka|qa|ning|ni|dan)?(?![\w'])"

def almashtir(matn, eski, yangi):
    def f(m):
        q = m.group(1) or ""
        return yangi + (jonalish(yangi) if q in ("ga", "ka", "qa") else q)
    return re.sub(naqsh(eski), f, matn)

bloklar = []
for yol in sys.argv[1:]:
    matn = open(yol, encoding="utf-8-sig").read()
    bloklar += [b.strip() for b in re.split(r"(?m)^---\s*$", matn) if b.strip()]

hisob = collections.Counter(m.strip() for b in bloklar for m in re.findall(r"to=([^|\n]+)", b))
kerak = list(dict.fromkeys(i for q in open("yangi_ismlar.txt", encoding="utf-8") if not q.startswith("#") for i in q.split()))
yangi = [i for i in kerak if i not in hisob]  # ro'yxatdagi tartib = ustunlik

mos = []  # almashtirsa bo'ladigan bloklar
for n, b in enumerate(bloklar):
    m = re.search(r"to=([^|\n]+)", b)
    s = " ".join(l for l in b.splitlines() if l.startswith("S:"))
    if m and re.search(naqsh(m[1].strip()), s) and not QARINDOSH.search(s):
        mos.append((n, m[1].strip()))

random.seed(7)
random.shuffle(mos)
navbat = list(yangi)
if "Muslihiddin" in navbat:
    navbat += ["Muslihiddin"] * 3
soni = 0
for n, eski in mos:
    if soni == len(navbat):
        break
    nechta = len(re.findall(rf"to=\s*{re.escape(eski)}\s*\|", bloklar[n]))
    if eski in kerak and hisob[eski] <= nechta:  # ro'yxatdagi ism yo'qolib qolmasin
        continue
    bloklar[n] = almashtir(bloklar[n], eski, navbat[soni])
    hisob[eski] -= nechta
    soni += 1

open("ismli.txt", "w", encoding="utf-8").write("".join(b + "\n---\n" for b in bloklar))
print("almashtirish mumkin:", len(mos), "| navbatda:", len(navbat), "| almashtirildi:", soni)
