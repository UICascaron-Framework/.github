# UICascaron

Framework .NET MAUI para apps que trabajan sin red. Un contenedor nativo estable carga pantallas Blazor WebAssembly que se publican firmadas y se actualizan por OTA, sin pasar por la tienda. Lo que se hace sin red se guarda localmente y se envía cuando vuelve la conexión.

> El framework se está separando de la guía de estudio donde nació. El código y la guía se abren en [UICascaron](https://github.com/UICascaron-Framework/UICascaron) cuando termine ese corte.

## Repositorios

| Repositorio | Qué es |
|---|---|
| [UICascaron](https://github.com/UICascaron-Framework/UICascaron) | El framework: contenedor nativo, cliente del puente, motor de definiciones, herramientas de firma y publicación, y una PoC mínima |
| UICascaron.Documentacion (privado) | Expedientes, reportes de los ejemplos e indexado |

## Ejemplos

Cada ejemplo simula un producto construido con el framework. Tiene un repositorio principal, público, y uno complementario, privado. Consume el framework como paquete NuGet, con la versión fija, y sus fricciones vuelven al framework como reportes.

| Ejemplo | Estado |
|---|---|
| EncuestaMovilidadUrbana: encuesta de movilidad urbana con trabajo sin red | Por empezar |
| RelevamientoVial: relevamiento de tramos viales con foto, audio y GPS | Después de la encuesta |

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

Los repositorios públicos se publican con licencia MIT.
