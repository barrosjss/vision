import os
import glob

try:
    import fitz  # PyMuPDF
except ImportError:
    print("Error: PyMuPDF no está instalado. Por favor ejecuta: pip install PyMuPDF")
    exit(1)

def convert_pdfs_to_text(input_dir, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    pdf_files = glob.glob(os.path.join(input_dir, "*.pdf"))
    
    if not pdf_files:
        print(f"No se encontraron PDFs en la carpeta: {input_dir}")
        return

    for pdf_path in pdf_files:
        filename = os.path.basename(pdf_path)
        name_without_ext = os.path.splitext(filename)[0]
        output_path = os.path.join(output_dir, f"{name_without_ext}.md")
        
        # Saltamos si ya fue convertido para ahorrar tiempo (podemos borrar el .md si queremos reconvertir)
        if os.path.exists(output_path):
            print(f"Saltando {filename}, el archivo {name_without_ext}.md ya existe.")
            continue

        print(f"Convirtiendo {filename} a Markdown...")
        
        try:
            doc = fitz.open(pdf_path)
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(f"# Documento original: {filename}\n\n")
                for page_num in range(len(doc)):
                    page = doc.load_page(page_num)
                    text = page.get_text()
                    f.write(f"## Página {page_num + 1}\n\n")
                    # Escribimos el contenido ignorando posibles caracteres extraños
                    f.write(text + "\n\n---\n\n")
            print(f"  -> Guardado exitosamente en {output_path}")
        except Exception as e:
            print(f"Error procesando {filename}: {e}")

if __name__ == "__main__":
    # Aseguramos usar las rutas absolutas basadas en donde se encuentra este script
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    libros_dir = os.path.join(base_dir, "libros")
    output_dir = os.path.join(base_dir, "docs_extraidos")
    
    print("Iniciando conversión de PDFs a texto Markdown...\n")
    convert_pdfs_to_text(libros_dir, output_dir)
    print("\nProceso de conversión completado.")
