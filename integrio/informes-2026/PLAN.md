# Informes de aprendizaje 2026 (Integrio)

Informe personalizado por niño, estilo Reggio Emilia, A4 vertical para imprimir.

## Estado
- `generar.py` arma dos formatos de 4 páginas a partir de `datos/ninos.json` (textos) y `datos/fotos.json` (fotos y descripciones por niño).
  - **Formato A, documentación:** portada con foto en arco, carta a la familia y recorrido, "Sus cien lenguajes" (4 experiencias con lo que fortalecen), logros, sugerencia para casa, mensaje y espacio para que la familia escriba.
  - **Formato B, historia de aprendizaje:** portada terracota con foto circular, "Así vivió este año", "Historias para contar" (una historia principal y tres secundarias), logros numerados, "En casa pueden…", mensaje y espacio para la familia.
  - **Formato C, periódico:** una hoja A4 por los dos lados, para entregar enrollada y atada con cuerda. Portada con nombre a modo de cabecera de diario, mosaico de fotos, titular y recorrido en dos columnas; atrás, "Sus cien lenguajes", logros, "En casa", carta al niño y espacio para la familia. Incluye una hoja de etiquetas (4 por A4) para atar el rollo. Código en `formato_c.py`.
- `render.js` genera los PNG por página y el PDF A4: `node render.js renzo-A renzo-B`.
- Ejemplo hecho: Renzo, en los dos formatos.
- `datos/` y `fotos/` no se suben al repositorio (datos y fotos de menores).

## Falta
1. Que la familia Integrio elija formato A o B.
2. Buscar fotos de este año por niño en el iPhone y en WhatsApp ("Team Integrio"), de preferencia que no estén en los portafolios del segundo bimestre. Guardarlas en `fotos/<id>/` y describir 4 experiencias por niño en `datos/fotos.json`, más una foto de portada.
3. Generar los 13 informes: `python3 generar.py <id> A` (o B) y `node render.js <id>-A`.

Niños: Mariano, Alessandro, Maryanna, Adrián, Dayra, Isabella, Emilio, Álvaro, Salvador, Renzo, Danna, Carlos y Guillermo. Confirmar si el Emilio del aula de 1 año también lleva informe.
