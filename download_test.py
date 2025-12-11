import urllib.request
import time
import os

def medir_velocidad_descarga(url="http://ipv4.download.thinkbroadband.com/10MB.zip"):
    print("\n📥 Iniciando descarga de archivo de prueba...\n")
    
    archivo = "archivo_prueba.zip"
    tamaño_en_megabits = 80  # 10 MB = 80 megabits

    try:
        inicio = time.time()

        # Configurar User-Agent como si fuera un navegador
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response, open(archivo, 'wb') as out_file:
            out_file.write(response.read())

        fin = time.time()

        tiempo_total = fin - inicio
        if tiempo_total == 0:
            tiempo_total = 0.01

        velocidad_mbps = tamaño_en_megabits / tiempo_total
        velocidad_mbps = round(velocidad_mbps, 2)

        print(f"✅ Velocidad de descarga: {velocidad_mbps} Mbps")
    except Exception as e:
        print("❌ Error al descargar:", e)
        velocidad_mbps = 0

    # Borrar archivo descargado
    if os.path.exists(archivo):
        os.remove(archivo)

    return velocidad_mbps

# Solo para prueba directa
if __name__ == "__main__":
    medir_velocidad_descarga()



