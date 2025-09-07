# utilities/limpiar_pycache.py

import shutil
from pathlib import Path

def limpiar_pycache_global():
    """
    Busca recursivamente todos los directorios __pycache__, muestra una lista
    completa y pide una única confirmación global antes de eliminarlos todos.
    """
    # Empezamos la búsqueda desde el directorio raíz del proyecto
    directorio_actual = Path('.')
    
    # Usamos rglob para encontrar todos los directorios que coincidan con el nombre
    pycache_dirs = list(directorio_actual.rglob('__pycache__'))

    if not pycache_dirs:
        print("✅ No se encontraron directorios __pycache__.")
        return

    print(f"🔍 Se encontraron {len(pycache_dirs)} directorios __pycache__ listos para ser eliminados:\n")

    # Mostramos la lista completa primero
    for directorio in pycache_dirs:
        print(f"  -> {directorio.resolve()}")
    
    # Pedimos una única confirmación global
    print("\n------------------------------------------------------------")
    respuesta = input("❓ ¿Estás seguro de que quieres eliminar TODOS estos directorios? (s/n): ").lower()
    print("------------------------------------------------------------\n")

    if respuesta == 's':
        eliminados_count = 0
        for directorio in pycache_dirs:
            try:
                # shutil.rmtree elimina un directorio y todo su contenido
                shutil.rmtree(directorio)
                print(f"   🗑️  Eliminado: {directorio.resolve()}")
                eliminados_count += 1
            except OSError as e:
                print(f"   ❌ Error al eliminar el directorio {directorio.resolve()}: {e}")
        
        print(f"\n--- Limpieza finalizada. Se eliminaron {eliminados_count} directorios. ---")
    else:
        print("⏩ Operación cancelada por el usuario. No se ha eliminado nada.")

if __name__ == "__main__":
    limpiar_pycache_global()
