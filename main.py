import shutil
from pathlib import Path


carpetas = ["documentos", "musique", "videos","miscelaneo","codigo","zips","instaladores", "imagenes", "roms"]

extensiones = {
    ".pdf": "documentos",
    ".docx": "documentos",
    ".txt": "documentos",

    ".mp3": "musique",
    ".wav": "musique",

    ".mp4": "videos",
    ".avi": "videos",
    ".mkv": "videos",
    ".mov": "videos",

    ".zip": "zips",
    ".rar": "zips",

    ".exe": "instaladores",
    ".msi": "instaladores",

    ".py": "codigo",
    ".cpp": "codigo",
    ".c": "codigo",
    ".h": "codigo",
    ".java": "codigo",
    ".js": "codigo",
    ".html": "codigo",
    ".css": "codigo",
    ".ino": "codigo",

    ".jpg": "imagenes",
    ".png": "imagenes",
    ".gif": "imagenes",
    ".jpeg": "imagenes",

    ".nes": "roms",
    ".nds": "roms",

}
p = Path.home()/ "Descargas"

ruta_user = input("Ingrese la ruta de la carpeta a organizar (dejar en blanco para usar la carpeta Descargas): ")

p = Path(ruta_user) if ruta_user else p


if not p.exists():
    print("La carpeta no existe.")
    exit()


for i in carpetas:
    ruta = p/i
    if not ruta.exists():
        ruta.mkdir()   


for archivo in p.iterdir():

    if not archivo.is_file():
        continue

    destino = extensiones.get(archivo.suffix.lower(), "miscelaneo")

    shutil.move(archivo, p / destino)
