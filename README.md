# 15 principios de UX

**Una skill en español para revisar, diseñar y mejorar interfaces con pruebas de antes y después.**

¿De qué sirve reducir de seis a tres los pasos para cambiar una reserva si la persona deja de ver el nuevo precio antes de confirmar? Esta skill pide al agente que compruebe el resultado de la tarea, los permisos y las opciones de recuperación antes de recomendar el cambio.

[Ver los 15 principios y sus pruebas](skills/ux-15-principios/SKILL.md) · [Comparar dos recorridos](skills/ux-15-principios/references/comparar.md) · [Licencia MIT](LICENSE)

## Instalación

Desde el proyecto donde se va a utilizar, ejecuta este comando con la [CLI de skills](https://github.com/vercel-labs/skills).

```sh
npx skills add HamletAdiact/ux-15-principios --skill ux-15-principios
```

Para instalarla solo en Codex dentro del proyecto, añade `--agent codex`. Para instalarla en los proyectos de tu cuenta, añade `--global`.

También puedes descargar el repositorio y copiar la carpeta [`skills/ux-15-principios`](skills/ux-15-principios) completa en el directorio de skills de tu agente. Por ejemplo, en un proyecto de Codex el archivo principal quedará en `.agents/skills/ux-15-principios/SKILL.md`.

La guía funciona por sí sola. El comparador opcional requiere Python 3.9 o posterior y usa únicamente la biblioteca estándar.

## Cómo usarla

En Codex, escribe `$ux-15-principios` seguido de tu petición. Adjunta una captura, comparte un prototipo o indica qué parte del código quieres trabajar.

**Revisar sin editar**

> $ux-15-principios Revisa esta captura de la lista de turnos en el móvil. Cubre los 15 principios, indica qué puedes comprobar y prioriza los tres problemas más importantes. No edites archivos.

**Diseñar**

> $ux-15-principios Diseña el cambio de fecha de una reserva. Incluye la revisión del precio, la vuelta atrás y el caso en que el horario deja de estar disponible.

**Implementar y comprobar**

> $ux-15-principios Mejora los filtros de este catálogo sin cambiar quién puede ver cada registro. Conserva los filtros activos al volver y prueba el recorrido con teclado y en una pantalla estrecha.

## Qué entrega

El agente ubica el obstáculo en una tarea concreta, explica la consecuencia y propone o aplica un cambio según tu petición. Si solicitas la revisión completa, registra los 15 principios con la evidencia disponible. Una captura permite analizar la distribución visual. Para verificar acciones, foco o persistencia se necesita observar el comportamiento.

| En una lista de reservas | Ejemplo de hallazgo |
| --- | --- |
| Evidencia | Al plegar los filtros desaparece la fecha elegida y la lista queda vacía. |
| Consecuencia | La persona puede interpretar que perdió sus reservas. |
| Cambio | Mostrar la fecha activa junto al total y permitir quitarla desde ahí. |
| Prueba | Filtrar por un día sin reservas, cerrar el panel, retirar la fecha con el teclado y comprobar que la lista se recupera. |

## Comparador opcional

Desde la raíz del repositorio, prueba los [datos ficticios](skills/ux-15-principios/assets/ejemplo.json).

```sh
python3 skills/ux-15-principios/scripts/comparar.py skills/ux-15-principios/assets/ejemplo.json
```

| Indicador | Antes | Después | Cambio | Variación |
| --- | ---: | ---: | ---: | ---: |
| Acciones | 8 | 5 | −3 | −37,5 % |
| Retrocesos | 2 | 0 | −2 | −100 % |
| Errores | 0 | 0 | 0 | Sin base |

El programa procesa un archivo local y genera Markdown. Distingue un cero de una medición ausente. Si la tarea se abandonó o falla un control, conserva los datos y explica por qué ese par no se puede comparar. El [contraejemplo del cambio de precio](skills/ux-15-principios/assets/contraejemplo.json) ilustra ese caso. La [guía](skills/ux-15-principios/references/comparar.md) explica el formato y los códigos de salida.

Para ejecutar las pruebas desde la raíz, usa `python3 -m unittest discover -s tests -v`. En Windows, puedes usar `py -3` en lugar de `python3`.

## English

A Spanish-language [Agent Skill](https://agentskills.io/specification) for reviewing, designing and improving a user journey. It pairs 15 UX principles with observable checks. Ask in your preferred language. The optional offline Python tool compares matched tasks and flags missing evidence or broken safeguards before reporting differences.

## Licencia

[MIT](LICENSE) © 2026 HamletAdiact. Puedes usar, modificar y distribuir la skill, incluso con fines comerciales, conservando el aviso de autoría y la licencia.
