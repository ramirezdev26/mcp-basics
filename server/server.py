import sys
import os

# Configuramos el directorio base para importar módulos
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, BASE_DIR)

from mcp.server.fastmcp import FastMCP
from tools.filesystem_tools import (
    list_files_by_name,
    read_file_content,
    analyze_file,
    search_text_in_files
)

# Crear la aplicación MCP
app = FastMCP("MCP FileSystem Server")

# Registrar las herramientas del sistema de archivos
app.tool()(list_files_by_name)
app.tool()(read_file_content)
app.tool()(analyze_file)
app.tool()(search_text_in_files)

if __name__ == "__main__":
    app.run()
