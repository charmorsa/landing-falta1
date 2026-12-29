# Falta Uno — Landing HTML

Sitio estático sin build ni dependencias. Abrir `index.html` o servir esta carpeta con `python3 -m http.server 8080`.

## Contenido
- Portada regional y páginas Argentina, Brasil, Paraguay, Uruguay y Chile.
- Brasil en portugués; Argentina, Paraguay, Uruguay y Chile con textos regionales.
- Diseño adaptable, navegación por país, preguntas desplegables, descarga desde Google Play y App Store y contacto por correo.
- Imágenes originales de la carpeta fotos: icono, gráfico de marca y pantalla de búsqueda de canchas.
- Política y eliminación de cuenta enlazadas a las páginas oficiales.

## SEO y publicación
Cada página incluye título y descripción propios, idioma, encabezados semánticos, metadatos sociales y datos estructurados Organization/WebPage. El contenido es HTML renderizado y no necesita JavaScript para ser indexado. No se inventan reseñas, cifras, precios ni cobertura.

Antes de subir, configurar el dominio público REAL de esta landing:

```sh
python3 generar.py --base-url https://TU-DOMINIO-REAL.com
```

Este comando regenera las seis páginas e incorpora canonical absoluto, hreflang recíproco (es, es-AR, pt-BR, es-PY, es-UY, es-CL y x-default), URL e imagen social. Por defecto conserva sitemap.xml y robots.txt exactamente como están. Solo si querés regenerarlos, agregá explícitamente --actualizar-sitemap al comando con --base-url; eso lista las seis páginas en el sitemap. Para actualizar únicamente los bloques de descarga y penales de HTML existente, ejecutá python3 actualizar_contenido.py; conserva los metadatos actuales. No se asumió que api.falta1.net sea el dominio público de esta landing.

Subir el HTML de portada, los cinco directorios regionales, assets, robots.txt y el sitemap generado a un hosting HTTPS estático que sirva index.html en cada directorio. Las seis páginas son públicas e indexables. Enviar el sitemap a Search Console una vez publicado. El SEO ayuda a la indexación, sin garantizar posiciones.

## Enlaces de acceso
Las seis páginas incluyen botones separados con iconos para Android (Google Play) e iOS (App Store). Enlace Android:
https://play.google.com/store/apps/details?id=com.falta1.app&pcampaignid=web_share

Los enlaces de contacto y registro de canchas mantienen soporte@falta1.net. App Store (iOS): https://apps.apple.com/us/app/nos-falta-uno/id6834519159 La página de Brasil traduce la landing; no afirma que la app esté en portugués. La disponibilidad depende de canchas y jugadores registrados por zona.

## Edición
Cambiar textos y enlaces en generar.py y volver a ejecutar. Estilos: assets/style.css. Selector de país: assets/site.js. Tipografías Google Fonts (Barlow Condensed y DM Sans), con fuentes del sistema de respaldo.

Información contrastada el 19/10/2026 con https://api.falta1.net/ y https://api.falta1.net/privacy.

Actualización 23/10/2026: enlace de Google Play proporcionado por el usuario incorporado en botones y preguntas frecuentes. El generador conserva la etiqueta de verificación de Google que exista en la portada.

## AdMob — app-ads.txt

Se agregó `app-ads.txt` con el registro de editor proporcionado por el propietario el 30/10/2026. Subirlo como texto plano a la raíz del sitio web que figure en Google Play: `https://DOMINIO/app-ads.txt`. Debe ser accesible sin autenticación y devolver su contenido, no una página HTML ni la portada. No basta con guardarlo en el repositorio o incluirlo dentro de la APK. No cambiar el ID de editor ni borrar otros registros publicitarios si se agregan en el futuro. El generador de HTML no necesita ejecutarse para esta modificación.

Referencia: https://support.google.com/admob/answer/9363762?hl=es

Actualización 26/11/2026: botones Android e iOS con iconos, disponibilidad en ambas plataformas y sección de penales en las seis páginas. Imagen assets/penales.svg: ilustración de presentación, no captura del juego. El texto describe el desafío de forma general sin afirmar modalidades o reglas no confirmadas. Se conservan sitemap.xml, robots.txt y app-ads.txt sin cambios. generar.py usa actualizar_contenido.py para mantener estas incorporaciones al regenerar.
