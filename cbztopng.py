import zipfile
import os
import re
from PIL import Image

INPUT_ROOT = r"C:\Users\luism\Documents\mangas_png\Dorohedoro"
OUTPUT_ROOT = r"C:\Users\luism\Documents\mangas\Dorohedoro"

VOLUME_REGEX = re.compile(r'v(\d{1,3})', re.IGNORECASE)
IMAGE_EXTENSIONS = ('.jpg', '.jpeg', '.png', '.webp')

os.makedirs(OUTPUT_ROOT, exist_ok=True)

for cbz_file in sorted(os.listdir(INPUT_ROOT)):
    if not cbz_file.lower().endswith(".cbz"):
        continue

    match = VOLUME_REGEX.search(cbz_file)
    if not match:
        print(f"⚠️ Volumen no identificado: {cbz_file}")
        continue

    vol_number = match.group(1).zfill(2)
    vol_folder = f"v{vol_number}"

    cbz_path = os.path.join(INPUT_ROOT, cbz_file)
    output_vol_path = os.path.join(OUTPUT_ROOT, vol_folder)
    os.makedirs(output_vol_path, exist_ok=True)

    print(f"▶ Procesando {cbz_file}")

    with zipfile.ZipFile(cbz_path, 'r') as cbz:
        images = sorted([
            f for f in cbz.namelist()
            if f.lower().endswith(IMAGE_EXTENSIONS)
        ])

        for i, img_name in enumerate(images, start=1):
            with cbz.open(img_name) as img_file:
                img = Image.open(img_file).convert("RGB")
                img.save(
                    os.path.join(output_vol_path, f"{i:03}.png"),
                    format="PNG",
                    compress_level=0
                )

print("✅ Conversión terminada.")
