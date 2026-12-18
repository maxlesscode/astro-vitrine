"""Generate the lightweight Rennes map from an OSM PBF, without fetching map tiles.

Usage (dependencies: osmium and Pillow):
  python scripts/render-rennes-map.py ille_et_vilaine.osm.pbf public/images/rennes-osm.webp
Input extract: https://download.openstreetmap.fr/extracts/europe/france/bretagne/
Data © OpenStreetMap contributors, ODbL: https://www.openstreetmap.org/copyright
"""
import math
import sys
from collections import defaultdict

import osmium
from PIL import Image, ImageDraw, ImageFont

WEST, SOUTH, EAST, NORTH = -1.737, 48.074, -1.598, 48.136
WIDTH = 800


def merc(lat):
    return math.asinh(math.tan(math.radians(lat)))


HEIGHT = round(WIDTH * (merc(NORTH) - merc(SOUTH)) / math.radians(EAST - WEST))


def project(lon, lat):
    return (
        round(WIDTH * (lon - WEST) / (EAST - WEST)),
        round(HEIGHT * (merc(NORTH) - merc(lat)) / (merc(NORTH) - merc(SOUTH))),
    )


layers = defaultdict(list)
labels = {}
road_types = {
    "motorway": "major",
    "trunk": "major",
    "primary": "arterial",
    "secondary": "arterial",
    "tertiary": "medium",
    "residential": "minor",
    "unclassified": "minor",
    "living_street": "minor",
    "pedestrian": "minor",
}
place_names = {"Rennes", "Chantepie", "Cesson-Sévigné", "Villejean", "Cleunay"}
for obj in osmium.FileProcessor(sys.argv[1]).with_locations():
    if obj.is_node():
        if obj.tags.get("place") and obj.tags.get("name") in place_names:
            if WEST < obj.location.lon < EAST and SOUTH < obj.location.lat < NORTH:
                labels[obj.tags["name"]] = project(obj.location.lon, obj.location.lat)
        continue
    if not obj.is_way():
        continue
    tags = obj.tags
    layer = road_types.get(tags.get("highway"))
    if tags.get("waterway") in {"river", "canal"} and tags.get("tunnel") != "yes":
        layer = "river"
    elif tags.get("natural") == "water" or tags.get("waterway") == "riverbank":
        layer = "water"
    elif tags.get("leisure") in {"park", "garden", "nature_reserve"} or tags.get("landuse") in {
        "forest", "recreation_ground", "allotments", "grass", "meadow"
    } or tags.get("natural") == "wood":
        layer = "green"
    elif tags.get("landuse") in {"residential", "industrial", "retail", "commercial"}:
        layer = "urban"
    elif tags.get("railway") == "rail" and tags.get("tunnel") != "yes":
        layer = "rail"
    if not layer:
        continue
    coords = [(node.lon, node.lat) for node in obj.nodes if node.location.valid()]
    if len(coords) < 2:
        continue
    xs, ys = zip(*coords)
    if max(xs) < WEST or min(xs) > EAST or max(ys) < SOUTH or min(ys) > NORTH:
        continue
    if layer in {"urban", "green", "water"} and coords[0] != coords[-1]:
        continue
    layers[layer].append([project(lon, lat) for lon, lat in coords])

im = Image.new("RGB", (WIDTH, HEIGHT), "#f3f0e5")
d = ImageDraw.Draw(im)
for key, fill in [("urban", "#ebe7dd"), ("green", "#c5dfb8"), ("water", "#99c9e6")]:
    for points in layers[key]:
        d.polygon(points, fill=fill)
for key, fill, width in [
    ("river", "#92c4e3", 5),
    ("minor", "#d9d3c8", 4), ("minor", "#fffefa", 2),
    ("rail", "#9d989e", 2),
    ("medium", "#d3bda0", 5), ("medium", "#fff7e6", 3),
    ("arterial", "#ceab75", 6), ("arterial", "#ffe4a8", 4),
    ("major", "#ce9f64", 8), ("major", "#ffd899", 6),
]:
    for points in layers[key]:
        d.line(points, fill=fill, width=width, joint="curve")

for name, (x, y) in labels.items():
    center = name == "Rennes"
    font = ImageFont.truetype("DejaVuSans-Bold.ttf", 33 if center else 20)
    d.text((x, y - (34 if center else 0)), name, anchor="mm", font=font,
           fill="#343a40", stroke_width=2, stroke_fill="#faf8ef")

im.save(sys.argv[2], "WEBP", quality=86, method=6)
print(f"{WIDTH}x{HEIGHT}, {sum(map(len, layers.values()))} features, labels from OSM: {', '.join(labels)}")
