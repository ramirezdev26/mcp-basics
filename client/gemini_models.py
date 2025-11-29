# Importamos las librerías necesarias
import os
from dotenv import load_dotenv
import google.generativeai as genai

# Cargamos la clave de API desde el archivo .env y configuramos el cliente de Gemini
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

print("=== MODELOS DISPONIBLES EN TU CUENTA ===\n")

for model in genai.list_models():
    print(model.name, "->", model.supported_generation_methods)
