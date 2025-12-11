import requests # type: ignore
import time
import os

def medir_velocidad_subida():
    print("\n📤 Iniciando prueba de velocidad de subida...\n")

    # Crear archivo temporal de 1 MB (8 megabits)
    archivo_nombre = "archivo_subida.txt"
    with open(archivo_nombre, "wb") as f:
        f.write(os.urandom(1024 * 1024))  # 1 MB de datos aleatorios

    tamaño_en_megabits = 8  # 1 MB = 8 megabits

    try:
        with open(archivo_nombre, "rb") as archivo:
            inicio = time.time()
            response = requests.post("https://httpbin.org/post", files={"file": archivo})
            fin = time.time()

        tiempo_total = fin - inicio
        if tiempo_total == 0:
            tiempo_total = 0.01

        velocidad_mbps = tamaño_en_megabits / tiempo_total
        velocidad_mbps = round(velocidad_mbps, 2)

        print(f"✅ Velocidad de subida: {velocidad_mbps} Mbps")

    except Exception as e:
        print("Error al subir:", e)
        velocidad_mbps = 0

    # Limpiar archivo temporal
    if os.path.exists(archivo_nombre):
        os.remove(archivo_nombre)

    return velocidad_mbps

# Solo para probar
if __name__ == "__main__":
    medir_velocidad_subida()
