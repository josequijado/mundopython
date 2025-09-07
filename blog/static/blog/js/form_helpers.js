document.addEventListener('DOMContentLoaded', function() {
    const fileInput = document.getElementById('id_adjunto_personalizado');
    const fileNameSpan = document.querySelector('.nombre-archivo');
    
    if (fileInput && fileNameSpan) {
        
        // Esta parte se encarga de mostrar el nombre del archivo cuando se selecciona
        fileInput.addEventListener('change', function(e) {
            const fileName = e.target.files.length > 0 ? e.target.files[0].name : 'Ningún archivo seleccionado';
            fileNameSpan.textContent = fileName;
        });

        // --- INICIO DEL TRUCO PARA "CANCELAR" ---
        // Necesitamos escuchar el clic en el input, pero como está oculto,
        // lo hacemos a través de su label.
        // Como no tenemos un id en el label, lo buscamos por su atributo 'for'.
        const fileLabelButton = document.querySelector(`label[for="${fileInput.id}"]`);

        if (fileLabelButton) {
            fileLabelButton.addEventListener('click', function() {
                // Reseteamos el valor del input. Esto es clave para poder
                // volver a seleccionar el mismo archivo si se desea.
                fileInput.value = '';

                // Añadimos un listener de un solo uso a la ventana
                window.addEventListener('focus', function() {
                    // Esperamos un instante para dar tiempo a que el evento 'change'
                    // se procese si el usuario SÍ seleccionó un archivo.
                    setTimeout(function() {
                        if (fileInput.files.length === 0) {
                            fileNameSpan.textContent = 'Ningún archivo seleccionado';
                        }
                    }, 200); // 200ms es un tiempo prudencial
                }, { once: true }); // El listener se auto-elimina después de ejecutarse una vez.
            });
        }
        // --- FIN DEL TRUCO ---
    }
});
