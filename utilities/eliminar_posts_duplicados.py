import os
import re
import logging
from datetime import datetime

# --- Configuración ---
NOMBRE_ARCHIVO_MIGRACION = "../blog/migrations/0004_populate_posts.py"
# --------------------

class MigrationCleaner:
    def __init__(self, filename: str):
        script_path = os.path.dirname(os.path.abspath(__file__))
        self.filepath = os.path.join(script_path, filename)
        
        # Configuración del logger
        log_dir = os.path.join(script_path, 'logs')
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
        
        timestamp = datetime.now().strftime("%d_%m_%Y_%H_%M_%S")
        log_filename = f"limpieza_slugs_{timestamp}.log"
        self.log_filepath = os.path.join(log_dir, log_filename)
        
        # Limpiamos handlers para evitar logs duplicados
        for handler in logging.root.handlers[:]:
            logging.root.removeHandler(handler)
            
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(message)s',
            handlers=[
                logging.FileHandler(self.log_filepath, mode='w', encoding='utf-8'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)

    def run(self):
        self.logger.info(f"Iniciando limpieza para: {self.filepath}")
        
        # 1. Leer el contenido del archivo
        try:
            with open(self.filepath, 'r', encoding='utf-8') as f:
                content = f.read()
        except FileNotFoundError:
            self.logger.error(f"Error Crítico: No se encontró el archivo '{self.filepath}'.")
            return

        # 2. Aislar la sección de la lista de posts como una gran cadena de texto
        try:
            header, list_and_footer = content.split("posts_to_create = [", 1)
            list_str, footer = list_and_footer.rsplit("]", 1)
        except ValueError:
            self.logger.error("Error Crítico: No se pudo encontrar la lista 'posts_to_create = [...]' en el archivo.")
            return

        # 3. Encontrar todos los bloques de diccionario (cada post) usando regex
        # Este patrón busca desde un '{' hasta el '},' final de cada bloque
        post_blocks = re.findall(r"(\s*\{\s*.*?\},)", list_str, re.DOTALL)
        
        if not post_blocks:
            self.logger.error("No se encontraron bloques de posts con el formato esperado.")
            return

        self.logger.info(f"Se han encontrado {len(post_blocks)} bloques de post en el archivo.")

        # 4. Eliminar duplicados basándose en el slug extraído de cada bloque de texto
        seen_slugs = set()
        unique_post_blocks = []
        duplicates_found = 0
        
        for block in post_blocks:
            # Extraer el slug de cada bloque de texto
            slug_match = re.search(r"'slug':\s*[\"'](.*?)[\"']", block)
            if slug_match:
                slug = slug_match.group(1)
                if slug not in seen_slugs:
                    seen_slugs.add(slug)
                    unique_post_blocks.append(block)
                else:
                    self.logger.warning(f"DUPLICADO ENCONTRADO Y ELIMINADO: {slug}")
                    duplicates_found += 1
            else:
                # Si un bloque no tiene slug, lo conservamos por seguridad
                unique_post_blocks.append(block)

        if duplicates_found == 0:
            self.logger.info("¡Análisis completado! No se encontraron duplicados.")
            return

        # 5. Reconstruir el archivo con los bloques únicos
        cleaned_list_str = "".join(unique_post_blocks)
        new_content = header + "posts_to_create = [" + cleaned_list_str + "]" + footer
        
        try:
            with open(self.filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            self.logger.info(f"Archivo '{self.filepath}' actualizado correctamente.")
        except IOError as e:
            self.logger.error(f"Error Crítico al escribir en el archivo: {e}")
            return

        # 6. Mostrar resumen final
        summary = (
            "\n--- RESUMEN FINAL ---\n"
            f"Posts duplicados eliminados: {duplicates_found}\n"
            f"Número final de posts únicos: {len(unique_post_blocks)}\n"
            f"Log detallado guardado en: {self.log_filepath}\n"
        )
        self.logger.info(summary)


if __name__ == "__main__":
    cleaner = MigrationCleaner(NOMBRE_ARCHIVO_MIGRACION)
    cleaner.run()