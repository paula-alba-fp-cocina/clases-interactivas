# Clases interactivas con voz

Páginas web para ver procesos de cocina y pastelería que en clase no se aprecian bien. Pulsa, escucha y responde. Funcionan en el móvil y en el ordenador.

## Clases

<!-- Para añadir una clase: copia una fila de la tabla y cambia el nombre, la carpeta, la descripción y el módulo.
     En la web cada fila se convierte en una tarjeta. -->

| Clase | Qué vas a hacer | Módulo |
|---|---|---|
| [Laboratorio de Masas Batidas](clases/masas-batidas-laboratorio/) | Sigue a las burbujas de aire desde el batido hasta el horno y diagnostica bizcochos fallidos. 10–15 min. | Procesos básicos de pastelería y repostería |
| [Masas batidas en tres niveles](clases/masas-batidas-niveles/) | Descubre cómo se forma y se estabiliza la espuma, qué pasa en el horno y supera un reto con simulador. Unos 5 min. | Procesos básicos de pastelería y repostería |

Consejo: usa auriculares si estás en clase. Si prefieres no escuchar, todas las clases tienen subtítulos.

## Cómo están hechas

- La voz se genera en el ordenador de la profesora con [Piper](https://github.com/rhasspy/piper) (voz `es_AR-daniela-high`). Las clases no envían nada a servicios externos; como mucho, descargan tipografías de Google Fonts.
- Los guiones de cada clase están en su carpeta, dentro de `clases/`, y los programas que generan los audios y montan las clases, en `herramientas/`.
