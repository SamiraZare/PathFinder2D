import numpy as np
import imageio.v3 as imageio
from path_finder import path_exists, find_path, find_two_disjoint_paths
from path_finder import visualise_path, visualise_two_paths

# ── change this to your image ──────────────────────────────────────────────
IMAGE_PATH = "images/polygons.png"
# ───────────────────────────────────────────────────────────────────────────

# reads the image file from disk and loads it into a numpy array
universe = imageio.imread(IMAGE_PATH)

# find black pixels to use as start/end points
# treat black pixels (< 128) as a threshold that splits "closer to black" from "closer to white."
# If it's 3D, R, G, and B are all the same value. Index 0 is the red channel.
gray = universe if universe.ndim == 2 else universe[..., 0]
black_pixels = np.argwhere(gray < 128)  # each row is [y, x]

if len(black_pixels) < 4:
    print("not enough black pixels in image")
    exit(1)

# pick 4 points spread across the image
n = len(black_pixels)
s1y, s1x = black_pixels[0]
e1y, e1x = black_pixels[n // 3]
s2y, s2x = black_pixels[n // 2]
e2y, e2x = black_pixels[-1]

# ── goal 1: does a path exist? ─────────────────────────────────────────────
print("--- goal 1: path existence ---")
exists = path_exists(universe, s1x, s1y, e1x, e1y)
print(f"path exists between ({s1x},{s1y}) and ({e1x},{e1y}): {exists}")

# ── goal 1b: find and visualise the path ──────────────────────────────────
path = find_path(universe, s1x, s1y, e1x, e1y)
if path:
    print(f"path length: {len(path)} pixels")
    visualise_path(universe, path, out="images/result.png")
else:
    print("no path found")

# ── goal 2: two non-intersecting paths ────────────────────────────────────
print("\n--- goal 2: two disjoint paths ---")
print(f"pair 1: ({s1x},{s1y}) -> ({e1x},{e1y})")
print(f"pair 2: ({s2x},{s2y}) -> ({e2x},{e2y})")

path1, path2 = find_two_disjoint_paths(
    universe,
    s1x, s1y, e1x, e1y,
    s2x, s2y, e2x, e2y
)

if path1 and path2:
    print(f"found two disjoint paths: {len(path1)} and {len(path2)} pixels")
    visualise_two_paths(universe, path1, path2, out="images/two_paths.png")
else:
    print("could not find two disjoint paths")
