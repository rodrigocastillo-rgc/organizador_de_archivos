import os
from pathlib import Path

# Detectar el escritorio (Desktop o Escritorio)
escritorio = Path.home() / "Desktop"
if not escritorio.exists():
    escritorio = Path.home() / "Escritorio"

# Carpeta objetivo en el escritorio
carpeta_objetivo = escritorio / "Download_prueba"

# Verificar que la carpeta existe
if not carpeta_objetivo.exists():
    print(f"Error: La carpeta {carpeta_objetivo} no existe.")
    print(f"Por favor, crea la carpeta 'Download_prueba' en tu escritorio.")
    exit(1)

# Definir categorias de extensiones
categorias = {
    "Imagenes": [".png", ".jpg", ".gif"],
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".avi", ".mkv"],
    "Musica": [".mp3", ".wav"],
}
categorias_predeterminadas = ["Otros"] # Donde iran las que no encajen con las anteriores

extension_a_categoria = {}
for categoria, exts in categorias.items():
    for ext in exts:
        extension_a_categoria[ext.lower()] = categoria

archivos = [f for f in carpeta_objetivo.iterdir() if f.is_file()]
for archivo in archivos:
    ext = archivo.suffix.lower()
    categoria = extension_a_categoria.get(ext, "Otros")
    destino_dir = carpeta_objetivo / categoria
    destino_dir.mkdir(exist_ok=True)
    archivo.rename(destino_dir / archivo.name)
    print(f"Movido {archivo.name} a {categoria}/")