document.addEventListener("DOMContentLoaded", function () {
    const texto = "La comunidad hispana donde Python cobra vida.";
    const contenedor = document.querySelector(".maquina");
    let i = 0;
  
    function escribir() {
      if (i < texto.length) {
        contenedor.textContent += texto.charAt(i);
        i++;
        setTimeout(escribir, 60);
      }
    }
  
    escribir();
  });
  