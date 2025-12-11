import subprocess
import platform

def medir_ping(host="8.8.8.8", cantidad=10):
    print(f"\n🔍 Realizando ping a {host} con {cantidad} paquetes...\n")
    
    sistema = platform.system()

    if sistema == "Windows":
        comando = ["ping", host, "-n", str(cantidad)]
    else:
        comando = ["ping", "-c", str(cantidad), host]

    resultado = subprocess.run(comando, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    salida = resultado.stdout.splitlines()

    tiempos = []
    perdidos = 0

    for linea in salida:
        if "TTL=" in linea or "ttl=" in linea:
            if "time=" in linea:
                tiempo_str = linea.split("time=")[-1].split()[0]
            elif "tiempo=" in linea:
                tiempo_str = linea.split("tiempo=")[-1].split()[0]
            else:
                continue

            try:
                tiempo = float(tiempo_str.replace("ms", ""))
                tiempos.append(tiempo)
            except:
                continue
        elif "perdidos" in linea or "lost" in linea:
            try:
                perdidos = int(''.join(filter(str.isdigit, linea.split()[0])))
            except:
                perdidos = 0

    if tiempos:
        latencia_promedio = sum(tiempos) / len(tiempos)
    else:
        latencia_promedio = 0

    perdida_porcentual = (perdidos / cantidad) * 100

    return round(latencia_promedio, 2), round(perdida_porcentual, 2), tiempos

# ✅ Permite ejecutar el script directamente para pruebas
if __name__ == "__main__":
    latencia, perdida, tiempos = medir_ping()
    print(f"\n📊 Resultados:")
    print(f"Latencia promedio: {latencia} ms")
    print(f"Pérdida de paquetes: {perdida}%")
    print(f"Tiempos individuales: {tiempos}")



