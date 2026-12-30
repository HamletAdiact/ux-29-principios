# Comparar dos versiones de una tarea

Usa esta guía cuando existan datos de ambas versiones. Si solo tienes un boceto o una captura, formula la prueba y explica qué falta medir.

## Acuerda qué vas a medir

Define el resultado antes de contar acciones. Por ejemplo, encontrar la reserva del viernes de la cuenta actual, poder abrirla y regresar a la lista filtrada. Escribir un nombre en el buscador es solo una parte de esa tarea.

- Empieza y termina en los mismos puntos. Conserva el perfil, los datos iniciales, el dispositivo, la forma de entrada y las condiciones de carga. Si comparas dos anchos o dos perfiles, registra un par por cada contexto.
- Elige una unidad consistente. Puedes contar una escritura continua como una acción y cada elección como otra. Declara cómo tratas desplazamientos, atajos y reintentos. Un valor sin medir se omite.
- Establece condiciones que deban cumplirse en la versión revisada. Comprueba el resultado, los permisos y las opciones de corrección que afecte el cambio. Registra la evidencia por separado. El programa solo evalúa los datos que le entregas.
- Si una tarea antes imposible ahora se completa, informa de ese logro. Comparar cuánto tardó un abandono con cuánto tardó el éxito induciría a error.
- Identifica la procedencia de las cifras. Las mediciones realizadas por un navegador automatizado describen esa ejecución. Para afirmar que las personas trabajan más rápido se necesita evidencia de uso.

### Resultado y condiciones

`completada` registra si se consiguió el resultado operativo definido al inicio. Si se cambió la fecha de la reserva elegida pero se omitió la revisión obligatoria del precio, la tarea se completó y el control falló. Si se modificó otra reserva, la tarea quedó incompleta. Si ni siquiera se sabe cuál se modificó, deja el caso fuera del cálculo hasta verificarlo. No deduzcas un resultado por el número de pasos.

Cada control corresponde a un par y una forma de uso. Verificar permisos con teclado no acredita por sí solo el comportamiento de otro recorrido. Usa `pendiente` cuando solo hayas observado una parte de la condición.

## Ejecuta el ejemplo

Desde la carpeta que contiene `SKILL.md`, usa Python 3.9 o posterior. En Windows puedes sustituir `python3` por `py -3` o `python` si ese comando ejecuta Python 3.

```sh
python3 scripts/comparar.py assets/ejemplo.json
python3 scripts/comparar.py assets/contraejemplo.json
```

El [ejemplo](../assets/ejemplo.json) usa datos ficticios. El mismo resultado requiere cinco acciones en vez de ocho. Hay tres acciones menos, una variación del −37,5 %. No hay base para calcular el cambio porcentual de errores porque el valor inicial es cero.

En el [contraejemplo](../assets/contraejemplo.json), pasar de seis acciones a tres impide revisar el cambio de precio. Recupera la revisión del precio y comprueba la confirmación antes de valorar el ahorro. El código de salida 1 es intencionado.

## Registra tus observaciones

Copia el ejemplo a un archivo de trabajo propio. Usa etiquetas breves sin nombres reales, direcciones, credenciales ni datos de clientes. El archivo debe ser una lista JSON en UTF-8. Cada elemento representa una tarea en un contexto.

| Campo | Qué indicar |
| --- | --- |
| `tarea` | Resultado que se pretende conseguir, igual en ambas versiones. |
| `contexto` | Perfil, ancho o dispositivo, entrada y condiciones comunes. Identifica cada repetición si hay varias. |
| `antes` y `despues` | Objetos con `completada` como `true` o `false` y las métricas observadas. |
| `controles` | Objeto con al menos una condición concreta y su estado `cumple`, `falla` o `pendiente`. |

Los conteos opcionales son `acciones`, `entradas` (datos introducidos a mano), `retrocesos` y `errores`. Usa enteros sin signo. Para `segundos` puedes incluir hasta tres decimales. El programa admite valores de 0 a 10¹². Una entrada manual puede contar también como acción. Evita sumar las columnas entre sí.

```sh
python3 scripts/comparar.py mis-mediciones.json > comparacion.md
```

El informe usa Markdown. No mezcla perfiles, no produce una nota global y no envía datos a la red. Muestra los valores originales de cada par. Solo calcula diferencias para las métricas presentes en ambas versiones si las dos tareas terminaron y todos los controles se cumplieron.

| Salida | Interpretación |
| --- | --- |
| `0` | Todos los pares tienen al menos una medida comparable. Revisa qué aumentó y qué disminuyó. |
| `1` | Al menos un par no se puede comparar. Los demás conservan sus resultados. |
| `2` | El archivo, los argumentos o los datos son inválidos. Corrige el problema indicado antes de usar el informe. |

Si aumentan los errores mientras bajan las acciones, informa de ambas cosas. Repite el recorrido que produjo el error antes de recomendar el cambio.
