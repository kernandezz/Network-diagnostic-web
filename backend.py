from flask import Flask, jsonify, render_template
#flask es un framework para que el desarrollo de este aplicativo web sea más "ligero". Lo que se importa son extensiones del mismo.
#Jsonify(Datos PYTHON --> Datos JSON(Java Script Object Notation))
#render_template(La salida del resultado la convierte en html para el frontend que tenemos)
import sys
import os
#Y estos 2 últimos para poder usar códigos que acceden a configuraciones del sio, las rutas y manipular los archivos que querramos

sys.path.append(os.path.dirname(os.path.abspath(__file__))) 
#__file__: Va a contener la ruta del archivo de este script (backen.py).
#os.path.abspath: Va a tomar la ruta que contiene __file__ y la convierte en absoluta para que sea más "exacta" y no relativa.
#os.path.dirname: Toma la ruta de archivo de abspath y solo devuelve la parte del directorio.
#sys.path.append: Añade el directorio de backend.py a la lista de rutas de búsqueda de python (PATH)

# --- LÍNEAS DE DEPURACIÓN (osea revisamos si todo está OK) ---
print(f"DEBUG: Directorio actual de ejecución: {os.getcwd()}") #¿Dónde estoy operando actualmente?
print(f"DEBUG: Directorio del script backend.py: {os.path.dirname(os.path.abspath(__file__))}") #¿Donde se encuentra mi script (backend.py)?


# Full importación de las funciones a partir de los otros scripts, solo ocupamos las principales.
from ping_test import medir_ping
from jitter_perdida import medir_jitter_y_perdida
from download_test import medir_velocidad_descarga
from upload_test import medir_velocidad_subida

#Función para dar las recomendaciones
def dar_recomendaciones(latencia, jitter, perdida, descarga, subida):
    recomendaciones_lista = []
    #En esta lista entran todas las recomendaciones

    if latencia < 50:
        recomendaciones_lista.append("✅ Latencia buena: Ideal para juegos en línea, videollamadas y streaming.")
    elif latencia < 100:
        recomendaciones_lista.append("⚠️ Latencia aceptable: Puede haber pequeños retrasos en videollamadas o juegos.")
    else:
        recomendaciones_lista.append("❌ Latencia alta: Se recomienda revisar tu conexión, afecta juegos y llamadas.")

    if jitter < 30:
        recomendaciones_lista.append("✅ Jitter bajo: Buena estabilidad en videollamadas y transmisiones.")
    else:
        recomendaciones_lista.append("❌ Jitter alto: Posibles cortes o distorsión en videollamadas.")

    if perdida == 0:
        recomendaciones_lista.append("✅ Sin pérdida de paquetes: Conexión estable.")
    else:
        recomendaciones_lista.append("❌ Pérdida de paquetes detectada: Posibles interrupciones en servicios en tiempo real.")

    if descarga >= 30:
        recomendaciones_lista.append("✅ Buena velocidad de descarga: Ideal para streaming y descargas rápidas.")
    elif descarga >= 10:
        recomendaciones_lista.append("⚠️ Velocidad regular: Aceptable para navegación y video en baja resolución.")
    else:
        recomendaciones_lista.append("❌ Velocidad baja: Difícil ver videos o descargar archivos grandes.")

    if subida >= 10:
        recomendaciones_lista.append("✅ Buena velocidad de subida: Excelente para subir archivos y hacer lives.")
    elif subida >= 3:
        recomendaciones_lista.append("⚠️ Velocidad de subida regular: Aceptable para enviar documentos y videollamadas.")
    else:
        recomendaciones_lista.append("❌ Velocidad de subida baja: Videollamadas con posibles cortes.")
    
    return recomendaciones_lista
    #Y al final devuelve la lista 


templates_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'templates') 
#Construye la ruta completa para que Flask busqué los archivos de la plantilla HTML que tenemos
app = Flask(__name__, template_folder=templates_dir)
#Buscar la plantilla HTML en templates

print(f"DEBUG: Flask root_path: {app.root_path}") #Ruta que ha seguido FLASK
print(f"DEBUG: Flask template_folder: {app.template_folder}") #Ruta donde FLASK va a buscar el template con el HTML

# Ruta para servir el archivo HTML principal
@app.route('/') #Asocia una URL raíz para la aplicación
def index(): #Maneja el indice del sitio
    return render_template('index.html') #Renderiza el HTML

# Ruta para ejecutar todas las pruebas
@app.route('/api/ejecutar_todo', methods=['GET']) #Cuando se haga una solicitud GET, ejecutar todo.
def ejecutar_todo():
    try:
        latencia, perdida_ping, _ = medir_ping()
        jitter, perdida_jitter = medir_jitter_y_perdida()
        descarga = medir_velocidad_descarga()
        subida = medir_velocidad_subida()
        
        recomendaciones = dar_recomendaciones(latencia, jitter, perdida_ping, descarga, subida)

        resultados = {
            "latencia": latencia,
            "perdida_ping": perdida_ping,
            "jitter": jitter,
            "perdida_jitter": perdida_jitter,
            "descarga": descarga,
            "subida": subida,
            "recomendaciones": recomendaciones
        }
        return jsonify(resultados) #Datos python --> Datos JSON
    except Exception as e:
        return jsonify({"error": str(e)}), 500  #Devuelve error en dato JSON

# Ruta para medir solo ping
@app.route('/api/ping', methods=['GET']) #Cuando se haga una solicitud GET, solo ejecutar prueba de ping y pérdida
def api_ping():
    try:
        latencia, perdida, _ = medir_ping()
        return jsonify({"latencia": latencia, "perdida": perdida})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Ruta para medir jitter y perdida
@app.route('/api/jitter_perdida', methods=['GET']) #Cuando se haga una solicitud GET, solo ejecutar prueba de jitter y pérdida
def api_jitter_perdida():
    try:
        jitter, perdida = medir_jitter_y_perdida()
        return jsonify({"jitter": jitter, "perdida": perdida})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Ruta para medir velocidad de descarga
@app.route('/api/descarga', methods=['GET']) #Cuando se haga una solicitud GET, solo ejecutar prueba de velocidad de descarga
def api_descarga():
    try:
        velocidad = medir_velocidad_descarga()
        return jsonify({"descarga": velocidad})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Ruta para medir velocidad de subida
@app.route('/api/subida', methods=['GET']) #Cuando se haga una solicitud GET, solo ejecutar prueba de velocidad de subida
def api_subida():
    try:
        velocidad = medir_velocidad_subida()
        return jsonify({"subida": velocidad})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # Accesibilidad desde cualquier IP en la red local
    app.run(host='0.0.0.0', debug=True)
