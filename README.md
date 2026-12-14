# Bioservicios — Páginas legales para Meta Developers

Repositorio único para **tres páginas legales estáticas** y su publicación automática mediante **GitHub Actions → GitHub Pages**. No contiene ni despliega el backend `biobot`.

> **IMPORTANTE: BORRADORES.** El material está preparado para revisión jurídica y operativa, **no está listo para publicarse todavía**. El workflow falla deliberadamente mientras detecte `[PENDIENTE]`, «borrador» o «revisión interna» en las páginas públicas. No elimines esos textos sin comprobar y corregir la información que indican.

## Estructura

```text
bioservicios-legal/
├── .github/workflows/deploy-pages.yml
├── scripts/validate_pages.py
├── site/
│   ├── index.html
│   ├── assets/styles.css
│   ├── politica-de-privacidad/index.html
│   ├── eliminacion-de-datos/index.html
│   ├── terminos-y-condiciones/index.html
│   └── .nojekyll
├── content/                      # borradores Markdown editables, no publicados
│   ├── politica-de-privacidad.md
│   ├── eliminacion-de-datos.md
│   └── terminos-y-condiciones.md
└── README.md
```

## Antes de activar la publicación

1. Confirmar razón social, NIT, domicilio, correo de protección de datos, proveedores reales y plazos de conservación/borrado.
2. Ajustar los procedimientos descritos para que coincidan con el bot de Node.js realmente desplegado (especialmente autorizaciones, atención humana, y eliminación).
3. Revisar derechos del titular y responsabilidades bajo la normativa colombiana con el equipo jurídico/administrativo.
4. Revisar y actualizar **tanto** `content/*.md` como las páginas `site/**/index.html`. Los Markdown son fuente de edición, pero actualmente el despliegue publica únicamente HTML/CSS; **no genera HTML a partir de Markdown**.
5. Retirar *solo después* todos los avisos de borrador y marcadores pendientes de las páginas HTML.
6. Ejecutar `python scripts/validate_pages.py` hasta obtener `OK`.

## Crear el repositorio

En GitHub, crea **un repositorio público** llamado `bioservicios-legal` (para GitHub Free; la publicación GitHub Pages de repositorios privados depende del plan). Sube este contenido directamente a `main`. No subas `.env`, tokens, secretos o códigos del chatbot.

Desde tu PC, dentro de esta carpeta:

```powershell
git init
git add .
git commit -m "chore: legal pages and GitHub Pages workflow"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/bioservicios-legal.git
git push -u origin main
```

En **GitHub → repositorio → Settings → Pages → Build and deployment → Source**, elige **GitHub Actions**. El workflow se ejecuta al hacer `push` a `main` o manualmente en **Actions → Publicar páginas legales → Run workflow**.

El primer workflow **fallará por diseño** si los textos siguen como borradores. Corrige los datos legales antes del despliegue.

## Enlaces finales

Una vez que el workflow publique correctamente (reemplaza `TU_USUARIO`):

- `https://TU_USUARIO.github.io/bioservicios-legal/politica-de-privacidad/`
- `https://TU_USUARIO.github.io/bioservicios-legal/eliminacion-de-datos/`
- `https://TU_USUARIO.github.io/bioservicios-legal/terminos-y-condiciones/`

En Meta Developers > Configuración de la aplicación > Básica:

- **URL de la Política de privacidad**: primera URL.
- **Eliminación de datos de usuario**: selecciona *URL de instrucciones para la eliminación de datos* y pega la segunda URL.
- **URL de las Condiciones del servicio**: tercera URL.

Comprueba cada URL desde una ventana de incógnito antes de guardarla en Meta.

## Ver antes de publicar (local)

```powershell
python -m http.server 5500 --directory site
```

Abre `http://localhost:5500` en tu navegador. Esta vista previa no hace públicos los archivos.

## Más adelante: dominio de Bioservicios

Puedes añadir un subdominio, por ejemplo `legal.DOMINIO-DE-BIOSERVICIOS`, mediante **Settings → Pages → Custom domain** y los registros DNS indicados por GitHub. Esto es opcional, y no requiere modificar el backend de WhatsApp.

## Notas de seguridad

GitHub Pages sirve contenido **público y estático**: no almacenes secretos ni bases de datos de clientes. Publicar las páginas **no habilita por sí solo** la recepción de mensajes de WhatsApp, ni la coexistencia con el WhatsApp Business del celular.
