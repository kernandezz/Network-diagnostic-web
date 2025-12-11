import matplotlib.pyplot as plt

def mostrar_resultados(latencia, jitter, perdida, descarga, subida):
    etiquetas = ['Latencia (ms)', 'Jitter (ms)', 'Pérdida (%)', 'Descarga (Mbps)', 'Subida (Mbps)']
    valores = [latencia, jitter, perdida, descarga, subida]

    colores = ['skyblue', 'orange', 'red', 'green', 'purple']

    plt.figure(figsize=(10, 6))
    plt.bar(etiquetas, valores, color=colores)
    plt.title('Resultados de Calidad de Servicio (QoS)')
    plt.xlabel('Parámetros')
    plt.ylabel('Valor')
    plt.grid(axis='y')
    plt.tight_layout()
    
    # Al cerrar esta ventana, el programa continuará con las recomendaciones
    plt.show()
