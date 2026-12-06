"""Build the Windows ICO from the supplied bank-and-shield icon.png."""
from pathlib import Path
from PIL import Image


def main():
    root = Path(__file__).resolve().parent
    png_path = root / "icon.png"
    ico_path = root / "icon.ico"
    if not png_path.is_file():
        raise FileNotFoundError(f"Required icon asset not found: {png_path}")
    with Image.open(png_path) as image:
        image.convert("RGBA").save(
            ico_path, format="ICO",
            sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)],
        )
    print("Updated icon.ico from the supplied bank-and-shield icon.png.")


if __name__ == "__main__":
    main()
