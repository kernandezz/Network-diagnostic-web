import os
import time

def medir_jitter_y_perdida():
    print("\n🔍 Iniciando prueba de jitter y pérdida de paquetes...")

    latencias = []
    paquetes_enviados = 10
    paquetes_recibidos = 0

    for i in range(paquetes_enviados):
        inicio = time.time()
        respuesta = os.system("ping -n 1 8.8.8.8 > nul")
        fin = time.time()

        if respuesta == 0:
            latencias.append((fin - inicio) * 1000)  # Convertimos a milisegundos
            paquetes_recibidos += 1
        time.sleep(0.5)

    # ✅ Cálculo correcto del jitter: promedio de diferencias absolutas entre pings consecutivos
    diferencias = []
    for i in range(1, len(latencias)):
        diferencia = abs(latencias[i] - latencias[i - 1])
        diferencias.append(diferencia)

    if diferencias:
        jitter = sum(diferencias) / len(diferencias)
    else:
        jitter = 0

    # ✅ Cálculo de pérdida de paquetes
    perdida = ((paquetes_enviados - paquetes_recibidos) / paquetes_enviados) * 100

    print(f"✅ Jitter estimado: {jitter:.2f} ms")
    print(f"✅ Pérdida de paquetes: {perdida:.2f} %")

    return jitter, perdida

# Solo se ejecuta si este archivo se corre directamente
if __name__ == "__main__":
    medir_jitter_y_perdida()

