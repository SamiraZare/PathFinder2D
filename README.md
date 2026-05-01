# 2D Path Finder

Given a black and white image, finds paths between two points that only cross black pixels.

## Problem

You're given a 2D universe as a black and white image and two points A and B. The goal is to determine whether a path exists between them that only crosses black pixels, where a path is a sequence of pixels such that each pixel is adjacent to the next one.

## Goals

**Goal 1** — determine whether a path exists between two points, and if so visualise it.

**Goal 2** — given two pairs of points, find two paths (one per pair) that are both on black pixels and share no pixel in common.

## Project structure

```
2d-path-finder/
├── path_finder/
│   ├── core.py        # path_exists, find_path, find_two_disjoint_paths
│   └── visualise.py   # drawing paths onto images
├── main.py            # runs both goals
├── images/            # put your universe PNGs here
└── requirements.txt
```

## Setup

```bash
pip install -r requirements.txt
```

## Usage

1. Put your universe image in the `images/` folder
2. Set `IMAGE_PATH` in `main.py` to point to it
3. Run:

```bash
python main.py
```

This will:
- Check if a path exists between two black pixels and print the result
- Save the path visualised in blue to `result.png`
- Find two non-intersecting paths and save them (blue + red) to `two_paths.png`

## How it works

**Goal 1** uses BFS (breadth-first search). Each black pixel is a node, with edges to its 4 neighbours (up, down, left, right). BFS explores outward from the start pixel until it either reaches the end or runs out of reachable black pixels.

To reconstruct the actual path, BFS tracks a `came_from` dictionary — each pixel records which pixel it was reached from. Once the end is found, we walk backwards through `came_from` to build the path.

**Goal 2** uses a greedy approach:
1. Find path 1 with BFS
2. Mark those pixels as impassable
3. Find path 2 on the modified image

If that fails, retry with path 2 having priority. This works in most cases. A guaranteed solution would require max-flow, but this is sufficient for typical inputs.

## Example output

| result.png | two_paths.png |
|---|---|
| single path in blue | path 1 in blue, path 2 in red |

## Image sources

Example universe images can be found at [github.com/mcollinswisc/2D_paths](https://github.com/mcollinswisc/2D_paths).
