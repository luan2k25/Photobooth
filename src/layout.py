from PIL import Image
from pathlib import Path


class LayoutManager:
    @staticmethod
    def layout_2x2(images):
        w, h = images[0].size
        canvas = Image.new("RGB", (w * 2, h * 2), "white")

        positions = [(0, 0), (w, 0), (0, h), (w, h)]
        for img, pos in zip(images, positions):
            canvas.paste(img, pos)
        return canvas


    @staticmethod
    def layout_1x4(images):
        w, h = images[0].size
        canvas = Image.new("RGB", (w, h * 4), "white")
        for i, img in enumerate(images):
            canvas.paste(img, (0, i * h))
        return canvas
    @staticmethod
    def layout_1x3(images):
        w, h = images[0].size
        canvas = Image.new("RGB", (w, h * 3), "white")
        for i, img in enumerate(images):
            canvas.paste(img, (0, i * h))
        return canvas

    @staticmethod
    def apply_frame(image, frame_path: Path):
        if not frame_path.exists():
            return image

        frame = Image.open(frame_path).convert("RGBA")
        frame = frame.resize(image.size)
        image = image.convert("RGBA")
        combined = Image.alpha_composite(image, frame)
        return combined.convert("RGB")
