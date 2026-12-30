---
name: ux-15-principios
description: Revisa, diseña o simplifica un flujo de interfaz con 29 principios de UX, fuentes bibliográficas y pruebas de antes y después. Úsala para detectar fricción en formularios, búsquedas, tablas, navegación y confirmaciones a partir de capturas, prototipos o código. Útil cuando se pide una auditoría de usabilidad, reducir pasos o aplicar leyes de UX. Also for task-based UX reviews and redesigns.
license: MIT
---

# 29 principios de UX

Empieza por una tarea que alguien necesite terminar. Describe quién la realiza, desde qué estado parte, qué resultado espera y qué debe conservarse aunque cambie la interfaz. Responde en el idioma de la persona que hizo el encargo.

## Ajusta la intervención a la petición

- **Revisión.** Señala la pantalla, la acción y su consecuencia. Propón una corrección y una forma de comprobarla. Deja los archivos intactos.
- **Diseño.** Describe la secuencia, los estados y los textos que verá la persona. Indica qué hipótesis requieren un prototipo o una prueba con usuarios.
- **Implementación.** Observa el flujo actual antes de editar. Reutiliza el sistema de diseño del producto. Haz el cambio solicitado y repite el recorrido. Conserva permisos, cálculos, datos, confirmaciones necesarias y vías de recuperación.
- **Evidencia parcial.** Una captura permite evaluar lo visible. Marca como pendientes el foco, las acciones, la persistencia o los tiempos que no se puedan observar. Si falta un dato que impide decidir, pide solo ese dato y adelanta la parte comprobable.

Elige un caso concreto y un contraste que pueda revelar un problema, por ejemplo una persona habitual y otra que entra por primera vez, o un resultado válido y una búsqueda vacía. Prueba en un entorno autorizado con datos de ejemplo. Una revisión de interfaz por sí sola no autoriza compras, envíos, borrados ni publicaciones.

## Usa los 29 principios

Si se pide una auditoría general, una revisión completa o aplicar la lista entera, cubre los 29 y señala el alcance de cada prueba. Para una pregunta o corrección concreta, selecciona los criterios pertinentes e indica que la revisión es parcial. Relaciona los principios que expliquen el mismo hallazgo y evita contar dos veces el mismo obstáculo.

El nombre de cada principio lleva a la justificación y los límites de su aplicación. Los autores enlazan a las fuentes. Consulta [las fichas de evidencia](references/evidencia.md) antes de atribuir un efecto a un estudio. Puedes exportar [todas las referencias](references/fuentes.bib).

### Decisiones y estructura

| N.º y principio | Decisión de diseño | Prueba observable | Fuente |
| --- | --- | --- | --- |
| 1. [Ley de Tesler](references/evidencia.md#p01) | Traslada al sistema lo que puede deducir con fiabilidad. Deja visibles el resultado y la forma de corregirlo. | Cambia el dato de origen. Comprueba el recálculo y la corrección manual en un caso límite. | [Tesler, c. 1984](https://www.nomodes.com/larry-tesler-consulting/complexity-law) |
| 2. [Carga cognitiva](references/evidencia.md#p02) | Presenta juntos los datos necesarios para decidir ahora. Evita pedir que se memoricen valores de otro paso. | Completa la decisión sin volver atrás a buscar un dato. Cuenta las consultas innecesarias. | [Sweller, 1988](https://doi.org/10.1207/s15516709cog1202_4) |
| 3. [Ley de proximidad](references/evidencia.md#p03) | Acerca la etiqueta, la ayuda y el error a su campo. Separa los mensajes de campos vecinos. | Provoca dos errores contiguos. Comprueba a qué control pertenece cada uno al reducir el ancho. | [Kubovy y van den Berg, 2008](https://doi.org/10.1037/0033-295x.115.1.131) · [Wagemans et al., 2012](https://doi.org/10.1037/a0029333) |
| 4. [Regla del pico y el final](references/evidencia.md#p04) | Localiza el momento de mayor incertidumbre. Da una salida si falla y confirma qué ocurrió al terminar. | Simula un fallo y un reintento. Distingue espera, error y éxito, y comprueba que la acción no se duplique. | [Kahneman et al., 1993](https://doi.org/10.1111/j.1467-9280.1993.tb00589.x) |
| 5. [Principio de Pareto](references/evidencia.md#p05) | Prioriza las tareas frecuentes por perfil con evidencia disponible. Conserva una ruta a las infrecuentes y críticas. | Prueba una tarea habitual y otra excepcional. Si faltan datos de frecuencia, declara la prioridad como hipótesis. | [Juran, 1974](https://www.juran.com/wp-content/uploads/2021/03/The-Non-Pareto-Principle-1974.pdf) |
| 6. [Ley de similitud](references/evidencia.md#p06) | Usa el mismo aspecto y vocabulario para acciones equivalentes. Distingue las que tienen consecuencias distintas. | Compara «Guardar borrador» y «Enviar» en dos vistas, incluidos los estados de foco y desactivación. | [Wagemans et al., 2012](https://doi.org/10.1037/a0029333) · [Kubovy y van den Berg, 2008](https://doi.org/10.1037/0033-295x.115.1.131) |
| 7. [Divulgación progresiva](references/evidencia.md#p07) | Muestra lo imprescindible y permite abrir lo avanzado. Resume las opciones activas aunque el panel esté cerrado. | Aplica un filtro avanzado, repliega el panel y localiza cómo reconocerlo y retirarlo. | [Nielsen, 2006](https://www.nngroup.com/articles/progressive-disclosure/) |

### Memoria, aprendizaje y agrupación

| N.º y principio | Decisión de diseño | Prueba observable | Fuente |
| --- | --- | --- | --- |
| 8. [Efecto de estética y usabilidad](references/evidencia.md#p08) | Cuida alineación, jerarquía, legibilidad y contraste. Contrasta la impresión de facilidad con la tarea real. | Prueba texto largo y ampliación. Comprueba que se puede leer y completar la acción sin recortes. | [Tractinsky et al., 2000](https://doi.org/10.1016/s0953-5438(00)00031-x) |
| 9. [Efecto de posición serial](references/evidencia.md#p09) | Reserva el inicio para orientarse y el final para el siguiente paso. Respeta las secuencias con orden obligatorio. | Recorre el contenido por lectura y teclado. Comprueba qué se encuentra primero y dónde termina el foco. | [Murdock, 1962](https://doi.org/10.1037/h0045106) |
| 10. [Reconocer en vez de recordar](references/evidencia.md#p10) | Ofrece etiquetas, ejemplos y resultados reconocibles con el vocabulario de la persona. | Busca sin conocer el nombre interno ni un identificador. Verifica los resultados permitidos para ese perfil. | [Nielsen, 1994](https://www.nngroup.com/articles/ten-usability-heuristics/) |
| 11. [Ley de Parkinson](references/evidencia.md#p11) | Delimita el trabajo abierto con un objetivo y un final claros. Ofrece plazos editables si la tarea los necesita. | Prueba un caso corto y otro que requiera más tiempo. Permite ampliarlo o retomarlo sin presión artificial ni pérdida de datos. | [Parkinson, 1955](https://msuweb.montclair.edu/~lebelp/ParkinsonsLaw.pdf) · [Aronson y Landy, 1967](https://doi.org/10.1016/0022-1031(67)90029-7) |
| 12. [Ley de región común](references/evidencia.md#p12) | Señala con un título y un contenedor qué controles comparten alcance. | Con dos grupos parecidos, cambia uno y verifica qué contenido afecta al apilarse en una pantalla estrecha. | [Palmer, 1992](https://doi.org/10.1016/0010-0285(92)90014-s) |
| 13. [Efecto por defecto](references/evidencia.md#p13) | Propón un valor seguro, visible y reversible. Requiere elección explícita para decisiones sensibles. | Entra con una cuenta nueva, cambia el valor y vuelve. Comprueba selección, persistencia y alcance sin aceptar nada por anticipado. | [Jachimowicz et al., 2019](https://doi.org/10.1017/bpp.2018.43) |
| 14. [Paradoja del usuario activo](references/evidencia.md#p14) | Permite empezar con una acción útil y ayuda en contexto. Mantén un camino directo para quien ya sabe usarla. | Desde el estado vacío realiza la primera tarea sin un tutorial obligatorio. Repítela y comprueba que la ayuda no estorba. | [Carroll y Rosson, 1987](https://www.researchgate.net/publication/262322669_Paradox_of_the_active_user) |
| 15. [Conexión uniforme](references/evidencia.md#p15) | Une visualmente elementos que forman una secuencia o relación, como el encabezado y la columna elegida. Conserva la asociación semántica. | Desplaza la vista o cambia su orientación. Comprueba que la relación se entiende sin depender solo del color. | [Palmer y Rock, 1994](https://doi.org/10.3758/bf03200760) · [Wagemans et al., 2012](https://doi.org/10.1037/a0029333) |

### Simplicidad, énfasis y progreso

| N.º y principio | Decisión de diseño | Prueba observable | Fuente |
| --- | --- | --- | --- |
| 16. [Navaja de Ockham](references/evidencia.md#p16) | Prueba retirar el paso o control redundante más costoso. Conserva información y alternativas necesarias para decidir. | Repite un caso habitual y una excepción sin el control. Comprueba los mismos resultados, permisos y recuperación. | [Baker, 2022](https://plato.stanford.edu/archives/sum2022/entries/simplicity/) |
| 17. [Ley de Prägnanz](references/evidencia.md#p17) | Haz que se perciba primero la estructura del conjunto. Usa alineación, ritmo y jerarquía para indicar qué pertenece a cada nivel. | Prueba con contenido largo, zoom y ancho reducido. Identifica el grupo, su estado y su acción sin depender del color. | [Van Geert y Wagemans, 2024](https://doi.org/10.3758/s13423-023-02344-9) |
| 18. [Efecto von Restorff](references/evidencia.md#p18) | Reserva una diferencia de forma, texto o énfasis para el dato excepcional que cambia una decisión. | Introduce una excepción entre casos ordinarios. Comprueba detección antes de actuar, también sin color. Retira avisos si dejan de ser válidos. | [von Restorff, 1933](https://doi.org/10.1007/bf02409636) · [Hunt, 1995](https://doi.org/10.3758/bf03214414) |
| 19. [Gradiente de meta](references/evidencia.md#p19) | Muestra progreso real hacia una meta definida. Distingue pendientes, completados y bloqueados sin inventar avances. | Completa, deshaz y vuelve a abrir un paso. Verifica numerador, total y texto al cambiar el alcance o quedar sin tareas. | [Kivetz et al., 2006](https://doi.org/10.1509/jmkr.43.1.39) |
| 20. [Efecto Zeigarnik](references/evidencia.md#p20) | Haz explícito qué quedó pendiente y cómo retomarlo o descartarlo. Evita confiar en que la persona lo recordará. | Pausa y vuelve. Comprueba que se distingue lo guardado de lo pendiente. Verifica que finalizar o descartar retire el aviso. | [Zeigarnik, 1938](https://doi.org/10.1037/11496-025) · [Ghibellini y Meier, 2025](https://doi.org/10.1057/s41599-025-05000-w) |

### Comparación, errores y recuperación

| N.º y principio | Decisión de diseño | Prueba observable | Fuente |
| --- | --- | --- | --- |
| 21. [Comparación de registros y totales](references/evidencia.md#p21) | Compara conjuntos equivalentes por identificador estable y unidad. Distingue cambios individuales, altas y bajas. Explica las exclusiones. | Prueba +50 y −50, una reordenación y una clave duplicada. Detecta ambos cambios aunque el neto sea cero. Evita conclusiones si el conjunto es ambiguo. | [Niederer et al., 2018](https://doi.org/10.1109/TVCG.2017.2745298) · [Matejka y Fitzmaurice, 2017](https://doi.org/10.1145/3025453.3025912) |
| 22. [Efecto de baja prevalencia](references/evidencia.md#p22) | Ofrece revisar excepciones y explica cada señal. Mantén acceso al conjunto completo, incluidos los casos sin alerta. | Introduce un caso raro y otro legítimo parecido. Registra omisiones y falsas alarmas por separado. | [Wolfe et al., 2005](https://doi.org/10.1038/435439a) · [Wolfe y Van Wert, 2010](https://doi.org/10.1016/j.cub.2009.11.066) |
| 23. [Doble representación numérica](references/evidencia.md#p23) | Conserva las cifras y añade una comparación visual entre referencia independiente y entrada cuando el riesgo lo justifique. Mantén una alternativa textual. | Invierte dos dígitos y desplaza el decimal. Comprueba detección, correcciones y coste en tiempo. Si falta referencia, declara el límite. | [Tu et al., 2016](https://doi.org/10.1093/iwc/iwv020) |
| 24. [Recuperación tras interrupciones](references/evidencia.md#p24) | Al volver muestra el último paso confirmado, el registro y qué cambió. Confirma la vigencia antes de continuar. | Interrumpe y reordena los registros. Vuelve al mismo identificador. Si falta o cambió, advierte y evita aplicar la acción a otra fila. | [Altmann et al., 2014](https://doi.org/10.1037/a0030986) · [Guo et al., 2021](https://doi.org/10.1016/j.apergo.2021.103506) · [Hodgetts et al., 2015](https://doi.org/10.1016/j.ijhcs.2015.01.009) |
| 25. [Prevención de errores de finalización](references/evidencia.md#p25) | Indica el siguiente paso obligatorio en cuanto pueda ejecutarse. Distingue preparar, revisar y completar. | Realiza solo el objetivo aparente. Comprueba que el estado sigue pendiente y se cierra únicamente tras la confirmación correspondiente. | [Chung y Byrne, 2008](https://doi.org/10.1016/j.ijhcs.2007.09.001) |
| 26. [Prevención de errores de modo](references/evidencia.md#p26) | Haz visibles el modo, su alcance y el efecto de cada acción. Diferencia consultar, simular y registrar. | Usa teclado y vuelve atrás entre modos. Comprueba qué cambia y que una consulta no produzca escrituras de negocio. | [Sellen et al., 1992](https://doi.org/10.1207/s15327051hci0702_1) |
| 27. [Estabilidad espacial](references/evidencia.md#p27) | Mantén ubicaciones predecibles para acciones conocidas. Permite personalizar sin reordenar otros elementos durante el uso. | Repite la tarea después de buscar, actualizar o cambiar la frecuencia de uso. Verifica destino, orden de foco y posición. | [Findlater y McGrenere, 2004](https://doi.org/10.1145/985692.985704) |
| 28. [Prevención del sesgo de automatización](references/evidencia.md#p28) | Permite inspeccionar la evidencia antes de aceptar una sugerencia. Deja corregirla o rechazarla y conserva la revisión independiente cuando proceda. | Presenta una sugerencia correcta y otra plausible pero errónea. Cuenta aceptaciones indebidas y rechazos equivocados. Comprueba que ninguna se ejecuta sola. | [Buçinca et al., 2021](https://doi.org/10.1145/3449287) |
| 29. [Percepción gráfica de magnitudes](references/evidencia.md#p29) | Compara valores equivalentes en un eje común y muestra las cifras exactas. Usa una base cero para barras de magnitud y explica signos y unidades. | Prueba cero, empates, cifras cercanas, signos opuestos y valores extremos. Comprueba proporciones, lectura textual y etiquetas al cambiar de tamaño. | [Cleveland y McGill, 1984](https://doi.org/10.1080/01621459.1984.10478080) · [Heer y Bostock, 2010](https://doi.org/10.1145/1753326.1753357) |

## Decide qué cambiar

Prioriza el riesgo de una acción equivocada o de perder datos, después los bloqueos y el esfuerzo repetido. Una operación poco frecuente puede merecer atención inmediata. Evita tratar el 80/20 como una medición del producto.

Cuando dos principios entren en tensión, identifica qué debe seguir siendo cierto. Por ejemplo, ocultar filtros secundarios puede despejar una pantalla y a la vez ocultar por qué faltan resultados. Deja un resumen de filtros activos junto al total y una forma de retirarlos. Prueba ambos estados.

## Verifica y entrega

1. Repite la misma tarea con el mismo perfil, datos iniciales, dispositivo y criterio de éxito. Registra solo lo observado, como entradas manuales, retrocesos, errores o tiempo medido. Distingue la simulación de la evidencia de uso real.
2. Prueba las rutas pertinentes de éxito, error, cancelación y regreso. Revisa foco, teclado y ancho reducido en interfaces web cuando sea posible. Un camino más corto con un resultado distinto requiere investigación.
3. Expón primero el obstáculo más importante. Para cada hallazgo útil, indica **evidencia → consecuencia → cambio propuesto o aplicado → prueba y resultado**. Separa lo comprobado de lo pendiente. Si se pidió cubrir los 29, identifica cada número como **cumple**, **requiere cambio**, **pendiente de comprobar** o **no aplica**, con una razón breve. Indica **requiere cambio** si ya observaste un fallo, aunque falten otras comprobaciones. Evita inventar problemas o calcular un porcentaje de usabilidad.
4. Si se piden fuentes, identifica la obra y su alcance junto a cada principio. Separa el hallazgo publicado, la adaptación propuesta y el resultado que mediste. Una cita no sustituye la prueba del producto.
5. Si se piden imágenes, compara el mismo perfil, tarea, datos, tema, zoom y tamaño. Indica qué varía. Usa datos ficticios para material compartible, protege la información privada y distingue capturas de la aplicación, estados simulados y bocetos.

Para comparar mediciones registradas, consulta [la guía de comparación](references/comparar.md). El [comparador local](scripts/comparar.py) es opcional. Para una revisión cualitativa basta con describir la evidencia y la prueba pendiente.
