"""Exercise the installed command with temporary synthetic inputs."""
import os
from pathlib import Path
from random import Random
import subprocess
import sys
import tempfile
import unittest

from PIL import Image


SCRIPT = (Path(__file__).resolve().parents[1] / "skills" / "hnust-wechat-cover"
          / "scripts" / "stitch_compatible_cover.py")


class CoverTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.left = self.root / "left.png"
        self.right = self.root / "right.png"
        Image.new("RGB", (900, 383), "red").save(self.left)
        Image.new("RGB", (383, 383), "blue").save(self.right)

    def stitch(self, path, *args, succeeds=True):
        result = subprocess.run(
            [sys.executable, SCRIPT, self.left, self.right, "--output", path, *args],
            cwd=self.root, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode == 0, succeeds, result.stderr)
        return result.stderr

    def test_boundary_and_size(self):
        path = self.root / "out" / "cover.png"
        self.stitch(path)
        with Image.open(path) as image:
            self.assertEqual(image.size, (1283, 383))
            self.assertEqual(image.getpixel((899, 191)), (255, 0, 0))
            self.assertEqual(image.getpixel((900, 191)), (0, 0, 255))

    def test_preserve_both_inputs(self):
        for path in (self.left, self.right):
            with self.subTest(path=path):
                original = path.read_bytes()
                self.stitch(path, succeeds=False)
                self.assertEqual(path.read_bytes(), original)

    def test_hard_link_to_input(self):
        alias = self.root / "alias.png"
        os.link(self.left, alias)
        original = self.left.read_bytes()
        self.stitch(alias, succeeds=False)
        self.assertEqual(self.left.read_bytes(), original)

    def test_orientation_before_crop(self):
        original = Image.new("RGB", (383, 900), "red")
        original.paste("blue", (0, 450, 383, 900))
        exif = Image.Exif()
        exif[274] = 6  # 90 degrees clockwise
        original.save(self.left, exif=exif)
        path = self.root / "cover.png"
        self.stitch(path)
        with Image.open(path) as image:
            self.assertEqual(image.getpixel((100, 190)), (0, 0, 255))
            self.assertEqual(image.getpixel((800, 190)), (255, 0, 0))

    def test_transparent_pixels_use_white_background(self):
        Image.new("RGBA", (383, 383), (0, 0, 0, 0)).save(self.right)
        path = self.root / "cover.png"
        self.stitch(path)
        with Image.open(path) as image:
            self.assertEqual(image.getpixel((1000, 100)), (255, 255, 255))

    def test_jpeg_budget_preserves_dimensions(self):
        data = Random(42).randbytes(900 * 383 * 3)
        Image.frombytes("RGB", (900, 383), data).save(self.left)
        path = self.root / "cover.jpg"
        self.stitch(path, "--max-kb", "200")
        self.assertLessEqual(path.stat().st_size, 200_000)
        with Image.open(path) as image:
            self.assertEqual(image.format, "JPEG")
            self.assertEqual(image.size, (1283, 383))
            image.load()

    def test_unreachable_budget_keeps_existing_output(self):
        path = self.root / "cover.png"
        path.write_bytes(b"previous output")
        error = self.stitch(path, "--max-kb", "1", succeeds=False)
        self.assertIn("1000 B", error)
        self.assertEqual(path.read_bytes(), b"previous output")
