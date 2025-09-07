# Guía Técnica del Proyecto: MundoPython

Este documento sirve como referencia rápida para las convenciones, variables y estructuras del proyecto.

## 1. Estructura de Archivos Clave

┌──(.mp-env)(chefo㉿kali)-[~/mundopython]
└─[17:59] $ tree

```
├── # Resumen de Contexto.md
├── blog
│   ├── admin.py
│   ├── apps.py
│   ├── auth_backend.py
│   ├── context_processors.py
│   ├── forms.py
│   ├── __init__.py
│   ├── management
│   │   ├── commands
│   │   │   ├── __init__.py
│   │   │   ├── __pycache__
│   │   │   │   ├── __init__.cpython-312.pyc
│   │   │   │   └── seed_data.cpython-312.pyc
│   │   │   └── seed_data.py
│   │   ├── __init__.py
│   │   └── __pycache__
│   │       └── __init__.cpython-312.pyc
│   ├── migrations
│   │   ├── 0001_initial.py
│   │   ├── 0002_usuario_tipo_usuario.py
│   │   ├── 0003_alter_entrada_estado.py
│   │   ├── 0004_populate_posts.py
│   │   ├── __init__.py
│   │   └── __pycache__
│   │       ├── 0001_initial.cpython-312.pyc
│   │       ├── 0001_initial.cpython-313.pyc
│   │       ├── 0002_usuario_tipo_usuario.cpython-313.pyc
│   │       ├── 0003_alter_entrada_estado.cpython-313.pyc
│   │       ├── 0003_contenido_inicial_posts.cpython-313.pyc
│   │       ├── 0003_populate_posts.cpython-313.pyc
│   │       ├── 0004_populate_posts (copia 1).cpython-313.pyc
│   │       ├── 0004_populate_posts.cpython-313.pyc
│   │       ├── eliminar_posts_duplicados.cpython-313.pyc
│   │       ├── __init__.cpython-312.pyc
│   │       └── __init__.cpython-313.pyc
│   ├── models.py
│   ├── __pycache__
│   │   ├── admin.cpython-312.pyc
│   │   ├── apps.cpython-312.pyc
│   │   ├── auth_backend.cpython-312.pyc
│   │   ├── forms.cpython-312.pyc
│   │   ├── __init__.cpython-312.pyc
│   │   ├── models.cpython-312.pyc
│   │   ├── urls.cpython-312.pyc
│   │   └── views.cpython-312.pyc
│   ├── signals.py
│   ├── static
│   │   └── blog
│   │       ├── css
│   │       │   ├── base.css
│   │       │   ├── base.css.map
│   │       │   ├── buscador.css
│   │       │   ├── buscador.css.map
│   │       │   ├── categorias.css
│   │       │   ├── categorias.css.map
│   │       │   ├── common
│   │       │   │   ├── 404.css
│   │       │   │   └── 404.css.map
│   │       │   ├── common.css
│   │       │   ├── main.css
│   │       │   ├── main.css.map
│   │       │   ├── presentation.css
│   │       │   └── presentation.css.map
│   │       ├── favicon
│   │       │   ├── android-chrome-192x192.png
│   │       │   ├── android-chrome-512x512.png
│   │       │   ├── apple-touch-icon.png
│   │       │   ├── favicon-16x16.ico
│   │       │   ├── favicon-16x16.png
│   │       │   ├── favicon-32x32.ico
│   │       │   ├── favicon-32x32.png
│   │       │   ├── favicon.ico
│   │       │   └── python.png
│   │       ├── images
│   │       │   ├── logo_facebook.png
│   │       │   ├── logo_github.png
│   │       │   ├── logo_google.png
│   │       │   ├── logo_instagram.png
│   │       │   ├── logo_mundopython.png
│   │       │   ├── logo_mundopython.svg
│   │       │   ├── logo_python.png
│   │       │   ├── logo_python.svg
│   │       │   ├── logo_x.png
│   │       │   ├── logo_x.png.png
│   │       │   ├── rotulo_amarillo.png
│   │       │   ├── rotulo_amarillo.psd
│   │       │   ├── rotulo_azul.png
│   │       │   └── rotulo_azul.psd
│   │       ├── js
│   │       │   ├── form_helpers.js
│   │       │   ├── presentation.js
│   │       │   └── scripts.js
│   │       └── sass
│   │           ├── base.sass
│   │           ├── buscador.sass
│   │           ├── categorias.sass
│   │           ├── common
│   │           │   ├── 404.sass
│   │           │   ├── _botones.sass
│   │           │   ├── _componentes.sass
│   │           │   ├── _estructura.sass
│   │           │   ├── _overrides.sass
│   │           │   ├── _redes_sociales.sass
│   │           │   └── _variables.sass
│   │           ├── contacto.sass
│   │           ├── layout.sass
│   │           ├── main.sass
│   │           ├── presentation.sass
│   │           └── signup.sass
│   ├── templates
│   │   ├── 404.html
│   │   ├── blog
│   │   │   ├── base.html
│   │   │   ├── contacto.html
│   │   │   ├── contenidos
│   │   │   │   └── categorias.html
│   │   │   ├── detalle_entrada.html
│   │   │   ├── inicio.html
│   │   │   ├── main.html
│   │   │   └── resultado_busqueda.html
│   │   └── common
│   │       ├── _buscador.html
│   │       ├── _categorias.html
│   │       ├── _presentation.html
│   │       └── _redes_sociales.html
│   ├── urls.py
│   ├── views
│   │   ├── busqueda.py
│   │   ├── categorias.py
│   │   ├── contacto.py
│   │   ├── detalle_entrada.py
│   │   ├── error_404.py
│   │   ├── __init__.py
│   │   ├── logout.py
│   │   ├── main.py
│   │   ├── __pycache__
│   │   │   ├── acceso.cpython-313.pyc
│   │   │   ├── busqueda.cpython-313.pyc
│   │   │   ├── categorias.cpython-313.pyc
│   │   │   ├── contacto.cpython-313.pyc
│   │   │   ├── detalle_entrada.cpython-313.pyc
│   │   │   ├── error_404.cpython-313.pyc
│   │   │   ├── __init__.cpython-313.pyc
│   │   │   ├── logout.cpython-313.pyc
│   │   │   ├── main.cpython-313.pyc
│   │   │   ├── password_reset.cpython-313.pyc
│   │   │   ├── test_404.cpython-313.pyc
│   │   │   └── usuario.cpython-313.pyc
│   │   └── test_404.py
│   └── views.py
├── categorias.csv
├── Codigos de seguridad alternativos de Google.txt.txt
├── entradas.csv
├── guia_markdown.docx
├── GUIA_PROYECTO.md
├── __init__.py
├── locale
│   └── es
│       └── LC_MESSAGES
│           ├── django.mo
│           └── django.po
├── manage.py
├── mundopython
│   ├── __init__.py
│   ├── __pycache__
│   │   ├── __init__.cpython-312.pyc
│   │   ├── settings.cpython-312.pyc
│   │   ├── urls.cpython-312.pyc
│   │   └── wsgi.cpython-312.pyc
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── mundopython.code-workspace
├── node_modules
│   ├── bootstrap
│   │   ├── dist
│   │   │   ├── css
│   │   │   │   ├── bootstrap.css
│   │   │   │   ├── bootstrap.css.map
│   │   │   │   ├── bootstrap-grid.css
│   │   │   │   ├── bootstrap-grid.css.map
│   │   │   │   ├── bootstrap-grid.min.css
│   │   │   │   ├── bootstrap-grid.min.css.map
│   │   │   │   ├── bootstrap-grid.rtl.css
│   │   │   │   ├── bootstrap-grid.rtl.css.map
│   │   │   │   ├── bootstrap-grid.rtl.min.css
│   │   │   │   ├── bootstrap-grid.rtl.min.css.map
│   │   │   │   ├── bootstrap.min.css
│   │   │   │   ├── bootstrap.min.css.map
│   │   │   │   ├── bootstrap-reboot.css
│   │   │   │   ├── bootstrap-reboot.css.map
│   │   │   │   ├── bootstrap-reboot.min.css
│   │   │   │   ├── bootstrap-reboot.min.css.map
│   │   │   │   ├── bootstrap-reboot.rtl.css
│   │   │   │   ├── bootstrap-reboot.rtl.css.map
│   │   │   │   ├── bootstrap-reboot.rtl.min.css
│   │   │   │   ├── bootstrap-reboot.rtl.min.css.map
│   │   │   │   ├── bootstrap.rtl.css
│   │   │   │   ├── bootstrap.rtl.css.map
│   │   │   │   ├── bootstrap.rtl.min.css
│   │   │   │   ├── bootstrap.rtl.min.css.map
│   │   │   │   ├── bootstrap-utilities.css
│   │   │   │   ├── bootstrap-utilities.css.map
│   │   │   │   ├── bootstrap-utilities.min.css
│   │   │   │   ├── bootstrap-utilities.min.css.map
│   │   │   │   ├── bootstrap-utilities.rtl.css
│   │   │   │   ├── bootstrap-utilities.rtl.css.map
│   │   │   │   ├── bootstrap-utilities.rtl.min.css
│   │   │   │   └── bootstrap-utilities.rtl.min.css.map
│   │   │   └── js
│   │   │       ├── bootstrap.bundle.js
│   │   │       ├── bootstrap.bundle.js.map
│   │   │       ├── bootstrap.bundle.min.js
│   │   │       ├── bootstrap.bundle.min.js.map
│   │   │       ├── bootstrap.esm.js
│   │   │       ├── bootstrap.esm.js.map
│   │   │       ├── bootstrap.esm.min.js
│   │   │       ├── bootstrap.esm.min.js.map
│   │   │       ├── bootstrap.js
│   │   │       ├── bootstrap.js.map
│   │   │       ├── bootstrap.min.js
│   │   │       └── bootstrap.min.js.map
│   │   ├── js
│   │   │   ├── dist
│   │   │   │   ├── alert.js
│   │   │   │   ├── alert.js.map
│   │   │   │   ├── base-component.js
│   │   │   │   ├── base-component.js.map
│   │   │   │   ├── button.js
│   │   │   │   ├── button.js.map
│   │   │   │   ├── carousel.js
│   │   │   │   ├── carousel.js.map
│   │   │   │   ├── collapse.js
│   │   │   │   ├── collapse.js.map
│   │   │   │   ├── dom
│   │   │   │   │   ├── data.js
│   │   │   │   │   ├── data.js.map
│   │   │   │   │   ├── event-handler.js
│   │   │   │   │   ├── event-handler.js.map
│   │   │   │   │   ├── manipulator.js
│   │   │   │   │   ├── manipulator.js.map
│   │   │   │   │   ├── selector-engine.js
│   │   │   │   │   └── selector-engine.js.map
│   │   │   │   ├── dropdown.js
│   │   │   │   ├── dropdown.js.map
│   │   │   │   ├── modal.js
│   │   │   │   ├── modal.js.map
│   │   │   │   ├── offcanvas.js
│   │   │   │   ├── offcanvas.js.map
│   │   │   │   ├── popover.js
│   │   │   │   ├── popover.js.map
│   │   │   │   ├── scrollspy.js
│   │   │   │   ├── scrollspy.js.map
│   │   │   │   ├── tab.js
│   │   │   │   ├── tab.js.map
│   │   │   │   ├── toast.js
│   │   │   │   ├── toast.js.map
│   │   │   │   ├── tooltip.js
│   │   │   │   ├── tooltip.js.map
│   │   │   │   └── util
│   │   │   │       ├── backdrop.js
│   │   │   │       ├── backdrop.js.map
│   │   │   │       ├── component-functions.js
│   │   │   │       ├── component-functions.js.map
│   │   │   │       ├── config.js
│   │   │   │       ├── config.js.map
│   │   │   │       ├── focustrap.js
│   │   │   │       ├── focustrap.js.map
│   │   │   │       ├── index.js
│   │   │   │       ├── index.js.map
│   │   │   │       ├── sanitizer.js
│   │   │   │       ├── sanitizer.js.map
│   │   │   │       ├── scrollbar.js
│   │   │   │       ├── scrollbar.js.map
│   │   │   │       ├── swipe.js
│   │   │   │       ├── swipe.js.map
│   │   │   │       ├── template-factory.js
│   │   │   │       └── template-factory.js.map
│   │   │   ├── index.esm.js
│   │   │   ├── index.umd.js
│   │   │   └── src
│   │   │       ├── alert.js
│   │   │       ├── base-component.js
│   │   │       ├── button.js
│   │   │       ├── carousel.js
│   │   │       ├── collapse.js
│   │   │       ├── dom
│   │   │       │   ├── data.js
│   │   │       │   ├── event-handler.js
│   │   │       │   ├── manipulator.js
│   │   │       │   └── selector-engine.js
│   │   │       ├── dropdown.js
│   │   │       ├── modal.js
│   │   │       ├── offcanvas.js
│   │   │       ├── popover.js
│   │   │       ├── scrollspy.js
│   │   │       ├── tab.js
│   │   │       ├── toast.js
│   │   │       ├── tooltip.js
│   │   │       └── util
│   │   │           ├── backdrop.js
│   │   │           ├── component-functions.js
│   │   │           ├── config.js
│   │   │           ├── focustrap.js
│   │   │           ├── index.js
│   │   │           ├── sanitizer.js
│   │   │           ├── scrollbar.js
│   │   │           ├── swipe.js
│   │   │           └── template-factory.js
│   │   ├── LICENSE
│   │   ├── package.json
│   │   ├── README.md
│   │   └── scss
│   │       ├── _accordion.scss
│   │       ├── _alert.scss
│   │       ├── _badge.scss
│   │       ├── bootstrap-grid.scss
│   │       ├── bootstrap-reboot.scss
│   │       ├── bootstrap.scss
│   │       ├── bootstrap-utilities.scss
│   │       ├── _breadcrumb.scss
│   │       ├── _button-group.scss
│   │       ├── _buttons.scss
│   │       ├── _card.scss
│   │       ├── _carousel.scss
│   │       ├── _close.scss
│   │       ├── _containers.scss
│   │       ├── _dropdown.scss
│   │       ├── forms
│   │       │   ├── _floating-labels.scss
│   │       │   ├── _form-check.scss
│   │       │   ├── _form-control.scss
│   │       │   ├── _form-range.scss
│   │       │   ├── _form-select.scss
│   │       │   ├── _form-text.scss
│   │       │   ├── _input-group.scss
│   │       │   ├── _labels.scss
│   │       │   └── _validation.scss
│   │       ├── _forms.scss
│   │       ├── _functions.scss
│   │       ├── _grid.scss
│   │       ├── helpers
│   │       │   ├── _clearfix.scss
│   │       │   ├── _color-bg.scss
│   │       │   ├── _colored-links.scss
│   │       │   ├── _focus-ring.scss
│   │       │   ├── _icon-link.scss
│   │       │   ├── _position.scss
│   │       │   ├── _ratio.scss
│   │       │   ├── _stacks.scss
│   │       │   ├── _stretched-link.scss
│   │       │   ├── _text-truncation.scss
│   │       │   ├── _visually-hidden.scss
│   │       │   └── _vr.scss
│   │       ├── _helpers.scss
│   │       ├── _images.scss
│   │       ├── _list-group.scss
│   │       ├── _maps.scss
│   │       ├── mixins
│   │       │   ├── _alert.scss
│   │       │   ├── _backdrop.scss
│   │       │   ├── _banner.scss
│   │       │   ├── _border-radius.scss
│   │       │   ├── _box-shadow.scss
│   │       │   ├── _breakpoints.scss
│   │       │   ├── _buttons.scss
│   │       │   ├── _caret.scss
│   │       │   ├── _clearfix.scss
│   │       │   ├── _color-mode.scss
│   │       │   ├── _color-scheme.scss
│   │       │   ├── _container.scss
│   │       │   ├── _deprecate.scss
│   │       │   ├── _forms.scss
│   │       │   ├── _gradients.scss
│   │       │   ├── _grid.scss
│   │       │   ├── _image.scss
│   │       │   ├── _list-group.scss
│   │       │   ├── _lists.scss
│   │       │   ├── _pagination.scss
│   │       │   ├── _reset-text.scss
│   │       │   ├── _resize.scss
│   │       │   ├── _table-variants.scss
│   │       │   ├── _text-truncate.scss
│   │       │   ├── _transition.scss
│   │       │   ├── _utilities.scss
│   │       │   └── _visually-hidden.scss
│   │       ├── _mixins.scss
│   │       ├── _modal.scss
│   │       ├── _navbar.scss
│   │       ├── _nav.scss
│   │       ├── _offcanvas.scss
│   │       ├── _pagination.scss
│   │       ├── _placeholders.scss
│   │       ├── _popover.scss
│   │       ├── _progress.scss
│   │       ├── _reboot.scss
│   │       ├── _root.scss
│   │       ├── _spinners.scss
│   │       ├── _tables.scss
│   │       ├── _toasts.scss
│   │       ├── _tooltip.scss
│   │       ├── _transitions.scss
│   │       ├── _type.scss
│   │       ├── utilities
│   │       │   └── _api.scss
│   │       ├── _utilities.scss
│   │       ├── _variables-dark.scss
│   │       ├── _variables.scss
│   │       └── vendor
│   │           └── _rfs.scss
│   ├── braces
│   │   ├── index.js
│   │   ├── lib
│   │   │   ├── compile.js
│   │   │   ├── constants.js
│   │   │   ├── expand.js
│   │   │   ├── parse.js
│   │   │   ├── stringify.js
│   │   │   └── utils.js
│   │   ├── LICENSE
│   │   ├── package.json
│   │   └── README.md
│   ├── chokidar
│   │   ├── esm
│   │   │   ├── handler.d.ts
│   │   │   ├── handler.js
│   │   │   ├── index.d.ts
│   │   │   ├── index.js
│   │   │   └── package.json
│   │   ├── handler.d.ts
│   │   ├── handler.js
│   │   ├── index.d.ts
│   │   ├── index.js
│   │   ├── LICENSE
│   │   ├── package.json
│   │   └── README.md
│   ├── detect-libc
│   │   ├── bin
│   │   │   └── detect-libc.js
│   │   ├── lib
│   │   │   └── detect-libc.js
│   │   ├── LICENSE
│   │   ├── package.json
│   │   └── README.md
│   ├── fill-range
│   │   ├── index.js
│   │   ├── LICENSE
│   │   ├── package.json
│   │   └── README.md
│   ├── immutable
│   │   ├── dist
│   │   │   ├── immutable.d.ts
│   │   │   ├── immutable.es.js
│   │   │   ├── immutable.js
│   │   │   ├── immutable.js.flow
│   │   │   └── immutable.min.js
│   │   ├── LICENSE
│   │   ├── package.json
│   │   └── README.md
│   ├── is-extglob
│   │   ├── index.js
│   │   ├── LICENSE
│   │   ├── package.json
│   │   └── README.md
│   ├── is-glob
│   │   ├── index.js
│   │   ├── LICENSE
│   │   ├── package.json
│   │   └── README.md
│   ├── is-number
│   │   ├── index.js
│   │   ├── LICENSE
│   │   ├── package.json
│   │   └── README.md
│   ├── micromatch
│   │   ├── index.js
│   │   ├── LICENSE
│   │   ├── package.json
│   │   └── README.md
│   ├── node-addon-api
│   │   ├── common.gypi
│   │   ├── except.gypi
│   │   ├── index.js
│   │   ├── LICENSE.md
│   │   ├── napi.h
│   │   ├── napi-inl.deprecated.h
│   │   ├── napi-inl.h
│   │   ├── node_addon_api.gyp
│   │   ├── node_api.gyp
│   │   ├── noexcept.gypi
│   │   ├── nothing.c
│   │   ├── package.json
│   │   ├── package-support.json
│   │   ├── README.md
│   │   └── tools
│   │       ├── check-napi.js
│   │       ├── clang-format.js
│   │       ├── conversion.js
│   │       ├── eslint-format.js
│   │       └── README.md
│   ├── @parcel
│   │   ├── watcher
│   │   │   ├── binding.gyp
│   │   │   ├── index.d.ts
│   │   │   ├── index.js
│   │   │   ├── index.js.flow
│   │   │   ├── LICENSE
│   │   │   ├── package.json
│   │   │   ├── README.md
│   │   │   ├── scripts
│   │   │   │   └── build-from-source.js
│   │   │   ├── src
│   │   │   │   ├── Backend.cc
│   │   │   │   ├── Backend.hh
│   │   │   │   ├── binding.cc
│   │   │   │   ├── Debounce.cc
│   │   │   │   ├── Debounce.hh
│   │   │   │   ├── DirTree.cc
│   │   │   │   ├── DirTree.hh
│   │   │   │   ├── Event.hh
│   │   │   │   ├── Glob.cc
│   │   │   │   ├── Glob.hh
│   │   │   │   ├── kqueue
│   │   │   │   │   ├── KqueueBackend.cc
│   │   │   │   │   └── KqueueBackend.hh
│   │   │   │   ├── linux
│   │   │   │   │   ├── InotifyBackend.cc
│   │   │   │   │   └── InotifyBackend.hh
│   │   │   │   ├── macos
│   │   │   │   │   ├── FSEventsBackend.cc
│   │   │   │   │   └── FSEventsBackend.hh
│   │   │   │   ├── PromiseRunner.hh
│   │   │   │   ├── shared
│   │   │   │   │   ├── BruteForceBackend.cc
│   │   │   │   │   └── BruteForceBackend.hh
│   │   │   │   ├── Signal.hh
│   │   │   │   ├── unix
│   │   │   │   │   ├── fts.cc
│   │   │   │   │   └── legacy.cc
│   │   │   │   ├── wasm
│   │   │   │   │   ├── include.h
│   │   │   │   │   ├── WasmBackend.cc
│   │   │   │   │   └── WasmBackend.hh
│   │   │   │   ├── Watcher.cc
│   │   │   │   ├── Watcher.hh
│   │   │   │   ├── watchman
│   │   │   │   │   ├── BSER.cc
│   │   │   │   │   ├── BSER.hh
│   │   │   │   │   ├── IPC.hh
│   │   │   │   │   ├── WatchmanBackend.cc
│   │   │   │   │   └── WatchmanBackend.hh
│   │   │   │   └── windows
│   │   │   │       ├── WindowsBackend.cc
│   │   │   │       ├── WindowsBackend.hh
│   │   │   │       ├── win_utils.cc
│   │   │   │       └── win_utils.hh
│   │   │   └── wrapper.js
│   │   ├── watcher-linux-x64-glibc
│   │   │   ├── LICENSE
│   │   │   ├── package.json
│   │   │   ├── README.md
│   │   │   └── watcher.node
│   │   └── watcher-linux-x64-musl
│   │       ├── LICENSE
│   │       ├── package.json
│   │       ├── README.md
│   │       └── watcher.node
│   ├── picomatch
│   │   ├── CHANGELOG.md
│   │   ├── index.js
│   │   ├── lib
│   │   │   ├── constants.js
│   │   │   ├── parse.js
│   │   │   ├── picomatch.js
│   │   │   ├── scan.js
│   │   │   └── utils.js
│   │   ├── LICENSE
│   │   ├── package.json
│   │   └── README.md
│   ├── @popperjs
│   │   └── core
│   │       ├── dist
│   │       │   ├── cjs
│   │       │   │   ├── enums.js
│   │       │   │   ├── enums.js.flow
│   │       │   │   ├── enums.js.map
│   │       │   │   ├── popper-base.js
│   │       │   │   ├── popper-base.js.flow
│   │       │   │   ├── popper-base.js.map
│   │       │   │   ├── popper.js
│   │       │   │   ├── popper.js.flow
│   │       │   │   ├── popper.js.map
│   │       │   │   ├── popper-lite.js
│   │       │   │   ├── popper-lite.js.flow
│   │       │   │   └── popper-lite.js.map
│   │       │   ├── esm
│   │       │   │   ├── createPopper.js
│   │       │   │   ├── dom-utils
│   │       │   │   │   ├── contains.js
│   │       │   │   │   ├── getBoundingClientRect.js
│   │       │   │   │   ├── getClippingRect.js
│   │       │   │   │   ├── getCompositeRect.js
│   │       │   │   │   ├── getComputedStyle.js
│   │       │   │   │   ├── getDocumentElement.js
│   │       │   │   │   ├── getDocumentRect.js
│   │       │   │   │   ├── getHTMLElementScroll.js
│   │       │   │   │   ├── getLayoutRect.js
│   │       │   │   │   ├── getNodeName.js
│   │       │   │   │   ├── getNodeScroll.js
│   │       │   │   │   ├── getOffsetParent.js
│   │       │   │   │   ├── getParentNode.js
│   │       │   │   │   ├── getScrollParent.js
│   │       │   │   │   ├── getViewportRect.js
│   │       │   │   │   ├── getWindow.js
│   │       │   │   │   ├── getWindowScrollBarX.js
│   │       │   │   │   ├── getWindowScroll.js
│   │       │   │   │   ├── instanceOf.js
│   │       │   │   │   ├── isLayoutViewport.js
│   │       │   │   │   ├── isScrollParent.js
│   │       │   │   │   ├── isTableElement.js
│   │       │   │   │   └── listScrollParents.js
│   │       │   │   ├── enums.js
│   │       │   │   ├── index.js
│   │       │   │   ├── modifiers
│   │       │   │   │   ├── applyStyles.js
│   │       │   │   │   ├── arrow.js
│   │       │   │   │   ├── computeStyles.js
│   │       │   │   │   ├── eventListeners.js
│   │       │   │   │   ├── flip.js
│   │       │   │   │   ├── hide.js
│   │       │   │   │   ├── index.js
│   │       │   │   │   ├── offset.js
│   │       │   │   │   ├── popperOffsets.js
│   │       │   │   │   └── preventOverflow.js
│   │       │   │   ├── popper-base.js
│   │       │   │   ├── popper.js
│   │       │   │   ├── popper-lite.js
│   │       │   │   ├── types.js
│   │       │   │   └── utils
│   │       │   │       ├── computeAutoPlacement.js
│   │       │   │       ├── computeOffsets.js
│   │       │   │       ├── debounce.js
│   │       │   │       ├── detectOverflow.js
│   │       │   │       ├── expandToHashMap.js
│   │       │   │       ├── getAltAxis.js
│   │       │   │       ├── getAltLen.js
│   │       │   │       ├── getBasePlacement.js
│   │       │   │       ├── getFreshSideObject.js
│   │       │   │       ├── getMainAxisFromPlacement.js
│   │       │   │       ├── getOppositePlacement.js
│   │       │   │       ├── getOppositeVariationPlacement.js
│   │       │   │       ├── getVariation.js
│   │       │   │       ├── math.js
│   │       │   │       ├── mergeByName.js
│   │       │   │       ├── mergePaddingObject.js
│   │       │   │       ├── orderModifiers.js
│   │       │   │       ├── rectToClientRect.js
│   │       │   │       ├── uniqueBy.js
│   │       │   │       ├── userAgent.js
│   │       │   │       └── within.js
│   │       │   └── umd
│   │       │       ├── enums.js
│   │       │       ├── enums.js.map
│   │       │       ├── enums.min.js
│   │       │       ├── enums.min.js.flow
│   │       │       ├── enums.min.js.map
│   │       │       ├── popper-base.js
│   │       │       ├── popper-base.js.map
│   │       │       ├── popper-base.min.js
│   │       │       ├── popper-base.min.js.flow
│   │       │       ├── popper-base.min.js.map
│   │       │       ├── popper.js
│   │       │       ├── popper.js.map
│   │       │       ├── popper-lite.js
│   │       │       ├── popper-lite.js.map
│   │       │       ├── popper-lite.min.js
│   │       │       ├── popper-lite.min.js.flow
│   │       │       ├── popper-lite.min.js.map
│   │       │       ├── popper.min.js
│   │       │       ├── popper.min.js.flow
│   │       │       └── popper.min.js.map
│   │       ├── index.d.ts
│   │       ├── lib
│   │       │   ├── createPopper.d.ts
│   │       │   ├── createPopper.js
│   │       │   ├── createPopper.js.flow
│   │       │   ├── dom-utils
│   │       │   │   ├── contains.d.ts
│   │       │   │   ├── contains.js
│   │       │   │   ├── contains.js.flow
│   │       │   │   ├── getBoundingClientRect.d.ts
│   │       │   │   ├── getBoundingClientRect.js
│   │       │   │   ├── getBoundingClientRect.js.flow
│   │       │   │   ├── getClippingRect.d.ts
│   │       │   │   ├── getClippingRect.js
│   │       │   │   ├── getClippingRect.js.flow
│   │       │   │   ├── getCompositeRect.d.ts
│   │       │   │   ├── getCompositeRect.js
│   │       │   │   ├── getCompositeRect.js.flow
│   │       │   │   ├── getComputedStyle.d.ts
│   │       │   │   ├── getComputedStyle.js
│   │       │   │   ├── getComputedStyle.js.flow
│   │       │   │   ├── getDocumentElement.d.ts
│   │       │   │   ├── getDocumentElement.js
│   │       │   │   ├── getDocumentElement.js.flow
│   │       │   │   ├── getDocumentRect.d.ts
│   │       │   │   ├── getDocumentRect.js
│   │       │   │   ├── getDocumentRect.js.flow
│   │       │   │   ├── getHTMLElementScroll.d.ts
│   │       │   │   ├── getHTMLElementScroll.js
│   │       │   │   ├── getHTMLElementScroll.js.flow
│   │       │   │   ├── getLayoutRect.d.ts
│   │       │   │   ├── getLayoutRect.js
│   │       │   │   ├── getLayoutRect.js.flow
│   │       │   │   ├── getNodeName.d.ts
│   │       │   │   ├── getNodeName.js
│   │       │   │   ├── getNodeName.js.flow
│   │       │   │   ├── getNodeScroll.d.ts
│   │       │   │   ├── getNodeScroll.js
│   │       │   │   ├── getNodeScroll.js.flow
│   │       │   │   ├── getOffsetParent.d.ts
│   │       │   │   ├── getOffsetParent.js
│   │       │   │   ├── getOffsetParent.js.flow
│   │       │   │   ├── getParentNode.d.ts
│   │       │   │   ├── getParentNode.js
│   │       │   │   ├── getParentNode.js.flow
│   │       │   │   ├── getScrollParent.d.ts
│   │       │   │   ├── getScrollParent.js
│   │       │   │   ├── getScrollParent.js.flow
│   │       │   │   ├── getViewportRect.d.ts
│   │       │   │   ├── getViewportRect.js
│   │       │   │   ├── getViewportRect.js.flow
│   │       │   │   ├── getWindow.d.ts
│   │       │   │   ├── getWindow.js
│   │       │   │   ├── getWindow.js.flow
│   │       │   │   ├── getWindowScrollBarX.d.ts
│   │       │   │   ├── getWindowScrollBarX.js
│   │       │   │   ├── getWindowScrollBarX.js.flow
│   │       │   │   ├── getWindowScroll.d.ts
│   │       │   │   ├── getWindowScroll.js
│   │       │   │   ├── getWindowScroll.js.flow
│   │       │   │   ├── instanceOf.d.ts
│   │       │   │   ├── instanceOf.js
│   │       │   │   ├── instanceOf.js.flow
│   │       │   │   ├── isLayoutViewport.d.ts
│   │       │   │   ├── isLayoutViewport.js
│   │       │   │   ├── isLayoutViewport.js.flow
│   │       │   │   ├── isScrollParent.d.ts
│   │       │   │   ├── isScrollParent.js
│   │       │   │   ├── isScrollParent.js.flow
│   │       │   │   ├── isTableElement.d.ts
│   │       │   │   ├── isTableElement.js
│   │       │   │   ├── isTableElement.js.flow
│   │       │   │   ├── listScrollParents.d.ts
│   │       │   │   ├── listScrollParents.js
│   │       │   │   └── listScrollParents.js.flow
│   │       │   ├── enums.d.ts
│   │       │   ├── enums.js
│   │       │   ├── enums.js.flow
│   │       │   ├── index.d.ts
│   │       │   ├── index.js
│   │       │   ├── index.js.flow
│   │       │   ├── modifiers
│   │       │   │   ├── applyStyles.d.ts
│   │       │   │   ├── applyStyles.js
│   │       │   │   ├── applyStyles.js.flow
│   │       │   │   ├── arrow.d.ts
│   │       │   │   ├── arrow.js
│   │       │   │   ├── arrow.js.flow
│   │       │   │   ├── computeStyles.d.ts
│   │       │   │   ├── computeStyles.js
│   │       │   │   ├── computeStyles.js.flow
│   │       │   │   ├── eventListeners.d.ts
│   │       │   │   ├── eventListeners.js
│   │       │   │   ├── eventListeners.js.flow
│   │       │   │   ├── flip.d.ts
│   │       │   │   ├── flip.js
│   │       │   │   ├── flip.js.flow
│   │       │   │   ├── hide.d.ts
│   │       │   │   ├── hide.js
│   │       │   │   ├── hide.js.flow
│   │       │   │   ├── index.d.ts
│   │       │   │   ├── index.js
│   │       │   │   ├── index.js.flow
│   │       │   │   ├── offset.d.ts
│   │       │   │   ├── offset.js
│   │       │   │   ├── offset.js.flow
│   │       │   │   ├── popperOffsets.d.ts
│   │       │   │   ├── popperOffsets.js
│   │       │   │   ├── popperOffsets.js.flow
│   │       │   │   ├── preventOverflow.d.ts
│   │       │   │   ├── preventOverflow.js
│   │       │   │   └── preventOverflow.js.flow
│   │       │   ├── popper-base.d.ts
│   │       │   ├── popper-base.js
│   │       │   ├── popper-base.js.flow
│   │       │   ├── popper.d.ts
│   │       │   ├── popper.js
│   │       │   ├── popper.js.flow
│   │       │   ├── popper-lite.d.ts
│   │       │   ├── popper-lite.js
│   │       │   ├── popper-lite.js.flow
│   │       │   ├── types.d.ts
│   │       │   ├── types.js
│   │       │   ├── types.js.flow
│   │       │   └── utils
│   │       │       ├── computeAutoPlacement.d.ts
│   │       │       ├── computeAutoPlacement.js
│   │       │       ├── computeAutoPlacement.js.flow
│   │       │       ├── computeOffsets.d.ts
│   │       │       ├── computeOffsets.js
│   │       │       ├── computeOffsets.js.flow
│   │       │       ├── debounce.d.ts
│   │       │       ├── debounce.js
│   │       │       ├── debounce.js.flow
│   │       │       ├── detectOverflow.d.ts
│   │       │       ├── detectOverflow.js
│   │       │       ├── detectOverflow.js.flow
│   │       │       ├── expandToHashMap.d.ts
│   │       │       ├── expandToHashMap.js
│   │       │       ├── expandToHashMap.js.flow
│   │       │       ├── getAltAxis.d.ts
│   │       │       ├── getAltAxis.js
│   │       │       ├── getAltAxis.js.flow
│   │       │       ├── getAltLen.d.ts
│   │       │       ├── getAltLen.js
│   │       │       ├── getAltLen.js.flow
│   │       │       ├── getBasePlacement.d.ts
│   │       │       ├── getBasePlacement.js
│   │       │       ├── getBasePlacement.js.flow
│   │       │       ├── getFreshSideObject.d.ts
│   │       │       ├── getFreshSideObject.js
│   │       │       ├── getFreshSideObject.js.flow
│   │       │       ├── getMainAxisFromPlacement.d.ts
│   │       │       ├── getMainAxisFromPlacement.js
│   │       │       ├── getMainAxisFromPlacement.js.flow
│   │       │       ├── getOppositePlacement.d.ts
│   │       │       ├── getOppositePlacement.js
│   │       │       ├── getOppositePlacement.js.flow
│   │       │       ├── getOppositeVariationPlacement.d.ts
│   │       │       ├── getOppositeVariationPlacement.js
│   │       │       ├── getOppositeVariationPlacement.js.flow
│   │       │       ├── getVariation.d.ts
│   │       │       ├── getVariation.js
│   │       │       ├── getVariation.js.flow
│   │       │       ├── math.d.ts
│   │       │       ├── math.js
│   │       │       ├── math.js.flow
│   │       │       ├── mergeByName.d.ts
│   │       │       ├── mergeByName.js
│   │       │       ├── mergeByName.js.flow
│   │       │       ├── mergePaddingObject.d.ts
│   │       │       ├── mergePaddingObject.js
│   │       │       ├── mergePaddingObject.js.flow
│   │       │       ├── orderModifiers.d.ts
│   │       │       ├── orderModifiers.js
│   │       │       ├── orderModifiers.js.flow
│   │       │       ├── rectToClientRect.d.ts
│   │       │       ├── rectToClientRect.js
│   │       │       ├── rectToClientRect.js.flow
│   │       │       ├── uniqueBy.d.ts
│   │       │       ├── uniqueBy.js
│   │       │       ├── uniqueBy.js.flow
│   │       │       ├── userAgent.d.ts
│   │       │       ├── userAgent.js
│   │       │       ├── userAgent.js.flow
│   │       │       ├── within.d.ts
│   │       │       ├── within.js
│   │       │       └── within.js.flow
│   │       ├── LICENSE.md
│   │       ├── package.json
│   │       └── README.md
│   ├── readdirp
│   │   ├── esm
│   │   │   ├── index.d.ts
│   │   │   ├── index.js
│   │   │   └── package.json
│   │   ├── index.d.ts
│   │   ├── index.js
│   │   ├── LICENSE
│   │   ├── package.json
│   │   └── README.md
│   ├── sass
│   │   ├── LICENSE
│   │   ├── package.json
│   │   ├── README.md
│   │   ├── sass.dart.js
│   │   ├── sass.default.cjs
│   │   ├── sass.default.js
│   │   ├── sass.js
│   │   ├── sass.node.js
│   │   ├── sass.node.mjs
│   │   └── types
│   │       ├── compile.d.ts
│   │       ├── deprecations.d.ts
│   │       ├── exception.d.ts
│   │       ├── importer.d.ts
│   │       ├── index.d.ts
│   │       ├── legacy
│   │       │   ├── exception.d.ts
│   │       │   ├── function.d.ts
│   │       │   ├── importer.d.ts
│   │       │   ├── options.d.ts
│   │       │   ├── plugin_this.d.ts
│   │       │   └── render.d.ts
│   │       ├── logger
│   │       │   ├── index.d.ts
│   │       │   ├── source_location.d.ts
│   │       │   └── source_span.d.ts
│   │       ├── options.d.ts
│   │       ├── util
│   │       │   └── promise_or.d.ts
│   │       └── value
│   │           ├── argument_list.d.ts
│   │           ├── boolean.d.ts
│   │           ├── calculation.d.ts
│   │           ├── color.d.ts
│   │           ├── function.d.ts
│   │           ├── index.d.ts
│   │           ├── list.d.ts
│   │           ├── map.d.ts
│   │           ├── mixin.d.ts
│   │           ├── number.d.ts
│   │           └── string.d.ts
│   ├── source-map-js
│   │   ├── lib
│   │   │   ├── array-set.js
│   │   │   ├── base64.js
│   │   │   ├── base64-vlq.js
│   │   │   ├── binary-search.js
│   │   │   ├── mapping-list.js
│   │   │   ├── quick-sort.js
│   │   │   ├── source-map-consumer.d.ts
│   │   │   ├── source-map-consumer.js
│   │   │   ├── source-map-generator.d.ts
│   │   │   ├── source-map-generator.js
│   │   │   ├── source-node.d.ts
│   │   │   ├── source-node.js
│   │   │   └── util.js
│   │   ├── LICENSE
│   │   ├── package.json
│   │   ├── README.md
│   │   ├── source-map.d.ts
│   │   └── source-map.js
│   └── to-regex-range
│       ├── index.js
│       ├── LICENSE
│       ├── package.json
│       └── README.md
├── notas_registro.txt
├── package.json
├── package-lock.json
├── README.md
├── requirements.txt
├── templates
│   ├── account
│   │   ├── email
│   │   │   ├── email_confirmation_signup_message.txt
│   │   │   └── email_confirmation_signup_subject.txt
│   │   ├── login.html
│   │   ├── password_reset.html
│   │   ├── signup.ant
│   │   └── signup.html
│   └── common
├── usuarios.csv
└── utilities
    ├── 0004_populate_posts (copia 1).py
    ├── eliminar_posts_duplicados.py
    └── logs
        └── limpieza_slugs_03_08_2025_14_58_15.log

109 directories, 863 files
```


# **Variables de Estilo (SASS/CSS)** #

## **Variables CSS (definidas en _variables.sass bajo html) 

    --azul-python: #306998

    --amarillo-python: #FFD43B

    --alto-cabecera: 100px

    --alto-pie: 64px

## **Variables SASS (definidas en _variables.sass)

    $borde-amarillo-oscuro: #665500

    $borde-azul-oscuro: #244E70 (calculado a partir de darken(...))

    $bordes-campos: 3px solid $borde-amarillo-oscuro

    $borde-pie: 1px solid $borde-amarillo-oscuro

    $borde-cabecera: 1px solid $borde-azul-oscuro


# **Clases CSS de Utilidad Globales 

### Estas clases están definidas en base.sass y se pueden aplicar a cualquier elemento HTML para darle un estilo consistente.

    bg-amarillo-python: Aplica el color de fondo amarillo principal (--amarillo-python). Se usa en los contenedores principales de las páginas.

    bg-azul-python: Aplica el color de fondo azul principal (--azul-python).

    text-python-blue: Aplica el color de texto azul principal (--azul-python).

    text-python-yellow: Aplica el color de texto amarillo principal (--amarillo-python).

### Clases de Bootstrap de Uso Frecuente

    fw-bold: Aplica negrita al texto (font-weight: bold).

# Nombres de Bloques de Plantillas (base.html)

### Estos son los bloques definidos en la plantilla principal blog/templates/blog/base.html que las plantillas "hijas" pueden rellenar. Es crucial usar estos nombres exactos.

    {% block head_title %}: Se usa para definir el contenido de la etiqueta <title> en la cabecera del HTML. Ideal para el SEO y el título en la pestaña del navegador.

    {% block body_class %}: Permite inyectar una o más clases CSS a la etiqueta <body> desde una plantilla hija. Útil para aplicar estilos de fondo o de layout específicos para una página.

    {% block extra_css %}: Un espacio reservado dentro del <head> para añadir enlaces a hojas de estilo (<link rel="stylesheet" ...>) adicionales que solo sean necesarias en una página concreta.

    {% block contenido %}: El bloque principal donde se renderiza todo el contenido visible de la página (formularios, artículos, etc.).

    .card: Contenedor principal para formularios y secciones.

    .card-body: Contenedor interno de una .card. Lo hemos modificado globalmente en _componentes.sass para añadir un background-color semitransparente y un border-radius de 1rem.

    .fw-bold: (Bootstrap) Aplica negrita al texto (font-weight: bold).

    .text-center: (Bootstrap) Centra el texto.

    .justify-content-center: (Bootstrap) Centra elementos horizontalmente en un contenedor flex.

    .align-items-center: (Bootstrap) Centra elementos verticalmente en un contenedor flex.

