import numpy as np
import imageio.v3 as imageio


def _to_rgb(universe):
    # drop alpha if present, convert grayscale to RGB
    # convert it to RGB first by stacking the same array 3 times
    # If it's already RGB, just copy it so you don't modify the original.
    if universe.ndim == 3 and universe.shape[2] == 4:
        universe = universe[..., :3]
    if universe.ndim == 2:
        return np.stack([universe] * 3, axis=-1)
    return universe.copy()


def visualise_path(universe, path, out="result.png", color=(0, 0, 255)):
    img = _to_rgb(universe)
    for x, y in path:
        img[y, x] = color
    imageio.imwrite(out, img.astype(np.uint8))
    print(f"saved {out}")
    return img


def visualise_two_paths(universe, path1, path2, out="two_paths.png"):
    img = _to_rgb(universe)
    for x, y in path1:
        img[y, x] = (0, 0, 255)   # blue
    for x, y in path2:
        img[y, x] = (255, 0, 0)   # red
    imageio.imwrite(out, img.astype(np.uint8))
    print(f"saved {out}")
    return img
