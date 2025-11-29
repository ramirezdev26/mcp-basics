import os

# Ruta absoluta del directorio base permitido
BASE_DIRECTORY = r"D:\Ronny"

def safe_path(relative_path: str):
    """
    Convierte una ruta relativa en una ruta absoluta segura
    dentro del BASE_DIRECTORY.
    """
    clean_path = relative_path.strip().lstrip("\\/")

    final_path = os.path.abspath(
        os.path.join(BASE_DIRECTORY, clean_path)
    )

    # Evita acceso fuera del directorio base
    if not final_path.startswith(os.path.abspath(BASE_DIRECTORY)):
        raise ValueError("Acceso fuera del directorio permitido")

    return final_path


# Listar archivos por nombre/patrón
def list_files_by_name(directory: str = "", pattern: str = ""):
    try:
        base_path = safe_path(directory)

        files = os.listdir(base_path)

        if pattern:
            files = [f for f in files if pattern.lower() in f.lower()]

        return {
            "base_directory": BASE_DIRECTORY,
            "current_directory": base_path,
            "count": len(files),
            "files": files
        }

    except Exception as e:
        return {"error": str(e)}

# Leer contenido de un archivo
def read_file_content(file_path: str):
    try:
        final_path = safe_path(file_path)

        with open(final_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()

        return {
            "file": final_path,
            "length": len(content),
            "preview": content[:500]
        }

    except Exception as e:
        return {"error": str(e)}

# Analizar un archivo (líneas, palabras, tamaño)
def analyze_file(file_path: str):
    try:
        final_path = safe_path(file_path)
        with open(final_path, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()

        words = sum(len(line.split()) for line in lines)
        size_bytes = os.path.getsize(final_path)

        return {
            "file": final_path,
            "lines": len(lines),
            "words": words,
            "size_bytes": size_bytes
        }

    except Exception as e:
        return {"error": str(e)}

# Buscar texto en archivos dentro de un directorio
def search_text_in_files(directory: str, text: str):
    results = []

    try:
        base_path = safe_path(directory)

        for root, _, files in os.walk(base_path):
            for file in files:
                path = os.path.join(root, file)

                try:
                    with open(path, "r", encoding="utf-8", errors="ignore") as f:
                        content = f.read()

                    if text.lower() in content.lower():
                        results.append(path)

                except:
                    pass

        return {
            "base_directory": BASE_DIRECTORY,
            "text_searched": text,
            "matches": len(results),
            "files": results
        }

    except Exception as e:
        return {"error": str(e)}
