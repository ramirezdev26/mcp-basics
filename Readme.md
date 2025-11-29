CONFIGURACION PARA FILE SYSTEM

1. Crear un proyecto nuevo en un directorio local
2. Preparación del entorno y activar:
python -m venv mcp-env
./mcp-env/Scripts/activate

3. Instalar librerias requeridas
    python -m pip install --upgrade pip
    pip install mcp anyio fastapi uvicorn python-dotenv

4. Descargar y copiar el SDK para Python
https://github.com/modelcontextprotocol/python-sdk


CONFIGURACION PARA EL MODELO

1. Entra a: https://aistudio.google.com
2. Inicia sesión con Google y obten el API Key
    Obtendrás algo como: AIzaSyxxxxxxxxxxxxxxxx
3. Guardar el valor en .env
    GEMINI_API_KEY=AIzaSyxxxxxxxxxxxxxxxx
4. Instalar librerias necesarias en tu entorno virtual:
    pip install google-generativeai python-dotenv


EJECUTAR EL CLIENTE Y SERVIDOR

python.exe .\client\client.py
o
python.exe .\client\client_gemini.py