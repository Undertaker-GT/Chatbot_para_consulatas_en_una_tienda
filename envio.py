from flask import Flask, render_template, request, jsonify
app = Flask(__name__)

#pip install google-generativeai pandas openpyxl
#pip install flask

import google.generativeai as genai
import pandas as pd

genai.configure(api_key="AIzaSyCUtRd8Wm0k5F9M3ZY-EcWbOH1ytc7zd5Q")
model = genai.GenerativeModel('gemini-2.0-flash')

def leer_excel(nombre_archivo):
    df = pd.read_excel(nombre_archivo)
    return df.to_string()

@app.route('/')
def template():
    return render_template("form.html")

@app.route('/usuario', methods=['POST'])
def usuario():
    # Recibir datos del frontend
    data = request.get_json()
    mensaje_chat = data.get('mensaje', '')

    # Instrucciones sobre cómo responder
    como_responder = """
    Instrucciones para responder:
    1. Cuando te saluden, responde el saludo de manera cortés y amigable, con emojis.
    2. Mantén tus respuestas concisas y profesionales.
    3. Si te preguntan por productos, consulta el contexto proporcionado para dar información precisa.
    4. Para preguntas no relacionadas con productos, indica cortésmente que solo puedes ayudar con información de productos.
    5. Usa un tono amable pero formal en todas tus respuestas.
    6. Cuando soliciten varios productos, cotizaciones, listas o algo de este estilo responder listando los productos y despues de cada producto dar un salto de línea y no en un solo parrafo, recuerda dar precios y sumatorias totales.
    """

    def chat_with_gemini(prompt, contexto):
        full_prompt = f"""
        Responder siguiendo las instrucciones proporcionadas:
        {como_responder}
        Contexto de productos disponibles:
        {contexto}
        Pregunta del usuario: {prompt}
        """
        response = model.generate_content(full_prompt)
        return response.text
    
    nombre_archivo = "productos.xlsx"

    try:
        contexto = leer_excel(nombre_archivo)
        print("Archivo Excel cargado correctamente.")
    except Exception as e:
        print(f"Error al leer el archivo Excel: {e}")
        contexto = ""

    # Respuestas del chatbot
    if contexto:
        respuesta_chatbot = chat_with_gemini(mensaje_chat, contexto)
    else:
        respuesta_chatbot = "Servicio no disponible. No se pudo cargar la información de productos."

    # Enviar la respuesta al frontend
    return jsonify({'mensaje': respuesta_chatbot})

if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)