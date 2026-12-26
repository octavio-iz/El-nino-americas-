#!/usr/bin/env python3
"""Refresh the ocean on the map: python3 update_ocean.py [index.html] [saved.csv]
Reads the latest NOAA OISST v2.1 anomaly map and rewrites the OCEAN block in the page.
Needs only Python 3 and an internet connection. Pass a saved CSV to skip the download."""
import base64, csv, io, re, sys, urllib.request
from datetime import datetime
URL = ("https://coastwatch.pfeg.noaa.gov/erddap/griddap/ncdcOisst21NrtAgg.csv"
       "?anom%5B(last)%5D%5B(0.0)%5D%5B(-62.125):3:(65.875)%5D%5B(120.125):3:(350.125)%5D")
W, H, LON0, LONSPAN, LAT0, LATSPAN = 310, 171, 120.0, 230.25, 66.0, 128.25   # same grid as the page
page = sys.argv[1] if len(sys.argv) > 1 else "index.html"
text = open(sys.argv[2]).read() if len(sys.argv) > 2 else urllib.request.urlopen(URL, timeout=180).read().decode()
rows = list(csv.reader(io.StringIO(text)))
col = {n: i for i, n in enumerate(rows[0])}
grid, day = {}, None
for r in rows[2:]:
    v = r[col["anom"]]
    day = r[col["time"]][:10]
    if v not in ("", "NaN"):
        grid[(round((float(r[col["latitude"]]) + 62.125) / .75), round((float(r[col["longitude"]]) - 120.125) / .75))] = float(v)
if len(grid) < 20000: sys.exit("Too little data came back, page not changed.")
out = bytearray()
for j in range(H):
    for i in range(W):
        a = round((LAT0 - (j + .5) * LATSPAN / H + 62.125) / .75)
        b = round((LON0 + (i + .5) * LONSPAN / W - 120.125) / .75)
        near = [grid[(a + y, b + x)] for y in (-1, 0, 1) for x in (-1, 0, 1) if (a + y, b + x) in grid]
        v = grid.get((a, b), sum(near) / len(near) if near else 0.0)     # land takes its neighbours' value
        out.append(max(0, min(255, round((v + 4) / 12 * 255))))
trop = [v for (a, b), v in grid.items() if abs(a * .75 - 62.125) < 10 and 60 < b < 214]   # 165E to 80W
d = datetime.strptime(day, "%Y-%m-%d")
html = open(page, encoding="utf-8").read()
new = re.sub(r"(var OCEAN = \{ date:')[^']*(', dateLong:')[^']*(', peak:)[\d.]+", lambda m: m[1] + d.strftime("%b ") + str(d.day) + m[2] + day + m[3] + str(int(max(trop))), html, count=1)
new = re.sub(r"(h:171, [^\n]*data:')[^']*", lambda m: m[1] + base64.b64encode(bytes(out)).decode(), new, count=1)
if new == html: sys.exit("OCEAN block not found or already up to date.")
open(page, "w", encoding="utf-8").write(new)
print("Ocean updated to", day, "- hottest tropical Pacific point +%.1f C" % max(trop))
