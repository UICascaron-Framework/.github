<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/UICascaron-Framework/.github/main/profile/banner-oscuro.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/UICascaron-Framework/.github/main/profile/banner-claro.svg">
  <img alt="UICascaron: framework .NET MAUI para apps que trabajan sin red" src="https://raw.githubusercontent.com/UICascaron-Framework/.github/main/profile/banner-claro.svg" width="100%">
</picture>

UICascaron es un framework .NET MAUI para apps que tienen que seguir andando sin red. Un contenedor nativo estable carga pantallas Blazor WebAssembly. Las pantallas se publican firmadas y se actualizan por OTA, sin pasar por la tienda. Lo que se carga sin red se guarda en el teléfono y se envía cuando vuelve la conexión.

## Cómo funciona

- **El contenedor nativo cambia poco.** Se instala una vez y le da al contenido el acceso al teléfono: almacenamiento, red y, en los ejemplos que lo piden, cámara y GPS.
- **El contenido se publica aparte.** Cada versión va firmada. El teléfono la baja, verifica la firma y la activa; si la versión nueva no arranca, vuelve sola a la anterior.
- **Sin red, nada se pierde.** Lo que el usuario carga queda en una cola local y se envía cuando hay conexión, con la versión del formulario con que se tomó.

## Cómo empezar

1. Leé [«Empezá acá»](https://github.com/UICascaron-Framework/UICascaron#0-empez%C3%A1-ac%C3%A1) en el repositorio del framework: la idea en una página y un primer ejercicio que compila sin instalar nada.
2. Para verlo en un teléfono o en un emulador Android, seguí la [guía de la demo](https://github.com/UICascaron-Framework/UICascaron/blob/main/Demo/README.md). La PoC mínima hace el recorrido completo: primer arranque, formulario sin red, actualización firmada y vuelta atrás.

## Repositorios

| Repositorio | Qué es | Visibilidad |
|---|---|---|
| [UICascaron](https://github.com/UICascaron-Framework/UICascaron) | El framework: contenedor nativo, cliente del puente, motor de definiciones, herramientas de firma y publicación, y la PoC mínima | Público |
| [UICascaron.Documentacion](https://github.com/UICascaron-Framework/UICascaron.Documentacion) | Expedientes, reportes de fallas del framework, bitácoras e indexado | Público |
| [EncuestaMovilidadUrbana](https://github.com/UICascaron-Framework/EncuestaMovilidadUrbana) | Primer ejemplo: una encuesta de movilidad urbana que se toma sin conexión | Público |
| EncuestaMovilidadUrbana.Documentacion | Complementario del primer ejemplo: requisitos y bitácoras de trabajo | Privado |
| RelevamientoVial | Segundo ejemplo: relevamiento de tramos viales con foto, audio y GPS | Todavía no existe |
| [.github](https://github.com/UICascaron-Framework/.github) | Esta portada | Público |

## Ejemplos

Cada ejemplo simula un producto construido con el framework. Tiene un repositorio principal, público, y uno complementario, privado. Consume el framework como paquete NuGet, con la versión fija, y sus fricciones vuelven al framework como reportes en UICascaron.Documentacion.

| Ejemplo | Estado |
|---|---|
| [EncuestaMovilidadUrbana](https://github.com/UICascaron-Framework/EncuestaMovilidadUrbana) | Definición de requisitos, antes de escribir código |
| RelevamientoVial | Empieza después de la encuesta |

El framework todavía no publica paquetes. Mientras esté en 0.x, van a salir en GitHub Packages, y los ejemplos los van a tomar de ahí.

## Cobertura

Qué escenario ejercita cada uno. «Foco» es intención; la cobertura real la da el acta de cierre de cada ejemplo.

| Escenario o capacidad | PoC del framework | EncuestaMovilidadUrbana | RelevamientoVial |
|---|---|---|---|
| Primer arranque | foco | foco | — |
| Actualización con fallo y vuelta atrás | foco | foco | — |
| Contenido incompatible o capacidad faltante | foco | — | foco |
| Sin red: respuesta tomada con una versión cuando llega otra | — | foco | foco |
| PR y publicación | foco | — | — |
| Acción que necesita el servidor, con consulta sin red | foco | — | foco |
| Datos de referencia bajados del servidor | foco | foco | foco |
| Cámara, audio, GPS continuo y geocercas | — | — | foco |
| Mapa sin conexión | — | — | foco |
| Evidencia grande con subida reanudable | — | — | foco |
| Sesión sin conexión de varios días | — | foco | foco |

## Licencia

Los repositorios públicos se publican con licencia MIT. Ver la [licencia del framework](https://github.com/UICascaron-Framework/UICascaron/blob/main/LICENSE).
