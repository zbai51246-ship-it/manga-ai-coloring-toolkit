import unittest
from PIL import Image

from engine.image_utils import make_lineart_control, prepare_for_sd, restore_original_ink


class ImageUtilsTests(unittest.TestCase):
    def test_prepare_for_sd_keeps_aspect_and_multiple_of_eight(self):
        source = Image.new("RGB", (693, 1012), "white")
        prepared = prepare_for_sd(source, max_edge=768)
        w, h = prepared.working_size
        self.assertLessEqual(max(w, h), 768)
        self.assertEqual(w % 8, 0)
        self.assertEqual(h % 8, 0)
        self.assertEqual(prepared.original_size, (693, 1012))

    def test_make_lineart_control_returns_rgb(self):
        source = Image.new("L", (100, 140), 255)
        control = make_lineart_control(source)
        self.assertEqual(control.mode, "RGB")
        self.assertEqual(control.size, (100, 140))

    def test_original_dark_ink_darken_generated_color(self):
        generated = Image.new("RGB", (3, 1), (200, 100, 50))
        original = Image.new("L", (3, 1), 255)
        original.putpixel((1, 0), 0)
        result = restore_original_ink(generated, original, strength=0.7)
        self.assertEqual(result.getpixel((0, 0)), (200, 100, 50))
        self.assertLess(result.getpixel((1, 0))[0], 200)

    def test_zero_ink_strength_is_noop(self):
        generated = Image.new("RGB", (4, 4), (25, 100, 180))
        original = Image.new("L", (4, 4), 0)
        result = restore_original_ink(generated, original, strength=0)
        self.assertEqual(result.tobytes(), generated.tobytes())


if __name__ == "__main__":
    unittest.main()
