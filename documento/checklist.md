# Checklist para cerrar el informe

Para Benjamín y Ezequiel. Revisión del 28 de diciembre de 2026, a partir del informe completo y los repositorios `alpr-edge-node`, `alpr-admin-panel` y `alpr-documentacion`.

Este archivo es interno: no se compila con la tesis ni se entrega.

**Prioridad:** 🔴 bloquea la entrega · 🟡 importante · ⚪ menor

---

## 1. Lo que necesitamos de ustedes

### Datos y mediciones

- [ ] 🔴 **Fotos o videos con la patente real anotada.** Idealmente 100 o más, con distintos formatos y de día, tarde y noche. Sirven para medir la precisión del OCR, el mayor vacío del informe. Basta una carpeta con las fotos y un CSV `archivo,patente,formato,luz`.
- [ ] 🔴 **Cantidad de imágenes del dataset** (entrenamiento, validación y prueba). No está en ningún repositorio; solo se sabe que la prueba tiene 75. Cualquiera de estas dos sirve:
  - [ ] `data/datasets/patentes/summary.json`, si quedó en el equipo donde se entrenó en octubre o en un respaldo. No apareció en Escritorio, Documentos ni Descargas de este PC.
  - [ ] Volver a ejecutar `training/prepare_dataset.py` con la clave de Roboflow. No hace falta reentrenar.
- [ ] 🟡 **Carpeta `data/runs/` del entrenamiento** (matriz de confusión, curva precisión-recall). Si se perdió, se regenera evaluando el modelo sobre el conjunto de prueba. Las curvas de las 100 épocas ya están: se recuperaron del archivo `.pt`.
- [ ] 🟡 **Origen de los 32 recortes** con que se comparó PaddleOCR y EasyOCR (31 contra 16 aciertos): de dónde salieron y quién verificó las lecturas.

### Capturas para el informe

- [ ] 🔴 Panel administrativo: lista de funcionarios, ficha, registro de funcionario y de vehículo.
- [ ] 🔴 Dashboard del nodo: acceso autorizado, acceso denegado y alerta de patente no legible.
- [ ] 🟡 Usar patentes y nombres ficticios o con permiso. Las dos capturas de `alpr-edge-node-main/data/capturas` muestran la cara de una persona y una patente sacada de internet: conviene repetirlas.

### Decisiones y textos personales

- [ ] 🔴 Agradecimientos: hoy dice "Agradezco a...".
- [ ] 🟡 Dedicatoria: confirmar si queda "A mi familia, por su apoyo incondicional...".
- [ ] 🔴 Confirmar los mínimos de aceptación de la sección 2 (vienen de `cronograma-implementacion.md`).
- [ ] 🔴 Confirmar dónde está desplegado el panel. El informe dice Render y el repositorio está preparado para Coolify.
- [ ] 🟡 Pedir la rúbrica de Trabajo de Título II. En el repositorio solo está la de Título I.
- [ ] 🟡 Si las notas de ese archivo son las suyas, reforzar lo más bajo: introducción, fundamentación y coherencia (3 cada una).
- [ ] 🟡 Confirmar con el profesor la fecha de entrega. El cronograma decía 18 de diciembre de 2026.

---

## 2. Resultados que ya existen

El informe no define un mínimo de precisión. Los mínimos están en `alpr-documentacion/planning/cronograma-implementacion.md`, con fecha de agosto, antes de entrenar.

- [ ] 🔴 Agregar los mínimos y objetivos al capítulo 4.
- [ ] 🔴 Llevar esta tabla al capítulo de resultados.

| Métrica | Mínimo | Objetivo | Obtenido | Resultado |
|---|---|---|---|---|
| mAP@0.5 | 80 % | 90 % | 88,0 % | Cumple el mínimo |
| Precisión | 85 % | 92 % | 94,1 % | Cumple el objetivo |
| Recall | 80 % | 88 % | 82,8 % | Cumple el mínimo |
| F1 (calculado de las dos anteriores) | 82 % | 90 % | 88,1 % | Cumple el mínimo |
| mAP@0.5:0.95 | No definido | No definido | 68,9 % | Solo informar |
| Latencia de detección | 40 ms | 30 ms | 25 ms | Cumple el objetivo |
| Latencia de OCR | 50 ms | 40 ms | 16 ms | Cumple el objetivo |
| Detección + OCR | 100 ms | 80 ms | 42 ms | Cumple el objetivo |
| Patentes bien leídas | 85 % | 90 % | 31 de 32 | Muestra muy chica |
| Cuadros por segundo (webcam) | 10 | 14 | 16,1 | Cumple, con reserva |

**Reserva sobre los FPS.** Salen de `data/logs/pipeline.log`: unos 40 minutos con webcam y 38.640 cuadros. Solo 11 tenían patente, así que casi no incluyen el costo del OCR. La cámara entregó 16,7 FPS en promedio. En esa sesión la detección promedió 30,3 ms, más que los 25 ms de la tabla.

Datos del entrenamiento: YOLOv12s, 100 épocas, imágenes de 640 px, lotes de 16, 11,5 horas en una Quadro P5200. En validación: mAP@0.5 de 90,5 %, precisión de 96,8 % y recall de 87,4 %.

---

## 3. Lo que el informe promete medir y falta

- [ ] 🔴 **Precisión del OCR por carácter y por patente completa.** El 37,6 % y el 11,9 % del README son cuadros con lectura válida, no aciertos: no usarlos como precisión.
- [ ] 🟡 Resultados por formato de patente (1985, 2007 y nuevo).
- [ ] 🟡 Resultados por iluminación (día, tarde y noche).
- [ ] 🟡 Tasa de falsos positivos, con el umbral de 0,6 que usa el sistema.
- [ ] 🟡 FPS con patentes a la vista, para incluir el OCR.
- [ ] 🟡 Latencia total, desde la captura del cuadro hasta la decisión. Los 42 ms solo suman detección y OCR.
- [ ] 🟡 Tiempo de respuesta de la API. El capítulo 4 lo pide para la sincronización, que no está construida. Se puede medir en los servicios de funcionarios y vehículos, y ajustar el texto.

---

## 4. Incongruencias entre el informe y el sistema

- [ ] 🔴 **Motor de OCR.** El informe dice EasyOCR y el sistema usa PaddleOCR. Corregir en los capítulos 2, 3 y 4, y presentar el cambio como resultado: el capítulo 3 prometía la comparación.
- [ ] 🔴 **Aporte en hardware de borde.** Las conclusiones dicen que el proyecto ejecuta el despliegue en borde que otros autores dejaron pendiente. Se probó en un PC con Quadro P5200, no en una Jetson.
- [ ] 🔴 **"Cinco formatos definitivos" (objetivo 3).** Son tres. En el anteproyecto los otros dos eran de motos, que se excluyeron. Consultar con el profesor antes de cambiar un objetivo.
- [ ] 🟡 **Objetivo 4, "plataforma web unificada".** Son dos aplicaciones: el panel y el dashboard del nodo.
- [ ] 🟡 **TensorRT (capítulo 3).** Se describe como parte del sistema, pero el modelo corre en PyTorch. Dejarlo como recomendación para la Jetson.
- [ ] 🟡 **Filtros de mejora de imagen (capítulo 3).** No están en el código: el preprocesamiento se quitó en octubre.
- [ ] 🟡 **Consulta a SQLite.** El nodo compara contra una copia en memoria que se actualiza cada 5 segundos desde SQLite.
- [ ] 🟡 **Seguimiento y votación temporal (marco teórico).** El sistema no los usa: evita repetidos ignorando la misma patente por 10 segundos. Explicar por qué.
- [ ] 🟡 **Modelo de datos.** Falta Departamento y las aperturas manuales.
- [ ] 🟡 **Jetson Nano u Orin Nano.** El marco teórico justifica la primera (128 núcleos) y el capítulo 3 elige la segunda.
- [ ] 🟡 **YOLOv8 en la sección 1.7.** Es el modelo del anteproyecto; el proyecto usa YOLOv12s.
- [ ] ⚪ **Vida útil de los equipos (capítulo 5).** El texto dice "6 y 9 años" y la tabla usa 6, 7 y 10. El VAN y la TIR se recalcularon y están correctos.

---

## 5. Secciones por escribir o corregir

- [ ] 🔴 **Capítulo de resultados (nuevo):** dataset, entrenamiento, métricas, comparación de OCR, latencia, FPS, pruebas automáticas (58) y las 16 fallas corregidas de `FALLAS.md`.
- [ ] 🔴 **Conclusiones:** rehacerlas por objetivo y con cifras. Hoy dejan el entrenamiento como trabajo futuro.
- [ ] 🔴 **Resumen y abstract:** hablan de "esta primera etapa". Agregar los resultados.
- [ ] 🔴 **Capítulos 2, 3 y 4:** pasar de futuro a pasado y quitar "Trabajo de Título I" y "II".
- [ ] 🔴 **Anexo A, manual de instalación:** es texto de plantilla. Sale de los README.
- [ ] 🟡 **Introducción:** la norma pide resumir cómo se lograron los objetivos, sin dar resultados. Actualizar también la estructura del documento.
- [ ] 🟡 **Introducción del marco teórico:** está marcada como pendiente en el archivo.
- [ ] 🟡 **Ley 21.719 de datos personales:** el informe solo cita la 19.628. Confirmar que la nueva rige desde el 1 de diciembre de 2026 y agregarla.
- [ ] 🟡 **Licencia de los datasets:** los tres son CC BY 4.0 y hay que citar a sus autores.
- [ ] ⚪ **Figuras:** la norma pide recuadro y fuente. Las revisadas no indican la fuente.
- [ ] ⚪ **Glosario:** agregar PaddleOCR, recall, precisión, F1 y Docker.

### Observaciones del profesor (10 de agosto)

- [ ] 🔴 Mostrar los prototipos en el documento.
- [ ] 🔴 Explicar cómo se entrenó, con cuántas patentes y con qué medidas de éxito.
- [ ] 🔴 Agregar el caso "patente no legible": a los 3 segundos avisa al operador, que registra la apertura manual. Ya funciona en el nodo.
- [ ] 🟡 Declarar que el sistema no controla los cupos del estacionamiento.
- [ ] 🟡 Explicar cómo se adapta a otros estacionamientos.

---

## 6. Cuidados al redactar y en la defensa

- [ ] 🔴 **No afirmar como logrado lo que no existe.** Faltan el inicio de sesión del panel, el historial de accesos, las métricas del panel y la sincronización con el nodo. Presentarlos como diseño de la arquitectura o trabajo futuro.
- [ ] 🔴 **Aclarar qué son los "datos reales".** La prueba usa 75 fotos de patentes chilenas de datasets públicos, no del campus. `prueba_real.mp4` se armó con esas fotos.
- [ ] 🟡 **El botón "Abrir portón" solo registra la apertura.** Coincide con el alcance: el portón es una simulación.

---

## 7. Código y repositorios

- [ ] 🔴 **Unir `feat/nodo-borde-final` a `main` en `alpr-edge-node`.** La versión final está en GitHub, pero `main` sigue en la del 5 de octubre: quien descargue el repositorio verá la antigua.
- [ ] 🟡 **Usar `Desktop\alpr-edge-node` como carpeta de trabajo.** Es la final y coincide con la copia de Descargas.
- [ ] ⚪ **`Desktop\alpr-edge-node-main` es una versión anterior.** Su código está en Git (commit `849d5cb`), salvo un `preview.py` antiguo que guarda capturas con la tecla S. Antes de borrarla, rescatar lo que sirva de `data/`.
- [ ] 🟡 **`Desktop\alpr-admin-panel` está en `main` y no tiene backend.** Para probar el panel, usar la rama `develop`.
- [ ] 🟡 **Formato de patente distinto entre repositorios.** El panel guarda el guion (`ABCD-12`) y el nodo compara sin guion (`ABCD12`). La sincronización tendrá que convertirlo.

---

## Orden sugerido

1. Juntar lo de la sección 1, sobre todo las fotos anotadas y la cantidad de imágenes.
2. Escribir el capítulo de resultados con lo que ya existe.
3. Corregir las incongruencias de la sección 4.
4. Hacer las mediciones que faltan.
5. Cerrar conclusiones, resumen y abstract, cuando los números sean definitivos.
