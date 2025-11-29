# Importamos las librerías necesarias
import asyncio
from mcp.client.stdio import StdioServerParameters, stdio_client
from mcp.client.session import ClientSession

# Directorio base donde se encuentran los archivos a procesar
BASE_DIR = r"20251115203456"

async def main():
    
    # Configurar los parámetros del servidor para iniciar el servidor MCP
    server_params = StdioServerParameters(
        command="python",
        args=["server/server.py"]
    )

    # Iniciar el cliente MCP y conectarse al servidor
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # Ver herramientas disponibles
            tools = await session.list_tools()
            print("Herramientas:", tools)

            # LISTAR ARCHIVOS .xml
            print("\n--- LISTAR ARCHIVOS XML ---")
            result = await session.call_tool(
                "list_files_by_name",
                {
                    "directory": BASE_DIR,
                    "pattern": ".xml"
                }
            )
            print(result)

            # ANALIZAR ARCHIVO ESPECÍFICO
            target_file = rf"{BASE_DIR}\string_element_template.xml"

            print("\n--- ANALIZAR ARCHIVO ---")
            result = await session.call_tool(
                "analyze_file",
                {"file_path": target_file}
            )
            print(result)

            # LEER CONTENIDO DEL ARCHIVO
            print("\n--- LEER ARCHIVO ---")
            result = await session.call_tool(
                "read_file_content",
                {"file_path": target_file}
            )
            print(result)

            # BUSCAR TEXTO EN ARCHIVOS
            print("\n--- BUSCAR TEXTO EN ARCHIVOS ---")
            result = await session.call_tool(
                "search_text_in_files",
                {
                    "directory": BASE_DIR,
                    "text": "import"
                }
            )
            print(result)

asyncio.run(main())
