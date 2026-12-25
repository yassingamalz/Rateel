"""The real coast for a map of land.py: coast.py <folder with ne_50m_land.json, ne_50m_lakes.json of Natural Earth, public domain> <out.json> lon0 lat0 lon1 lat1   (needs shapely)"""
import json, sys
from shapely.geometry import shape, box; from shapely.ops import unary_union
D, OUT, *B = sys.argv[1:]; B = box(*map(float, B)); f = lambda n: json.load(open(f"{D}/{n}.json"))["features"]; r = lambda c: [[round(a, 2), round(b, 2)] for a, b in c]
land = unary_union([shape(q["geometry"]).buffer(0).intersection(B) for q in f("ne_50m_land")]).simplify(.03); G = [g for g in getattr(land, "geoms", [land]) if g.area > .05]; water = [r(h.coords) for g in G for h in g.interiors]
for q in f("ne_50m_lakes"):
    g = shape(q["geometry"]).buffer(0).intersection(B)
    if g.area > .25: water += [r(p.simplify(.03).exterior.coords) for p in getattr(g, "geoms", [g])]
json.dump(dict(land=[r(g.exterior.coords) for g in G], water=water), open(OUT, "w"), separators=(",", ":")); print(len(G), len(water))
