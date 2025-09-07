function tick(){const d=new Date();document.getElementById('fecha').textContent=d.toLocaleDateString('es-ES');document.getElementById('hora').textContent=d.toLocaleTimeString('es-ES');}
setInterval(tick,1000);tick();
