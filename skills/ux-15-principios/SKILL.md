---
name: ux-15-principios
description: Revisa, diseña o simplifica un flujo de interfaz con 15 principios de UX y pruebas de antes y después. Úsala para detectar fricción en formularios, búsquedas, tablas, navegación y confirmaciones a partir de capturas, prototipos o código. Útil cuando se pide una auditoría de usabilidad, reducir pasos o aplicar leyes de UX. Also for task-based UX reviews and redesigns.
license: MIT
---

# 15 principios de UX

Empieza por una tarea que alguien necesite terminar. Describe quién la realiza, desde qué estado parte, qué resultado espera y qué debe conservarse aunque cambie la interfaz. Responde en el idioma de la persona que hizo el encargo.

## Ajusta la intervención a la petición

- **Revisión.** Señala la pantalla, la acción y su consecuencia. Propón una corrección y una forma de comprobarla. Deja los archivos intactos.
- **Diseño.** Describe la secuencia, los estados y los textos que verá la persona. Indica qué hipótesis requieren un prototipo o una prueba con usuarios.
- **Implementación.** Observa el flujo actual antes de editar. Reutiliza el sistema de diseño del producto. Haz el cambio solicitado y repite el recorrido. Conserva permisos, cálculos, datos, confirmaciones necesarias y vías de recuperación.
- **Evidencia parcial.** Una captura permite evaluar lo visible. Marca como pendientes el foco, las acciones, la persistencia o los tiempos que no se puedan observar. Si falta un dato que impide decidir, pide solo ese dato y adelanta la parte comprobable.

Elige un caso concreto y un contraste que pueda revelar un problema, por ejemplo una persona habitual y otra que entra por primera vez, o un resultado válido y una búsqueda vacía. Prueba en un entorno autorizado con datos de ejemplo. Una revisión de interfaz por sí sola no autoriza compras, envíos, borrados ni publicaciones.

## Aplica los 15 principios

Usa cada fila como una pregunta de diagnóstico. Si una dificultad afecta a varias filas, registra el problema una sola vez y relaciona los principios que lo explican. Una pantalla puede cumplir un principio sin necesitar cambios. Si hay pruebas parciales, marca **pendiente de comprobar** e indica qué parte ya viste. Si se observa un fallo concreto, marca **requiere cambio** aun cuando falten otras comprobaciones.

| N.º y principio | Decisión de diseño | Prueba observable |
| --- | --- | --- |
| 1. Ley de Tesler | Traslada al sistema lo que puede deducir con fiabilidad. Deja visibles el resultado y la forma de corregirlo. | Cambia el dato de origen. Comprueba el recálculo y la corrección manual en un caso límite. |
| 2. Carga cognitiva | Presenta juntos los datos necesarios para decidir ahora. Evita pedir que se memoricen valores de otro paso. | Completa la decisión sin volver atrás a buscar un dato. Cuenta las consultas innecesarias. |
| 3. Ley de proximidad | Acerca la etiqueta, la ayuda y el error a su campo. Separa los mensajes de campos vecinos. | Provoca dos errores contiguos. Comprueba a qué control pertenece cada uno al reducir el ancho. |
| 4. Regla del pico y el final | Localiza el momento de mayor incertidumbre. Da una salida si falla y confirma qué ocurrió al terminar. | Simula un fallo y un reintento. Distingue espera, error y éxito, y comprueba que la acción no se duplique. |
| 5. Principio de Pareto | Prioriza las tareas frecuentes por perfil con evidencia disponible. Conserva una ruta a las infrecuentes y críticas. | Prueba una tarea habitual y otra excepcional. Si faltan datos de frecuencia, declara la prioridad como hipótesis. |
| 6. Ley de similitud | Usa el mismo aspecto y vocabulario para acciones equivalentes. Distingue las que tienen consecuencias distintas. | Compara «Guardar borrador» y «Enviar» en dos vistas, incluidos los estados de foco y desactivación. |
| 7. Divulgación progresiva | Muestra lo imprescindible y permite abrir lo avanzado. Resume las opciones activas aunque el panel esté cerrado. | Aplica un filtro avanzado, repliega el panel y localiza cómo reconocerlo y retirarlo. |
| 8. Efecto de estética y usabilidad | Cuida alineación, jerarquía, legibilidad y contraste. Contrasta la impresión de facilidad con la tarea real. | Prueba texto largo y ampliación. Comprueba que se puede leer y completar la acción sin recortes. |
| 9. Efecto de posición serial | Reserva el inicio para orientarse y el final para el siguiente paso. Respeta las secuencias con orden obligatorio. | Recorre el contenido por lectura y teclado. Comprueba qué se encuentra primero y dónde termina el foco. |
| 10. Reconocer en vez de recordar | Ofrece etiquetas, ejemplos y resultados reconocibles con el vocabulario de la persona. | Busca sin conocer el nombre interno ni un identificador. Verifica los resultados permitidos para ese perfil. |
| 11. Ley de Parkinson | Delimita el trabajo abierto con un objetivo y un final claros. Ofrece plazos editables si la tarea los necesita. | Prueba un caso corto y otro que requiera más tiempo. Permite ampliarlo o retomarlo sin presión artificial ni pérdida de datos. |
| 12. Ley de región común | Señala con un título y un contenedor qué controles comparten alcance. | Con dos grupos parecidos, cambia uno y verifica qué contenido afecta al apilarse en una pantalla estrecha. |
| 13. Efecto por defecto | Propón un valor seguro, visible y reversible. Requiere elección explícita para decisiones sensibles. | Entra con una cuenta nueva, cambia el valor y vuelve. Comprueba selección, persistencia y alcance sin aceptar nada por anticipado. |
| 14. Paradoja del usuario activo | Permite empezar con una acción útil y ayuda en contexto. Mantén un camino directo para quien ya sabe usarla. | Desde el estado vacío realiza la primera tarea sin un tutorial obligatorio. Repítela y comprueba que la ayuda no estorba. |
| 15. Conexión uniforme | Une visualmente elementos que forman una secuencia o relación, como el encabezado y la columna elegida. Conserva la asociación semántica. | Desplaza la vista o cambia su orientación. Comprueba que la relación se entiende sin depender solo del color. |

## Decide qué cambiar

Prioriza el riesgo de una acción equivocada o de perder datos, después los bloqueos y el esfuerzo repetido. Una operación poco frecuente puede merecer atención inmediata. Evita tratar el 80/20 como una medición del producto.

Cuando dos principios entren en tensión, identifica qué debe seguir siendo cierto. Por ejemplo, ocultar filtros secundarios puede despejar una pantalla y a la vez ocultar por qué faltan resultados. Deja un resumen de filtros activos junto al total y una forma de retirarlos. Prueba ambos estados.

## Verifica y entrega

1. Repite la misma tarea con el mismo perfil, datos iniciales, dispositivo y criterio de éxito. Registra solo lo observado, como entradas manuales, retrocesos, errores o tiempo medido. Distingue la simulación de la evidencia de uso real.
2. Prueba las rutas pertinentes de éxito, error, cancelación y regreso. Revisa foco, teclado y ancho reducido en interfaces web cuando sea posible. Un camino más corto con un resultado distinto requiere investigación.
3. Expón primero el obstáculo más importante. Para cada hallazgo útil, indica **evidencia → consecuencia → cambio propuesto o aplicado → prueba y resultado**. Separa lo comprobado de lo pendiente. Si se pidió cubrir los 15, identifica cada número como **cumple**, **requiere cambio**, **pendiente de comprobar** o **no aplica**, con una razón breve. No inventes quince defectos ni un porcentaje de usabilidad.

Para comparar mediciones registradas, consulta [la guía de comparación](references/comparar.md). El [comparador local](scripts/comparar.py) es opcional. Para una revisión cualitativa basta con describir la evidencia y la prueba pendiente.
