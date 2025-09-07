# Resumen de Contexto: Proyecto "MundoPython" (Blog Django)

## 1. Objetivo General del Proyecto

-   **Proyecto:** Blog sobre Python llamado `mundopython`.
-   **Funcionalidad principal:** Servir como plataforma para publicar y leer artículos sobre diversas tecnologías de Python, con un sistema de usuarios y moderación de contenido.
-   **Stack tecnológico:** Django, MySQL (MariaDB), `django-allauth` para autenticación, entorno virtual `.mp-env`.

## 2. Modelos de Datos Principales (simplificado)

-   **Usuario:** Sistema de usuarios con 3 roles:
    -   **Administrador:** Acceso total.
    -   **Usuario Registrado:** Puede enviar posts/comentarios para validación.
    -   **Visitante:** Solo puede leer.
-   **Entrada (Post):** Artículos del blog, asociados a una `Categoria` y un `Autor`. Tienen un campo de `estado` para gestionar la moderación ('publicado', 'pendiente', etc.).
-   **Comentario:** Asociados a una `Entrada` y a un `Usuario`. También sujetos a moderación.
-   **Categoría:** Para organizar las entradas del blog.

## 3. Decisiones Clave de Arquitectura

-   **Autenticación:** Se utiliza `django-allauth` como base, pero con un backend de autenticación personalizado (`auth_backend.py`) que permite el login usando **email o nick**.
-   **Flujo de Registro:** El registro requiere una **confirmación por correo electrónico** antes de que la cuenta del usuario esté activa.
-   **Estructura de Vistas:** El código de las vistas se ha organizado en un paquete `blog/views/` con ficheros separados para cada funcionalidad (acceso, categorías, etc.).
-   **Contenido Inicial:** Se ha creado una migración de datos (`populate_posts`) para poblar la base de datos con contenido inicial (usuarios, categorías y posts).

## 4. Estado Actual y Próximo Objetivo

-   **Último hito conseguido:** Solucionamos los problemas con la migración de datos para poblar la base de datos, separando la generación de posts en bloques manejables.
-   **Siguiente objetivo:** Integrar y personalizar completamente el sistema de `django-allauth`, asegurando que el login, registro y las plantillas personalizadas funcionen correctamente. También, limpiar los archivos de plantillas HTML que ya no son necesarios tras la integración.

---