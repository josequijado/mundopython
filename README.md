# MundoPython

**Versión actual:** 2025-07-29  
**Estado:** En desarrollo (estructura y diseño base completados)

---

## 📌 Descripción del proyecto

**MundoPython** es un portal web en español para la comunidad hispanohablante de Python, donde los usuarios podrán:

- Aprender y compartir contenidos relacionados con Python.
- Registrarse, iniciar sesión o acceder mediante redes sociales.
- Interactuar con publicaciones, comentarios y otros miembros.

---

## 🏗️ Estructura actual implementada

### 🌐 Página principal (`/`)

Diseñada con tres zonas bien definidas:

1. **Columna izquierda (categorías):**
   - Estilizada con fondo azul Python y botones en amarillo.
   - Scroll vertical si excede el alto de la pantalla.

2. **Zona central superior (buscador):**
   - Barra de búsqueda con diseño Python (azul/amarillo).
   - Campo con borde redondeado, botón con estilo coherente.

3. **Zona central inferior (contenido de presentación):**
   - Fondo completamente amarillo.
   - Título de bienvenida.
   - Rótulo con animación `rotateX` (360° adelante/atrás).
   - Subtítulo estilizado (color, tipografía).
   - Logo de Python en la parte inferior izquierda.
   - Botones de acceso con redes sociales alineados a la derecha.

---

## 🎨 Estilos y efectos implementados

- Estilo responsive general con SASS.
- Colores corporativos de Python: `#306998` (azul) y `#FFD43B` (amarillo).
- Logo `rotulo_azul.png` con animación 3D en eje X.
- Logo de Python inferior con rotación 3D sobre eje Z (`hover`).
- Botones sociales con colores de marca:
  - Google: `#DB4437`
  - Facebook: `#3B5998`
  - GitHub: `#24292e`
  - X (Twitter): `#1DA1F2`
  - Instagram: `linear-gradient` multicolor
- Efecto `bump` (rebote) en los botones sociales al pasar el cursor.
- Alineación precisa: textos a la izquierda, iconos a la derecha.
- Margen controlado con `flex` y `gap`, sin desbordes.

---

## 📁 Archivos relevantes

### `/blog/templates/`
- `main.html`: plantilla principal de la página de inicio.
- Fragmentos reutilizables como `categorias.html`, `buscador.html`, `presentation.html`.

### `/blog/static/blog/sass/`
- `presentation.sass`: estilos para la zona de bienvenida.
- `main.sass`: estilos base de la página.
- `categorias.sass`, `buscador.sass`: componentes laterales.

### `/blog/static/blog/images/`
- `rotulo_azul.png`: rótulo de mundopython.es
- `logo_python.png`: logo oficial de Python en zona inferior izquierda.
- `logo_google.png`, `logo_facebook.png`, `logo_github.png`, `logo_instagram.png`, `logo_x.png`: iconos sociales.

---

## ⚠️ Pendiente de implementación

- Enlaces reales a las redes sociales con OAuth (`django-allauth`) en entorno de producción.
- Registro, login, y recuperación de contraseña funcionales.
- Sistema de publicaciones y comentarios.
- Panel de administración de contenido.
- Soporte multidioma.
- Tests automatizados.

---

## 🚀 Cómo compilar SASS (si usas CLI)

```bash
sass blog/static/blog/sass/presentation.sass blog/static/blog/css/presentation.css
```

Haz lo mismo con los demás archivos `.sass` del proyecto.

---

## 🧾 Requisitos

- Python 3.x
- Django
- SASS (`dart-sass` o compatible)
- Bootstrap (vía CDN)
- Iconos de redes en PNG (ya integrados)

---

## 📬 Autor

Este proyecto está siendo desarrollado con mimo, estilo y muchas ganas de compartir.  
¡Gracias por formar parte de **MundoPython**! 🐍💛💙
