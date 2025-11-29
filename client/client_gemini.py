import asyncio
import os
from dotenv import load_dotenv
import google.generativeai as genai

# Asegúrate de tener instalada la librería mcp: pip install mcp
from mcp.client.stdio import StdioServerParameters, stdio_client
from mcp.client.session import ClientSession
from mcp.types import TextContent

# Configuramos la clave de API de Gemini
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Utilizar el modelo Gemini Flash más reciente
model = genai.GenerativeModel("gemini-flash-latest") 

# Ruta del directorio base y archivo objetivo
BASE_DIR = r"20251115203456"
TARGET_FILE = rf"{BASE_DIR}\string_element_template.xml"

async def main():
    # Asegúrate de que la ruta a server.py sea correcta relativa a donde ejecutas este script
    server_params = StdioServerParameters(
        command="python",
        args=["server/server.py"]
    )

    print("Conectando al servidor MCP...")

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            print(f"Leyendo archivo: {TARGET_FILE}")

            # Llamada a la herramienta del servidor MCP
            try:
                file_result = await session.call_tool(
                    "read_file_content",
                    {"file_path": TARGET_FILE}
                )
            except Exception as e:
                print(f"Error llamando a la herramienta MCP: {e}")
                return

            # Procesar el contenido devuelto por MCP
            content = ""
            if not file_result.content:
                print("El servidor MCP devolvió una respuesta vacía.")
                return

            for block in file_result.content:
                if isinstance(block, TextContent):
                    content += block.text
                elif hasattr(block, "text"): # Fallback por si la versión de librería varía
                    content += block.text
                else:
                    print(f"Tipo de contenido ignorado: {type(block)}")

            if not content:
                print("No se pudo extraer texto del archivo.")
                return

            print("\nEnviando contenido a Gemini...")
            
            prompt = f"""
            Analiza el siguiente archivo XML/código y dime:
            1. De qué trata (contexto técnico)
            2. Si hay errores de sintaxis evidentes
            3. Un resumen corto

            --- INICIO ARCHIVO ---
            {content}
            --- FIN ARCHIVO ---
            """

            try:
                response = model.generate_content(prompt)
                print("\n--- RESPUESTA DE GEMINI ---")
                print(response.text)
            except Exception as e:
                print(f"Error al conectar con Gemini: {e}")

if __name__ == "__main__":
    asyncio.run(main())
