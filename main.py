from ping_test import medir_ping
from jitter_perdida import medir_jitter_y_perdida
from download_test import medir_velocidad_descarga
from upload_test import medir_velocidad_subida
from visualizer import mostrar_resultados

def dar_recomendaciones(latencia, jitter, perdida, descarga, subida):
    print("\n📊 Recomendaciones basadas en tus resultados:\n")

    if latencia < 50:
        print("✅ Latencia buena: Ideal para juegos en línea, videollamadas y streaming.")
    elif latencia < 100:
        print("⚠️ Latencia aceptable: Puede haber pequeños retrasos en videollamadas o juegos.")
    else:
        print("❌ Latencia alta: Se recomienda revisar tu conexión, afecta juegos y llamadas.")

    if jitter < 30:
        print("✅ Jitter bajo: Buena estabilidad en videollamadas y transmisiones.")
    else:
        print("❌ Jitter alto: Posibles cortes o distorsión en videollamadas.")

    if perdida == 0:
        print("✅ Sin pérdida de paquetes: Conexión estable.")
    else:
        print("❌ Pérdida de paquetes detectada: Posibles interrupciones en servicios en tiempo real.")

    if descarga >= 30:
        print("✅ Buena velocidad de descarga: Ideal para streaming y descargas rápidas.")
    elif descarga >= 10:
        print("⚠️ Velocidad regular: Aceptable para navegación y video en baja resolución.")
    else:
        print("❌ Velocidad baja: Difícil ver videos o descargar archivos grandes.")

    if subida >= 10:
        print("✅ Buena velocidad de subida: Excelente para subir archivos y hacer lives.")
    elif subida >= 3:
        print("⚠️ Velocidad de subida regular: Aceptable para enviar documentos y videollamadas.")
    else:
        print("❌ Velocidad de subida baja: Videollamadas con posibles cortes.")

def menu():
    print("Medidor de Calidad de Red (QoS)")
    print("----------------------------------")
    print("1. Ejecutar todas las pruebas")
    print("2. Latencia (ping)")
    print("3. Jitter y pérdida")
    print("4. Velocidad de descarga")
    print("5. Velocidad de subida")
    print("6. Salir")

    opcion = input("Seleccione una opción (1-6): ")

    if opcion == "1":
        latencia, perdida, _ = medir_ping()
        print(f"✅ Latencia promedio: {latencia} ms")
        jitter, _ = medir_jitter_y_perdida()
        descarga = medir_velocidad_descarga()
        subida = medir_velocidad_subida()

        # Pregunta si quiere ver el gráfico
        ver_grafico = input("¿Deseas ver el gráfico de resultados? (s/n): ").lower()
        if ver_grafico == "s":
            mostrar_resultados(latencia, jitter, perdida, descarga, subida)

        # Recomendaciones siempre se muestran al final
        dar_recomendaciones(latencia, jitter, perdida, descarga, subida)

    elif opcion == "2":
        latencia, _, _ = medir_ping()
        print(f"✅ Latencia promedio: {latencia} ms")
    elif opcion == "3":
        jitter, perdida = medir_jitter_y_perdida()
        print(f"✅ Jitter estimado: {jitter} ms")
        print(f"✅ Pérdida de paquetes: {perdida} %")
    elif opcion == "4":
        velocidad = medir_velocidad_descarga()
        print(f"✅ Velocidad de descarga: {velocidad} Mbps")
    elif opcion == "5":
        velocidad = medir_velocidad_subida()
        print(f"✅ Velocidad de subida: {velocidad} Mbps")
    elif opcion == "6":
        print("Saliendo del programa.")
    else:
        print("❌ Opción no válida.")

if __name__ == "__main__":
    menu()



