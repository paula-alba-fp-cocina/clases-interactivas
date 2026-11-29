# Ficha · Clases interactivas con voz

Fuente de verdad del proyecto: dónde está cada cosa, de dónde sale la idea, clases, voz y publicación. Claude la consulta antes de dar un enlace o un comando y la actualiza al final de cada chat con cambios.

## Mapa del proyecto

Todo lo relacionado con el proyecto, esté en la carpeta o fuera. Al añadir, mover o renombrar algo, se actualiza esta tabla.

| Qué es | Tipo | Dónde está / enlace | Para qué sirve |
|---|---|---|---|
| Recurso de iamasiva.co sobre clases interactivas con Claude | Origen de la idea | https://iamasiva.co/ver-recurso.html?r=clases-interactivas-claude | Idea de partida del proyecto [VERIFICAR qué partes se tomaron] |
| Web pública (portada) | Web | https://paula-alba-fp-cocina.github.io/clases-interactivas/ | Enlace único para Classroom: lista de clases en tarjetas |
| Repositorio | GitHub | https://github.com/paula-alba-fp-cocina/clases-interactivas (público) | Copia pública de todo menos lo de `.gitignore`. Etiquetas: `cifp-cartagena`, `fp-hosteleria`, `claude-code`, `cfgm-cocina`, `pasteleria`, `clase-interactiva` |
| Carpeta del proyecto | Drive | `Mi unidad/[4] 🤖 INTELIGENCIA ARTIFICIAL〚GoogleDrive〛/🤖 [PROJECTS]/🤖[project]Clases Interactivas con voz en Claude Code[CLAUDE-CODE]/` | Original de todo; desde aquí se sube a GitHub |
| `CLAUDE.md` | Archivo | Raíz | Instrucciones que Claude Code lee solo |
| `FICHA.md` | Archivo | Raíz | Esta ficha: mapa, clases, voz, publicación y cambios |
| `README.md` | Archivo | Raíz | Contenido de la portada; cada fila de su tabla es una tarjeta |
| `_layouts/default.html` | Archivo (diseño) | Raíz | Cabecera, pie y estructura de la portada y de las páginas `.md` |
| `assets/portada.css` | Archivo (diseño) | Raíz | Colores, letras y tarjetas con la identidad del CIFP |
| `assets/logo-cifp-color.png` | Imagen | Raíz | Logo del CIFP (de la skill `marca-cifp`) |
| `_config.yml` | Archivo | Raíz | Título, descripción e idioma de la web |
| `.gitignore` | Archivo | Raíz | Lo que no se sube: `conversaciones/`, `.claude/`, `prueba.mp3`, `.DS_Store` |
| `.git/` | Carpeta oculta | Raíz | Historial de Git; no tocar ni mover |
| `clases/` | Carpeta | Raíz | Una carpeta por clase (detalle en «Clases») |
| `herramientas/` | Carpeta | Raíz | Programas para generar audio y montar clases (detalle en «Herramientas») |
| `muestras-voz/` | Carpeta | Raíz | Comparativa de voces y velocidades |
| `versiones/` | Carpeta | Raíz | Clases, guiones, fichas e instrucciones superados, con fecha |
| `conversaciones/` | Carpeta (solo Drive) | Raíz | Chats exportados: `.md` legible + `.zip` original. No se sube a GitHub |
| `prueba.mp3` | Audio (solo Drive) | Raíz | Primera prueba de voz (`es_MX-claude-high`) |
| Motor de voz Piper + FFmpeg | Programa (este Mac) | `~/voz-clases/` (fuera de Drive); voces en `~/voz-clases/voces/` | Genera los audios sin servicios externos |
| `gh` (GitHub CLI) | Programa (este Mac) | `~/.local/bin/gh` | Publicar en GitHub |
| UT 5 Procesos de elaboración de masas batidas (PDF, Proyecto ARCE) | Material de base (Drive) | https://drive.google.com/file/d/1hlJtpU4T7Vg6uh0396MKLEQeYAWQqLZO/view | Contenido técnico de masas batidas |
| UT 2 Masas batidas y esponjadas (.pptx, 60 MB) | Material de base (Drive) | https://docs.google.com/presentation/d/17ob7EmzpYmgKoGl4zj1R-cTAADU64Grz/edit | Contenido técnico de masas batidas |
| Vídeo Masas batidas o esponjadas (.mp4) | Material de base (Drive) | https://drive.google.com/file/d/1NPQ4uYZ2pfDAxDrFofPrJhwsQrQF9wmb/view | Contenido técnico de masas batidas |
| UT 2 Masas batidas, escaldadas y hojaldradas (PDF) | Material de base (Drive) | https://drive.google.com/file/d/0BzkiqB-GEteFMUY4dDVQeGFRYzQ/view | Contenido técnico de masas batidas |
| UT2 Masas batidas o esponjadas (.docx, curso 21/22) | Material de base (Drive) | https://docs.google.com/document/d/1frGBoJtTkgPXJJEP7iWhIkruztuPplSn/edit | Contenido técnico de masas batidas |
| Guía de Experimentos STEM para CFGM Cocina y Gastronomía | Ideas (Drive) | https://docs.google.com/document/d/1DVsowgvxZcd2mDu8sSbr14obn6FGU3Zw09lij4YuDQE/edit | Ideas para nuevas clases |

Los enlaces de Drive solo los abre quien tenga permiso, aunque esta ficha sea pública en GitHub.

## Clases

| Carpeta (`clases/…`) | Qué es | Módulo | Audio | Estado | Enlace público |
|---|---|---|---|---|---|
| `masas-batidas-laboratorio/` | Laboratorio de Masas Batidas (antes «Laboratorio del bizcocho»): estaciones que siguen las burbujas de aire (batido, mezcla, horno) | Procesos básicos de pastelería y repostería | MP3 sueltos en `audio/`, guion en `guiones.txt` (`id|texto`), velocidad 1.22 | publicada | https://paula-alba-fp-cocina.github.io/clases-interactivas/clases/masas-batidas-laboratorio/ |
| `masas-batidas-niveles/` | Clase de 3 niveles: espuma, horno y un reto con simulador; 10 preguntas con pistas animadas (unos 5 min) | Procesos básicos de pastelería y repostería | 86 MP3 dentro del `index.html`, guion en `guion.md`, velocidad 1.22 | publicada | https://paula-alba-fp-cocina.github.io/clases-interactivas/clases/masas-batidas-niveles/ |

Estados: borrador · revisada · publicada.

## Herramientas (`herramientas/`)

| Archivo | Para qué | Uso (desde la raíz del proyecto) |
|---|---|---|
| `gen_audio.py` | Genera un MP3 por frase de un `guion.md` numerado, todos a −18 LUFS | `~/voz-clases/venv/bin/python herramientas/gen_audio.py clases/<tema>/guion.md <carpeta_audio>` (velocidad 1.22 por defecto; se puede añadir otra al final) |
| `build.py` | Monta un `index.html` único con el guion, las preguntas y los audios en base64 | `python3 herramientas/build.py clases/<tema>/guion.md herramientas/plantilla-clase.html <carpeta_audio> clases/<tema>/index.html` |
| `plantilla-clase.html` | Motor y escenas SVG de la clase de niveles (las escenas son específicas de masas batidas) | Lo usa `build.py` |
| `generar-audios.sh` | Genera los MP3 sueltos a partir de un `guiones.txt` (`id|texto`), velocidad 1.22 por defecto | `bash herramientas/generar-audios.sh clases/masas-batidas-laboratorio` |
| `shot.sh` | Capturas de prueba con Chrome sin ventana | Necesita un servidor local en el puerto 8765; ajustar rutas antes de usarlo |

Formato del guion de niveles: líneas `N. texto *[animación]*`; preguntas `**Pregunta N.** texto` seguidas de `- ✅ correcta · ❌ incorrecta · ❌ incorrecta`.

## Voz

- Voz: `es_AR-daniela-high` (femenina, acento argentino).
- Velocidad (`length-scale`): **1.22** (elegida por Paula el 2026-11-29 tras escuchar `muestras-voz/daniela-velocidad-1.22.mp3`; 1.08 le resultaba rápida).
- Volumen: todos los MP3 a −18 LUFS. Las frases muy cortas (p. ej. «¡Muy bien!») pueden necesitar +2 dB a mano.
- Pronunciación: en el texto que se envía a Piper, «Maillard» se escribe «Maiár» (el subtítulo mantiene «Maillard»).
- Frase suelta:
  ```
  echo "Tu frase aquí" | ~/voz-clases/venv/bin/piper -m ~/voz-clases/voces/es_AR-daniela-high.onnx --length-scale 1.22 -f audio.wav && ~/voz-clases/venv/bin/ffmpeg -y -loglevel error -i audio.wav audio.mp3
  ```
- Otras voces instaladas (solo si Paula lo pide): `es_MX-claude-high`, `es_ES-davefx-medium`, `es_ES-sharvard-medium`.

## Cómo se publica

- Cuenta de GitHub: `paula-alba-fp-cocina` (Paula la renombró desde `pauladealba-chef`; `gh auth status` aún muestra el nombre antiguo, pero funciona).
- `gh` en `~/.local/bin/gh` (llamarlo con la ruta completa), autenticado por HTTPS.
- GitHub Pages gratis exige repositorio **público**: todo lo que se suba lo puede ver cualquiera. Lo personal queda fuera con `.gitignore`.
- Repositorio creado el 2026-11-29; Pages publica la rama `main`, carpeta raíz. Tarda 1–2 minutos en actualizarse tras cada subida.
- Autor de los cambios: `paula-alba-fp-cocina` con el correo privado de GitHub (`…@users.noreply.github.com`), configurado solo en este repositorio para que no se publique el correo del centro.
- Para subir cambios (desde la raíz): `git add -A && git commit -m "Mensaje" && git push`. Claude lo hace cuando se lo pidas.
- El repositorio está dentro de Google Drive: funciona, pero si Drive avisa de conflictos en `.git/`, decírselo a Claude antes de tocar nada.
- Cada clase queda en `https://paula-alba-fp-cocina.github.io/clases-interactivas/clases/<carpeta>/`.
- La portada: el contenido está en `README.md` (al añadir una clase, añadir una fila a su tabla) y el diseño en `_layouts/default.html` + `assets/portada.css`. GitHub junta las dos cosas al publicar.
- El repositorio podría pasarse a privado, pero con la cuenta gratuita la web dejaría de funcionar: no cambiarlo.

## Normas de nombres

- Carpetas que van a la web (`clases/…`): minúsculas, guiones, sin espacios, tildes, «:», «/» ni emojis. Patrón: `<tema>-<tipo>` (p. ej. `masas-batidas-laboratorio`).
- Carpeta raíz del proyecto: admite emojis (no forma parte del enlace), pero cambiarle el nombre hace que Claude Code pierda el historial y la memoria de los chats anteriores.
- Conversaciones: `AAAA-MM-DD_tema.md` y `.zip`.
- Versiones: `<nombre>_AAAA-MM-DD.<ext>`.

## Instrucciones

`CLAUDE.md` reescrito el 2026-11-29 (298 palabras). Versión anterior: `versiones/CLAUDE_2026-11-28.md`.

## Registro de cambios

| Fecha | Cambio | Motivo |
|---|---|---|
| 2026-11-29 | Estructura `clases/`, `herramientas/`, `conversaciones/`, `versiones/`; FICHA y CLAUDE.md nuevos | Tener todo en un sitio y listo para GitHub |
| 2026-11-29 | `masas-batidas:Laboratorio-del-bizcocho` → `clases/masas-batidas-laboratorio`; `clase-masas-batidas` + `guion-masas-batidas.md` → `clases/masas-batidas-niveles` | El «:» rompe enlaces web y Windows |
| 2026-11-29 | Programas de la clase de niveles rescatados de una carpeta temporal a `herramientas/`; `gen_audio.py` admite velocidad | Se habrían perdido al reiniciar |
| 2026-11-29 | Repositorio: `clases-interactivas`; se sube todo menos lo de `.gitignore` | Decisión de Paula |
| 2026-11-29 | Voz a 1.22 en las dos clases (versiones anteriores en `versiones/…_2026-11-28`) | La 1.08 sonaba rápida |
| 2026-11-29 | `.claude/launch.json` a la papelera de Drive | Ya no servía |
| 2026-11-29 | `README.md` como portada; publicado en GitHub Pages | Un enlace único para Classroom |
| 2026-11-29 | Sección «Origen de la idea» y norma general en `~/.claude/CLAUDE.md`: todo proyecto lleva `FICHA.md` | Petición de Paula |
| 2026-11-29 | Título del Laboratorio: «Laboratorio de Masas Batidas», en pantalla y en los audios de bienvenida y despedida | Petición de Paula |
| 2026-11-29 | Portada con diseño CIFP: `_layouts/default.html`, `assets/portada.css`, logo y `_config.yml`; la tabla del README se ve como tarjetas | Portada más visual que se actualiza sola |
| 2026-11-29 | «Piezas», «Material de base» y «Origen de la idea» unidos en «Mapa del proyecto» (versión anterior: `versiones/FICHA_2026-11-29.md`) | Tener todo localizado en una sola tabla |
| 2026-11-29 | Pie de la web: «CIFP de Hostelería y Turismo de Cartagena · Departamento de Hostelería y Turismo · Prof.ª Paula de Alba Sabater» | Petición de Paula |
| 2026-11-29 | Etiquetas del repositorio añadidas; norma de etiquetas en `~/.claude/CLAUDE.md` | Petición de Paula |
| 2026-11-29 | Añadida «Revisión pendiente» (comparativa desde «Gestión · Skills») | Para retomarla en la próxima sesión |

## Pendiente

- Aplicar la skill `marca-cifp` a `masas-batidas-niveles`: aplazado por decisión de Paula (2026-11-29), retomar más adelante.
- El Laboratorio y la portada cargan sus tipografías de Google Fonts: sin internet se ven con letra del sistema.

## Revisión pendiente: avisar a Paula al empezar la próxima sesión

Comparativa hecha por Paula desde el proyecto «Gestión · Skills» (2026-11-29) para ver si la estructura estaba bien diseñada. Nada de esto está aplicado todavía.

**Contradicciones entre las instrucciones y lo que hay**

2. **«Que funcione sin internet»** (paso 5 de `CLAUDE.md`). El README y «Pendiente» dicen que el Laboratorio y la portada descargan tipografías de Google Fonts. Opciones: incluir las tipografías dentro de cada clase o suavizar la instrucción.
3. **«Con la skill marca-cifp»** (paso 5). `masas-batidas-niveles` está publicada sin ella. Se aplazó a propósito, pero la instrucción no recoge esa excepción.
4. **Dos formatos de guion.** El Laboratorio usa `guiones.txt` (`id|texto`) con `generar-audios.sh`; Niveles usa `guion.md` con `gen_audio.py` y `build.py`. `CLAUDE.md` solo pide «guion frase a frase», así que una clase nueva podría acabar con un tercer formato. Propuesta: fijar `guion.md` como estándar.

**Riesgo**

5. **`FICHA.md` está publicada en GitHub** (no está en `.gitignore`): deja a la vista la ruta de Drive, las rutas del Mac y los enlaces al material de base del Proyecto ARCE. Los enlaces no se abren sin permiso. Opciones: sacar esos datos a un archivo privado o asumirlo.

**Siguiente paso propuesto:** preparar las correcciones de `CLAUDE.md` para los puntos 2–4 y enseñárselas a Paula antes de aplicarlas (afectan a sus instrucciones). El punto 5 lo decide ella.

## Lecciones aprendidas

- Los programas hechos en la carpeta temporal se pierden: guardar siempre en `herramientas/`.
- Un «:» o «/» en el nombre de una carpeta rompe los enlaces en la web: usar solo guiones.
