"""preview.py --grid: rulers land on frame coordinates, also after --crop and --scale."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from PIL import Image
import preview


def test_grid_full_frame():
    im = preview.rulers(Image.new("RGB", (100, 60)), 10, 1, None)
    assert im.getpixel((50, 30)) == (255, 0, 255)        # major line at x=50, solid
    assert im.getpixel((10, 4)) == (0, 255, 255)         # minor line at x=10, dotted
    assert im.getpixel((15, 30)) == (0, 0, 0)


def test_grid_crop_and_scale():
    # crop starts at x=45: frame x=50 is tile x=(50-45)*2=10
    im = preview.rulers(Image.new("RGB", (60, 40)), 10, 2, (45, 0, 75, 20))
    assert im.getpixel((10, 30)) == (255, 0, 255)
    assert im.getpixel((11, 30)) == (0, 0, 0)
