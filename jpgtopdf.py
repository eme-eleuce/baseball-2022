from PIL import Image
import os

# Carpeta donde están las imágenes
carpeta_entrada = r"C:\Users\luism\Documents\mangas\Dorohedoro\v23"

# Carpeta donde quieres guardar el PDF
carpeta_salida = r"C:\Users\luism\Documents\mangas\Dorohedoro\pdf"

# Crear la carpeta de salida si no existe
os.makedirs(carpeta_salida, exist_ok=True)

# Obtener todas las imágenes y ordenarlas
archivos = sorted([
    f for f in os.listdir(carpeta_entrada)
    if f.lower().endswith(('.png', '.jpg', '.jpeg'))
])

# Cargar imágenes
imagenes = [
    Image.open(os.path.join(carpeta_entrada, archivo)).convert("RGB")
    for archivo in archivos
]

# Guardar como PDF en la carpeta de salida
# python jpgtopdf.py
if imagenes:
    salida = os.path.join(carpeta_salida, "Dorohedoro - vol 23.pdf")
    imagenes[0].save(salida, save_all=True, append_images=imagenes[1:])
    print("PDF creado en:", salida)
else:
    print("❌ No se encontraron imágenes.")
