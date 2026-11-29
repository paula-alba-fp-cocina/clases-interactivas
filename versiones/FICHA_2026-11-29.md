# Ficha · Clases interactivas con voz

Fuente de verdad del proyecto: piezas, rutas, enlaces, voz y publicación. Claude la consulta antes de dar un enlace o un comando y la actualiza al final de cada chat con cambios.

## Origen de la idea

| Recurso | Enlace | Qué se tomó |
|---|---|---|
| Recurso de iamasiva.co sobre clases interactivas con Claude | https://iamasiva.co/ver-recurso.html?r=clases-interactivas-claude | Idea de partida del proyecto, indicada por Paula [VERIFICAR qué partes se tomaron] |

## Clases

| Carpeta (`clases/…`) | Qué es | Módulo | Audio | Estado | Enlace público |
|---|---|---|---|---|---|
| `masas-batidas-laboratorio/` | Laboratorio de Masas Batidas (antes «Laboratorio del bizcocho»): estaciones que siguen las burbujas de aire (batido, mezcla, horno) | Procesos básicos de pastelería y repostería | MP3 sueltos en `audio/`, guion en `guiones.txt` (`id|texto`), velocidad 1.22 | publicada | https://paula-alba-fp-cocina.github.io/clases-interactivas/clases/masas-batidas-laboratorio/ |
| `masas-batidas-niveles/` | Clase de 3 niveles: espuma, horno y un reto con simulador; 10 preguntas con pistas animadas (unos 5 min) | Procesos básicos de pastelería y repostería | 86 MP3 dentro del `index.html`, guion en `guion.md`, velocidad 1.22 | publicada | https://paula-alba-fp-cocina.github.io/clases-interactivas/clases/masas-batidas-niveles/ |

Estados: borrador · revisada · publicada.

## Piezas

| Pieza | Dónde | Para qué |
|---|---|---|
| Carpeta del proyecto | Drive: `Mi unidad/[4] 🤖 INTELIGENCIA ARTIFICIAL〚GoogleDrive〛/🤖 [PROJECTS]/🤖[project]Clases Interactivas con voz en Claude Code[CLAUDE-CODE]/` | Todo el proyecto |
| `CLAUDE.md` | Raíz | Instrucciones que Claude Code lee solo |
| `README.md` | Raíz | Portada pública: GitHub Pages la convierte en la página de inicio con la lista de clases. Añadir cada clase nueva |
| `clases/` | Raíz | Una carpeta por clase; es lo que ve el alumnado |
| `herramientas/` | Raíz | Programas para generar audio y montar clases (ver abajo) |
| `muestras-voz/` | Raíz | Comparativa de voces y velocidades |
| `versiones/` | Raíz | Clases, guiones e instrucciones superados, con fecha |
| `conversaciones/` | Raíz | Chats exportados: `.md` legible + `.zip` original. **No se sube a GitHub** |
| `.gitignore` | Raíz | Lo que no se sube: `conversaciones/`, `.claude/`, `prueba.mp3`, `.DS_Store` |
| `.git/` | Raíz (oculta) | Historial de Git; no tocar ni mover |
| Voz (Piper + FFmpeg) | `~/voz-clases/` (fuera de Drive) | Motor de voz y modelos en `~/voz-clases/voces/` |
| Repositorio GitHub | https://github.com/paula-alba-fp-cocina/clases-interactivas (público) | Copia pública de todo menos lo de `.gitignore` |
| Web pública | https://paula-alba-fp-cocina.github.io/clases-interactivas/ | Portada con la lista de clases; enlace para Classroom |

## Herramientas (`herramientas/`)

| Archivo | Para qué | Uso (desde la raíz del proyecto) |
|---|---|---|
| `gen_audio.py` | Genera un MP3 por frase de un `guion.md` numerado, todos a −18 LUFS | `~/voz-clases/venv/bin/python herramientas/gen_audio.py clases/<tema>/guion.md <carpeta_audio> 1.08` (último número = velocidad) |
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

## Material de base (Google Drive, solo lectura; no se sube a GitHub)

- UT 5 Procesos de elaboración de masas batidas (PDF, Proyecto ARCE): https://drive.google.com/file/d/1hlJtpU4T7Vg6uh0396MKLEQeYAWQqLZO/view
- UT 2 Masas batidas y esponjadas (.pptx, 60 MB): https://docs.google.com/presentation/d/17ob7EmzpYmgKoGl4zj1R-cTAADU64Grz/edit
- Vídeo Masas batidas o esponjadas (.mp4): https://drive.google.com/file/d/1NPQ4uYZ2pfDAxDrFofPrJhwsQrQF9wmb/view
- UT 2 Masas batidas, escaldadas y hojaldradas (PDF): https://drive.google.com/file/d/0BzkiqB-GEteFMUY4dDVQeGFRYzQ/view
- UT2 Masas batidas o esponjadas (.docx, curso 21/22): https://docs.google.com/document/d/1frGBoJtTkgPXJJEP7iWhIkruztuPplSn/edit
- Guía de Experimentos STEM para CFGM Cocina y Gastronomía (ideas): https://docs.google.com/document/d/1DVsowgvxZcd2mDu8sSbr14obn6FGU3Zw09lij4YuDQE/edit

## Cómo se publica

- Cuenta de GitHub: `paula-alba-fp-cocina` (Paula la renombró desde `pauladealba-chef`; `gh auth status` aún muestra el nombre antiguo, pero funciona).
- `gh` en `~/.local/bin/gh` (llamarlo con la ruta completa), autenticado por HTTPS.
- GitHub Pages gratis exige repositorio **público**: todo lo que se suba lo puede ver cualquiera. Lo personal queda fuera con `.gitignore`.
- Repositorio creado el 2026-11-29; Pages publica la rama `main`, carpeta raíz. Tarda 1–2 minutos en actualizarse tras cada subida.
- Autor de los cambios: `paula-alba-fp-cocina` con el correo privado de GitHub (`…@users.noreply.github.com`), configurado solo en este repositorio para que no se publique el correo del centro.
- Para subir cambios (desde la raíz): `git add -A && git commit -m "Mensaje" && git push`. Claude lo hace cuando se lo pidas.
- El repositorio está dentro de Google Drive: funciona, pero si Drive avisa de conflictos en `.git/`, decírselo a Claude antes de tocar nada.
- Cada clase queda en `https://paula-alba-fp-cocina.github.io/clases-interactivas/clases/<carpeta>/`.
- La portada es `README.md`: al añadir una clase, añadirla también a su tabla.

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
| 2026-11-29 | Título del Laboratorio en pantalla: «Laboratorio de Masas Batidas» (la voz de bienvenida y despedida aún dice «laboratorio del bizcocho») | Petición de Paula |

## Pendiente

- Aplicar la skill `marca-cifp` a `masas-batidas-niveles`.
- El Laboratorio carga sus tipografías de Google Fonts: sin internet se ve con letra del sistema.

## Lecciones aprendidas

- Los programas hechos en la carpeta temporal se pierden: guardar siempre en `herramientas/`.
- Un «:» o «/» en el nombre de una carpeta rompe los enlaces en la web: usar solo guiones.
