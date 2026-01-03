from pathlib import Path

# Camera settings
CAMERA_WIDTH = 640
CAMERA_HEIGHT = 480

# Photobooth behavior
PHOTOS_PER_SESSION = 4
COUNTDOWN_SECONDS = 10

# Base paths
BASE_DIR = Path(__file__).resolve().parents[1]

ASSETS_DIR = BASE_DIR / "assets"
FRAMES_DIR = ASSETS_DIR / "frames"
STICKERS_DIR = ASSETS_DIR / "stickers"
FONTS_DIR = ASSETS_DIR / "fonts"

OUTPUT_DIR = BASE_DIR / "output" / "photos"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
