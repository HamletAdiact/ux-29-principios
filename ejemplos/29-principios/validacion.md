# Validación del taller visual

**Candidato para documentación del repositorio 29 principios de UX, base v3.0.0 / commit 6912b3d3ff06d09cd23181717774cbec6845ea9d.**

Se conservan intactas las fichas de evidencia, la skill, el ejemplo anterior de inventario, el comparador y sus dependencias. Se añade documentación visual; no se cambia el comportamiento de instalación. Las escenas son ilustraciones originales con datos ficticios. El archivo HTML es autocontenido y no inicia operaciones reales, escrituras fuera de la página ni solicitudes de red.

## Pruebas reproducibles

- Microsoft Edge/Chromium 159.0.4402.78, ejecución headless local.
- **29/29** principios, sin identificadores duplicados, una comparación por regla y 29 enlaces de índice.
- **674 comprobaciones** superadas: interacción específica de cada caso; navegación por hash y atrás; índice activo/foco; búsqueda con cero resultados y restauración, filtro de categoría y reinicio; dos estados visibles y reflujo sin desplazamiento horizontal en cada uno de los cinco anchos 320, 375, 768, 1280 y 1440 CSS px; controles relevantes de al menos 42 px de alto, salvo controles pequeños dentro de sus etiquetas interactivas; movimiento reducido; cero errores JavaScript y cero peticiones HTTP(S) durante la prueba.
- Se revisó la composición visual de las 29 capturas de escritorio, además de cuatro capturas en móvil. La portada incluye el índice de navegación y búsqueda. Los estados comparados son escenas ilustradas y simulaciones interactivas, no capturas de una aplicación real.

Para ejecutar la batería opcional, desde un checkout con Node.js y Playwright instalados para desarrollo:

```sh
node tests/test_gallery_visual.cjs
# Para guardar capturas nuevas en una carpeta aislada:
node tests/test_gallery_visual.cjs ejemplos/29-principios/index.html ./capturas-validacion
```

Puedes apuntar `CHROMIUM_PATH` a un Chromium/Edge ya instalado. No hace falta ninguna dependencia para **ver** o **usar** la galería. Las pruebas no sustituyen pruebas con personas, lector de pantalla, examen exhaustivo WCAG, todos los navegadores o dispositivos físicos. No se midieron tiempo humano, satisfacción, conversión ni ahorro de clics. El texto «Aplicado» de la tabla describe una decisión visible del visor, no certificación del principio.

## Auditoría de la propia presentación

La galería no fuerza todos los principios en su contenedor: los relativos a conciliación, importes, automatización y gráficos tienen ejemplos propios, sin introducir tareas ajenas en el visor. Las fichas bibliográficas siguen siendo la referencia de alcance y límites.

| Regla | Alcance en el visor | Decisión o comprobación |
| --- | --- | --- |
| [01. Ley de Tesler](../../skills/ux-29-principios/references/evidencia.md#p01) | Aplicado | La galería calcula cuenta de resultados y estado de selección, no exige numerar manualmente. |
| [02. Carga cognitiva](../../skills/ux-29-principios/references/evidencia.md#p02) | Aplicado | Filtros, ejemplos e instrucciones visibles juntos; se muestra un caso por vez. |
| [03. Ley de proximidad](../../skills/ux-29-principios/references/evidencia.md#p03) | Aplicado | Etiquetas y ayuda junto a su control; mensajes de búsqueda junto al índice. |
| [04. Regla del pico y el final](../../skills/ux-29-principios/references/evidencia.md#p04) | Parcial | Búsqueda vacía, navegación y reinicio con estado. No se midió recuerdo de experiencia. |
| [05. Principio de Pareto](../../skills/ux-29-principios/references/evidencia.md#p05) | Parcial | Cuatro categorías y consulta por nombre/tarea; no se asigna popularidad ficticia a reglas. |
| [06. Ley de similitud](../../skills/ux-29-principios/references/evidencia.md#p06) | Aplicado | Foco y aspecto consistentemente distinguibles; volver, filtrar, seleccionar y reiniciar no se confunden. |
| [07. Divulgación progresiva](../../skills/ux-29-principios/references/evidencia.md#p07) | Aplicado | Índice desplegable en móvil, búsqueda y filtro; el caso seleccionado mantiene título. |
| [08. Efecto de estética y usabilidad](../../skills/ux-29-principios/references/evidencia.md#p08) | Parcial | Jerarquía, contraste, texto ajustado y cinco anchos probados. Estética percibida requiere usuarios. |
| [09. Efecto de posición serial](../../skills/ux-29-principios/references/evidencia.md#p09) | Aplicado | Primero propósito y selección, al final comprobación y navegación siguiente/anterior. |
| [10. Reconocer en vez de recordar](../../skills/ux-29-principios/references/evidencia.md#p10) | Aplicado | Nombres completos, números, vocabulario de tareas y búsqueda tolerante a diacríticos. |
| [11. Ley de Parkinson](../../skills/ux-29-principios/references/evidencia.md#p11) | Aplicado | Alcance fijo de 29, cada caso tiene un resultado observable y se reinicia sin presión temporal. |
| [12. Ley de región común](../../skills/ux-29-principios/references/evidencia.md#p12) | Aplicado | Cada escena separa Antes/Después, controles y su nota en regiones visuales. |
| [13. Efecto por defecto](../../skills/ux-29-principios/references/evidencia.md#p13) | Aplicado | Primera regla y todos los filtros visibles por defecto; no registra preferencias fuera de la página. |
| [14. Paradoja del usuario activo](../../skills/ux-29-principios/references/evidencia.md#p14) | Aplicado | El primer ejemplo se utiliza sin tutorial obligatorio; la instrucción es contextual. |
| [15. Conexión uniforme](../../skills/ux-29-principios/references/evidencia.md#p15) | Aplicado | Cada título, escena, nota y comprobación se asocia al mismo artículo e identificador. |
| [16. Navaja de Ockham](../../skills/ux-29-principios/references/evidencia.md#p16) | Aplicado | No exige backend, cuenta, formulario externo ni instalación para probar las escenas. |
| [17. Ley de Prägnanz](../../skills/ux-29-principios/references/evidencia.md#p17) | Aplicado | Cuatro variantes de composición y trece contextos visuales; títulos y jerarquía consistentes. |
| [18. Efecto von Restorff](../../skills/ux-29-principios/references/evidencia.md#p18) | Aplicado | La regla activa se marca con nombre, resaltado y aria-current, no solo color. |
| [19. Gradiente de meta](../../skills/ux-29-principios/references/evidencia.md#p19) | Aplicado | Indicador real de posición y total 29; filtro muestra cantidad efectiva de resultados. |
| [20. Efecto Zeigarnik](../../skills/ux-29-principios/references/evidencia.md#p20) | Parcial | Se conserva el identificador en la URL, sin memoria persistente falsa; el borrador se ilustra en P20. |
| [21. Comparación de registros y totales](../../skills/ux-29-principios/references/evidencia.md#p21) | No aplica al visor | No concilia registros empresariales: el ejemplo P21 demuestra el caso. Se comprueban 29 ID únicos. |
| [22. Efecto de baja prevalencia](../../skills/ux-29-principios/references/evidencia.md#p22) | No aplica al visor | No presenta vigilancia rara ni alertas de negocio; el caso P22 muestra revisión de señales. |
| [23. Doble representación numérica](../../skills/ux-29-principios/references/evidencia.md#p23) | No aplica al visor | No solicita importes sensibles; P23 presenta referencia y entrada ficticias. |
| [24. Recuperación tras interrupciones](../../skills/ux-29-principios/references/evidencia.md#p24) | Aplicado | Hash estable por regla y navegación Back/Forward; al seleccionar, el foco llega al encabezado. |
| [25. Prevención de errores de finalización](../../skills/ux-29-principios/references/evidencia.md#p25) | Aplicado | Señala prueba observable y estado; los ejemplos de operación no confunden preparación con ejecución real. |
| [26. Prevención de errores de modo](../../skills/ux-29-principios/references/evidencia.md#p26) | Aplicado | Cada escena distingue Antes ilustrado / Después interactivo, y el visor indica simulación local. |
| [27. Estabilidad espacial](../../skills/ux-29-principios/references/evidencia.md#p27) | Aplicado | Índice visible, barra de búsqueda y navegación estables; no reordena categorías con frecuencia. |
| [28. Prevención del sesgo de automatización](../../skills/ux-29-principios/references/evidencia.md#p28) | No aplica al visor | No toma decisiones con automatización; P28 deja inspeccionar, corregir o rechazar sugerencia ficticia. |
| [29. Percepción gráfica de magnitudes](../../skills/ux-29-principios/references/evidencia.md#p29) | No aplica al visor | No usa gráficas agregadas en el contenedor; P29 permite comprobar eje común y signos. |

## Privacidad y licencia

No se incluyeron datos, código, pantallas, identificadores, rutas privadas ni activos de producción. Todas las comparaciones corresponden a HTML/CSS/JS originales y etiquetas ficticias. Se conservan la [licencia MIT](../../LICENSE) y las referencias bibliográficas del repositorio.
