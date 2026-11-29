# Clases interactivas con voz

**CIFP de Hostelería y Turismo de Cartagena · CFGM de Cocina y Gastronomía**

Páginas web interactivas con voz para ver procesos de cocina y pastelería que en clase no se aprecian bien. Pulsa, escucha y responde. Funcionan en el móvil y en el ordenador.

## Clases

| Clase | Qué vas a hacer | Módulo |
|---|---|---|
| [Laboratorio de Masas Batidas](clases/masas-batidas-laboratorio/) | Seguir a las burbujas de aire desde el batido hasta el horno y diagnosticar bizcochos fallidos (10–15 min) | Procesos básicos de pastelería y repostería |
| [Masas batidas en tres niveles](clases/masas-batidas-niveles/) | Entender cómo se forma y se estabiliza la espuma, qué pasa en el horno y superar un reto con simulador (unos 5 min) | Procesos básicos de pastelería y repostería |

Consejo: usa auriculares si estás en clase. Si prefieres no escuchar, todas las clases tienen subtítulos.

## Cómo están hechas

- La voz se genera en el ordenador de la profesora con [Piper](https://github.com/rhasspy/piper) (voz `es_AR-daniela-high`). Las clases no envían nada a servicios externos; el Laboratorio solo descarga sus tipografías de Google Fonts.
- Los guiones de cada clase están en su carpeta, dentro de `clases/`.
- Los programas que generan los audios y montan las clases están en `herramientas/`.
