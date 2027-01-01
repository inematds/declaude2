# Pánico en Anthropic: pierde 200 mil millones en dos días y el De-Claude

[![Pánico en Anthropic: pierde 200 mil millones en dos días y el De-Claude](guia/assets/banner-es.jpg)](https://inematds.github.io/declaude2/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

En diciembre de 2026, Anthropic, la dueña de Claude, perdió más de 200 mil millones de dólares en valor de mercado en dos días de bolsa. En la misma semana nació el De-Claude, la protesta contra un nuevo bloqueo de Claude. Nadie ha demostrado que una cosa causara la otra. Días después, encontraron una prueba escondida en la aplicación de Claude para computadora. Este kit gratuito explica el caso, busca rastro de esa prueba en tu computadora y muestra qué hacer hoy. Sirve para quienes usaron la aplicación en diciembre. Para usar la instrucción, necesitas Codex o Claude Code. Para usar el programa, Python 3.9 o más nuevo.

**No es oficial.** Es un kit de INEMA, sin relación con Anthropic ni con Sift. Se probó con carpetas de ejemplo en Linux, y **no** en Mac o Windows reales. El kit y la guía se hicieron con ayuda de Claude, que es de la propia Anthropic: comprueba el código y las fuentes.

## 📖 Guía de uso

El caso día a día, la tabla Umber Finch × Sift y las 4 acciones de hoy: **https://inematds.github.io/declaude2/guia/es/**

## Pide a tu IA que lo haga contigo

Cierra por completo la aplicación de Claude, abre Codex o Claude Code en la terminal y pega el texto de **[pedidos/confira-meu-computador.es.md](pedidos/confira-meu-computador.es.md)**. Solo lee los archivos de la propia aplicación. Lo que la IA lea pasa por la empresa que la ofrece; si no quieres eso, usa el programa de abajo o revisa la carpeta por tu cuenta, como muestra la [guía](https://inematds.github.io/declaude2/guia/es/#parte-3).

## Cuánto cuesta

Nada. La guía, el programa y el pedido son gratis, y el programa no usa IA ni internet. Si pegas el pedido en Codex o Claude Code, se usa el límite del plan que ya tienes; según la cuenta, pasar el límite puede generar un cobro extra, así que revisa las reglas en el sitio oficial de cada uno. El kit no cobra nada.

## Qué incluye el kit

Este kit sirve para que descubras si la prueba de diciembre dejó rastro en tu computadora y para saber qué hacer con la respuesta. Para eso, recibes:

| Pieza | Para qué sirve |
|---|---|
| [`confere.py`](confere.py) | busca los tres archivos de Umber Finch, los registros y la señal de Sift, y explica cada respuesta en portugués, inglés o español |
| [`pedidos/`](pedidos/) | el pedido listo para que tu IA haga una búsqueda parecida, en tres idiomas |
| [`testes/`](testes/) | 14 pruebas que comprueban las respuestas en carpetas de ejemplo y que no se haya cambiado nada |
| [`guia/`](guia/) | el caso explicado, con las fuentes |

Aquí no hay playbook. Para construir un sistema que cambia de IA cuando una se detiene, sigue el [playbook de Declaude](https://github.com/inematds/declaude/blob/main/PLAYBOOK.es.md).

## Cómo lo hace INEMA: independencia del AL3 al AL5

AL es el [nivel de autonomía](https://www.inema.club/ia/niveis-de-autonomia-da-ia): cuánto de una tarea conduce la IA. Aquí, la IA es una pieza: las reglas, las recetas y los proyectos están en archivos que Claude y Codex leen.

En **exb** ([EngineBridge](https://github.com/inematds/enginebridge)), herramienta abierta de INEMA, un archivo dice qué IA hace cada etapa. Un vigilante revisa el uso de cada suscripción cada cinco minutos. Al 90%, avisa, y avisó el 28 de diciembre de 2026. Al 98%, está programado para pasar los trabajos nuevos a la reserva, que es otra cuenta u otra IA. Hasta el 1 de enero de 2027, no se había registrado ningún cambio automático.

| Escalón | Quién hace qué | Piezas abiertas |
|---|---|---|
| AL3 | Tú y la IA construyen juntos | [Agente por peças](https://inematds.github.io/agente-por-pecas-kit/guia/es/) (Agente por piezas), [Fluxo salvo](https://inematds.github.io/fluxo-salvo/guia/es/) (Flujo guardado), [exb-kit](https://inematds.github.io/exb-kit/guia/es/) |
| AL4 | La IA hace, y tú revisas antes de que salga | [inemaccbot](https://inematds.github.io/inemaccbot/guia/es/), [Portão das 5 perguntas](https://inematds.github.io/portao-5-perguntas/guia/es/) (Portón de las 5 preguntas) |
| AL5 | Funciona sola, a la hora fijada, y te llama en la excepción | [Execução longa](https://inematds.github.io/execucao-longa/guia/es/) (Ejecución larga), [Espera sem você](https://inematds.github.io/espera-sem-voce/guia/es/) (Espera sin ti), [EngineBridge](https://inematds.github.io/enginebridge/guia/es/) |

Una tarea con dinero, contratos, salud o datos de clientes se detiene en AL4: una persona la revisa antes.

**Lo que todavía falta:** 7 de las 41 etapas registradas del 20 de noviembre al 20 de diciembre de 2026 se ejecutaron en las dos IA, el resultado todavía cambia cuando la IA cambia (si cambiaste, prueba de nuevo) y exb todavía no está conectado a todos los sistemas.

**Dónde encontrarlo:** [INEMA.CLUB](https://inema.club), abierto y gratis, es la base. [INEMA.PRO](https://inema.pro) es la suscripción, con todo el material y rutas de aprendizaje. El mapa de la estructura está en la [guía de exb-pub](https://inematds.github.io/exb-pub/guia/es/).

---

## Instalación técnica

Solo la biblioteca estándar de Python 3.9 o más nuevo. Probado en Linux con Python 3.12, el 1 de enero de 2027.

```bash
git clone https://github.com/inematds/declaude2
cd declaude2
python3 testes/teste_confere.py
python3 confere.py --lang es
```

En Windows, usa `py` en lugar de `python3`.

| Comando | Qué hace |
|---|---|
| `python3 confere.py` | busca en las carpetas de la aplicación |
| `python3 confere.py --pasta CAMINHO` | busca en la carpeta que indiques (puedes repetirlo) |
| `python3 confere.py --lang en` | responde en inglés (`es` para español) |
| `python3 confere.py --json` | responde en JSON, para que lo lea otro programa |

Salida: `0` = encontró rastro; `1` = buscó y no encontró; `2` = no se pudo comprobar.

**Dónde busca**

| Sistema | Carpeta de datos |
|---|---|
| Mac | `~/Library/Application Support/Claude` y registros en `~/Library/Logs/Claude` |
| Windows | `%LOCALAPPDATA%\Claude-Data`, `%APPDATA%\Claude` y las carpetas de la versión de la tienda |
| Linux | `~/.config/Claude` |

**Qué significa cada señal**

| Señal | Respuesta |
|---|---|
| `umber-finch.json` | la aplicación pidió permiso al servidor; por sí solo, no demuestra que la prueba se haya ejecutado |
| `umber-finch-2.json` (solo en Mac) o `[umber-finch] worker forked` en los registros | la prueba se activó |
| `umber-finch-3.json` | el servidor aceptó un informe; desde aquí no se puede saber qué contenía |
| `s-cdn.anthropic.com` (o un dominio de la propia Sift) en la caché | ahí hay una dirección relacionada con Sift; por sí sola, no confirma que hubo un envío ni muestra títulos |

**Límites.** Encontrar un archivo no demuestra que tus datos se hayan enviado, y no encontrarlo no demuestra que no pasó nada: la aplicación borra registros con el tiempo. El programa no comprueba el navegador, el celular, Claude Code en la terminal ni la verificación llamada Glistening Summit, del código del sitio web. No publiques los archivos de la aplicación: pueden contener claves y datos de tu cuenta.

## El proceso, de principio a fin

| Paso | Qué | Comando | Quién |
|---|---|---|---|
| 1 | Cerrar Claude por completo | en la propia aplicación | 🧠 tú |
| 2 | Buscar el rastro | `python3 confere.py --lang es`, o pegar el pedido en tu IA | ⚙️ programa o 🤖 IA |
| 3 | Guardar el resultado | `python3 confere.py --lang es > minha-conferencia.txt` | 🧠 tú |
| 4 | Actualizar Claude en la computadora (20.3155.2 o más nueva en el canal estable, el predeterminado) y en el celular, abrirlo de nuevo y revisar la privacidad | en la propia aplicación | 🧠 tú |
| 5 | Pasar tus instrucciones a un archivo y probarlas en otra IA | [kit Declaude](https://inematds.github.io/declaude/guia/es/) | 🧠 tú + 🤖 IA |

Para quienes modifican el kit: si cambió `confere.py` → `python3 testes/teste_confere.py`; si cambió el pedido → cámbialo en los tres idiomas y en la guía.

## Quién lo descubrió, y las fuentes

El kit se apoya en el trabajo de estas personas:

- [LiteLoaderCC](https://github.com/LiteLoaderCC/claude-risk-control-report): abrió el módulo escondido y publicó el informe técnico.
- [WildVariable](https://x.com/WildVariable01/status/2137028909870858703): hizo público el hallazgo.
- [LayoutXML (Rokas)](https://github.com/LayoutXML/Umber-Finch-check): mostró qué significa cada archivo. Su programa también busca Glistening Summit.
- [Patrick Wardle, Objective-See](https://objective-see.org/blog/blog_0x8B.html): analizó la versión de Mac.
- [David Bellamy](https://github.com/DavidBellamy/claude-sift-beacon-evidence): mostró un título de conversación que se enviaba a Sift.

Páginas oficiales de Anthropic: [la prueba contra el fraude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude), [los títulos enviados a Sift](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider) y [el bloqueo del 18 de diciembre](https://www.anthropic.com/news/expanding-safeguards-ai-research).

Licencia MIT.
