import os

def renombrar_archivos(ruta_carpeta, prefijo="photo"):

    if not os.path.exists(ruta_carpeta):
        print(f"Error: La ruta '{ruta_carpeta}' no existe.")
        return
    archivos = [f for f in os.listdir(ruta_carpeta) if os.path.isfile(os.path.join(ruta_carpeta, f))]
    archivos.sort()

    total_archivos = len(archivos)
    if total_archivos == 0:
        print("No se encontraron archivos en la carpeta.")
        return
    digitos = max(2, len(str(total_archivos)))

    print(f"Se encontraron {total_archivos} archivos. Procesando...\n")
    for i, nombre_original in enumerate(archivos, start=1):
        _, extension = os.path.splitext(nombre_original)
        nuevo_nombre = f"{prefijo}_{i:0{digitos}d}{extension.lower()}"
        ruta_antigua = os.path.join(ruta_carpeta, nombre_original)
        ruta_nueva = os.path.join(ruta_carpeta, nuevo_nombre)
        if ruta_antigua != ruta_nueva:
            os.rename(ruta_antigua, ruta_nueva)
            print(f"✅ {nombre_original}  --->  {nuevo_nombre}")

    print("\n¡Proceso completado con éxito!")

script_dir = os.path.dirname(os.path.abspath(__file__))
print(script_dir)
ruta_de_tu_carpeta = os.path.abspath(os.path.join(script_dir, "..", "input_yape"))

renombrar_archivos(ruta_de_tu_carpeta, prefijo="photo")