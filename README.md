# 29 principios de UX con evidencia bibliográfica

**Una skill en español para revisar y mejorar interfaces con pruebas de antes y después.** Cada principio enlaza a su fuente e incluye una decisión de diseño y una prueba observable.

[Consultar los 29 principios](skills/ux-29-principios/SKILL.md) · [Guía en PDF](https://github.com/HamletAdiact/ux-29-principios/releases/latest/download/29-principios-ux-bibliografia.pdf) · [Leer la evidencia y sus límites](skills/ux-29-principios/references/evidencia.md) · [Descargar las 37 referencias en BibTeX](https://github.com/HamletAdiact/ux-29-principios/releases/latest/download/fuentes.bib) · [Licencia MIT](LICENSE)

## Explora los 29 principios de forma visual

[**Ver el índice visual completo**](ejemplos/29-principios/README.md) · [Descargar y abrir el taller interactivo](ejemplos/29-principios/index.html)

Una escena original por principio, con las versiones antes y después, una prueba funcional y sus límites. Elige la regla, filtra por categoría o busca una tarea; la galería funciona sin conexión desde el HTML descargado. Hay comparativas de escritorio para las 29 reglas y ejemplos móviles.

[![Galería de 29 reglas: presupuesto de pedido antes y después, con índice lateral.](ejemplos/29-principios/capturas/galeria.jpg)](ejemplos/29-principios/README.md)

## ¿Cómo puede cambiar el inventario si el total sigue en 300?

| Antes | Después |
| --- | --- |
| [![Dos conteos suman 300 y se debe revisar cada fila para descubrir las diferencias.](ejemplos/antes.png)](ejemplos/antes.png) | [![La tabla destaca diez cuadernos más y diez carpetas menos. Quedan dos cambios por revisar.](ejemplos/despues.png)](ejemplos/despues.png) |

En este ejemplo ficticio, diez cuadernos más y diez carpetas menos dejan intacta la suma. El rediseño muestra la variación por artículo, permite aislar las diferencias y separa el conteo del avance de la revisión. Abre [el ejemplo interactivo](ejemplos/inventario.html) en tu navegador después de descargarlo. Funciona sin conexión. Puedes alternar las versiones, revisar dos filas y deshacer una marca.

La comparación se inspira en [Niederer y colaboradores](https://doi.org/10.1109/TVCG.2017.2745298). Las barras comparten un eje central y las dos magnitudes conservan su signo y su cifra. Esta demostración permite verificar lo que hace la interfaz. Para saber si las personas cometen menos errores, hay que observarlas en una prueba.

## Qué respalda cada principio

La guía reúne los 15 principios iniciales, cinco sobre simplicidad, percepción y progreso, y nueve sobre datos, errores y recuperación. La [bibliografía comentada](skills/ux-29-principios/references/evidencia.md) distingue experimentos, revisiones, máximas profesionales y analogías. Incluye 37 obras, 30 con DOI.

| Pregunta | Dónde empezar |
| --- | --- |
| ¿Qué información necesita la persona para decidir? | [1–7 · Complejidad, agrupación y opciones](skills/ux-29-principios/references/evidencia.md#p01) |
| ¿Cómo evitar que deba memorizar instrucciones? | [8–15 · Percepción, memoria y aprendizaje](skills/ux-29-principios/references/evidencia.md#p08) |
| ¿Cómo destacar lo importante y mostrar el avance real? | [16–20 · Simplicidad, énfasis y progreso](skills/ux-29-principios/references/evidencia.md#p16) |
| ¿Cómo detectar cambios, interrupciones y decisiones equivocadas? | [21–29 · Comparación, errores y recuperación](skills/ux-29-principios/references/evidencia.md#p21) |

Un ejemplo de por qué importa el tipo de evidencia es el [principio 20](skills/ux-29-principios/references/evidencia.md#p20). El [metaanálisis de 2025](https://doi.org/10.1057/s41599-025-05000-w) halló una tendencia a retomar las tareas interrumpidas. No encontró una ventaja general de memoria para lo pendiente. La guía propone mostrar el último paso confirmado y comprobar cómo se retoma.

## Instalación

El repositorio, la carpeta y el comando usan el mismo nombre desde la versión 3.0.0, `ux-29-principios`.

Desde el proyecto donde se va a utilizar, ejecuta este comando con la [CLI de skills](https://github.com/vercel-labs/skills).

```sh
npx skills add HamletAdiact/ux-29-principios --skill ux-29-principios
```

Para instalarla solo en Codex dentro del proyecto, añade `--agent codex`. Para instalarla en los proyectos de tu cuenta, añade `--global`.

También puedes [descargar la skill en ZIP](https://github.com/HamletAdiact/ux-29-principios/releases/latest/download/ux-29-principios.zip) y extraerla en el directorio de skills de tu agente. Si clonas el repositorio, copia la carpeta [`skills/ux-29-principios`](skills/ux-29-principios) completa en el directorio de skills de tu agente. Por ejemplo, en un proyecto de Codex el archivo principal quedará en `.agents/skills/ux-29-principios/SKILL.md`.

**Si venías de la versión 1 o 2**, conserva una copia de tus cambios locales, instala la versión nueva y retira la carpeta anterior del directorio de skills para evitar duplicados. Actualiza el nombre en tus instrucciones guardadas.

La guía funciona por sí sola. El comparador opcional requiere Python 3.9 o posterior y usa únicamente la biblioteca estándar.

## Cómo usarla

En Codex, escribe `$ux-29-principios` seguido de tu petición. Adjunta una captura, comparte un prototipo o indica qué parte del código quieres trabajar.

**Revisar sin editar**

> $ux-29-principios Revisa esta captura de la lista de turnos en el móvil. Cubre los 29 principios, cita las fuentes de cada uno, indica qué puedes comprobar y prioriza los tres problemas más importantes. No edites archivos.

**Diseñar**

> $ux-29-principios Diseña el cambio de fecha de una reserva. Incluye la revisión del precio, la vuelta atrás y el caso en que el horario deja de estar disponible.

**Implementar y comprobar**

> $ux-29-principios Mejora los filtros de este catálogo sin cambiar quién puede ver cada registro. Incluye capturas con datos ficticios. Conserva los filtros activos al volver y prueba el recorrido con teclado y en una pantalla estrecha.

## Qué entrega

El agente ubica el obstáculo en una tarea concreta, explica la consecuencia y propone o aplica un cambio según tu petición. Si solicitas la revisión completa, registra los 29 principios y separa el respaldo bibliográfico de lo observado en el producto. Una captura permite analizar la distribución visual. Para verificar acciones, foco o persistencia se necesita observar el comportamiento.

| En una lista de reservas | Ejemplo de hallazgo |
| --- | --- |
| Evidencia | Al plegar los filtros desaparece la fecha elegida y la lista queda vacía. |
| Consecuencia | La persona puede interpretar que perdió sus reservas. |
| Cambio | Mostrar la fecha activa junto al total y permitir quitarla desde ahí. |
| Prueba | Filtrar por un día sin reservas, cerrar el panel, retirar la fecha con el teclado y comprobar que la lista se recupera. |

## Comparador opcional

Desde la raíz del repositorio, prueba los [datos ficticios](skills/ux-29-principios/assets/ejemplo.json).

```sh
python3 skills/ux-29-principios/scripts/comparar.py skills/ux-29-principios/assets/ejemplo.json
```

| Indicador | Antes | Después | Cambio | Variación |
| --- | ---: | ---: | ---: | ---: |
| Acciones | 8 | 5 | −3 | −37,5 % |
| Retrocesos | 2 | 0 | −2 | −100 % |
| Errores | 0 | 0 | 0 | Sin base |

El programa procesa un archivo local y genera Markdown. Distingue un cero de una medición ausente. Si la tarea se abandonó o falla un control, conserva los datos y explica por qué ese par no se puede comparar. El [contraejemplo del cambio de precio](skills/ux-29-principios/assets/contraejemplo.json) ilustra ese caso. La [guía](skills/ux-29-principios/references/comparar.md) explica el formato y los códigos de salida.

Para ejecutar las pruebas desde la raíz, usa `python3 -m unittest discover -s tests -v`. En Windows, puedes usar `py -3` en lugar de `python3`.

## English

A Spanish-language [Agent Skill](https://agentskills.io/specification) for reviewing, designing and improving a user journey. It pairs 29 UX principles with observable checks, annotated references and a BibTeX export. Ask in your preferred language. The optional offline Python tool compares matched tasks and flags missing evidence or broken safeguards before reporting differences.

## Licencia

[MIT](LICENSE) © 2026 HamletAdiact. Puedes usar, modificar y distribuir la skill, incluso con fines comerciales, conservando el aviso de autoría y la licencia.
