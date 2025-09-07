# utilities/autocompletar_po.py
import polib
from pathlib import Path

def autocompletar_traducciones():
    """
    Busca el archivo django.po y rellena todas las entradas vacías
    copiando el texto original (msgid) a la traducción (msgstr).
    """
    # Ruta a nuestro archivo de traducción
    po_file_path = Path("locale/es/LC_MESSAGES/django.po")

    if not po_file_path.exists():
        print(f"❌ Error: No se encontró el archivo en '{po_file_path}'")
        return

    print(f"📖 Leyendo archivo: {po_file_path}")
    po_file = polib.pofile(po_file_path)

    rellenados_count = 0
    for entry in po_file.untranslated_entries():
        entry.msgstr = entry.msgid
        rellenados_count += 1

    if rellenados_count > 0:
        print(f"✅ Se autocompletaron {rellenados_count} traducciones.")
        po_file.save()
        print("💾 Archivo guardado.")
    else:
        print("👍 No había traducciones pendientes por autocompletar.")

if __name__ == "__main__":
    autocompletar_traducciones()