<div align="center">

<a id="top"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../img/hero-dark.webp">
  <img src="../img/hero-light.webp" alt="ArkenAlpha, motor de grid adaptativo para BTCUSD en MetaTrader 5: un paso de grid que sigue a la volatilidad, una sola salida para toda la cesta, el riesgo antes de la primera operación, sin DLL ni peticiones web" width="100%">
</picture>

<h3>Motor de grid adaptativo para BTCUSD en MetaTrader 5</h3>

<p>Una cesta cada vez, un paso de grid que sigue a la volatilidad, salidas virtuales y un cockpit completo en el gráfico.</p>

[English](../../README.md) &nbsp;|&nbsp; **Español** &nbsp;|&nbsp; [Português](README.pt-BR.md) &nbsp;|&nbsp; [Русский](README.ru.md) &nbsp;|&nbsp; [简体中文](README.zh-CN.md)

<br>

[![CI](https://img.shields.io/github/actions/workflow/status/hawtrey/ArkenAlpha/ci.yml?branch=main&style=flat-square&label=CI&logo=githubactions&logoColor=white)](https://github.com/hawtrey/ArkenAlpha/actions/workflows/ci.yml)
[![Version](https://img.shields.io/badge/version-3.15-2ea44f?style=flat-square)](../../CHANGELOG.md)
[![Platform](https://img.shields.io/badge/MetaTrader-5-0b5394?style=flat-square)](#get-arkenalpha)
[![Symbol](https://img.shields.io/badge/BTCUSD-M15-f7931a?style=flat-square&logo=bitcoin&logoColor=white)](#get-arkenalpha)
[![Licence](https://img.shields.io/badge/EA-licensed-555?style=flat-square)](../../EULA.md)

[![Consigue ArkenAlpha en Telegram](https://img.shields.io/badge/Consigue_ArkenAlpha-@arkenmq5-26a5e4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/arkenmq5)

<table>
<tr>
<td align="center" valign="top" width="25%"><h2>+2.216 €</h2><sub>beneficio estimado antes de swap y comisión</sub></td>
<td align="center" valign="top" width="25%"><h2>+31,0 %</h2><sub>crecimiento por cestas cerradas desde el 19 dic 2026</sub></td>
<td align="center" valign="top" width="25%"><h2>53 / 54</h2><sub>cestas cerradas en beneficio</sub></td>
<td align="center" valign="top" width="25%"><h2>99 €</h2><sub>al mes, o 399 € de por vida</sub></td>
</tr>
</table>

<sub>Prueba en tiempo real en cuenta demo, solo cestas cerradas, antes de swap y comisión, actualizada el 26 dic 2026. <a href="#forward-test">Ver la gráfica</a></sub>

**[Página web](https://hawtrey.github.io/ArkenAlpha/)** &nbsp;·&nbsp;
**[Prueba en tiempo real](#forward-test)** &nbsp;·&nbsp;
**[Conseguir ArkenAlpha](#get-arkenalpha)** &nbsp;·&nbsp;
**[El cockpit](#the-cockpit)** &nbsp;·&nbsp;
**[Lo que debes saber antes](#what-to-know-first)** &nbsp;·&nbsp;
**[Documentación](#documentation)**

</div>

<br>

| Símbolo | Cuenta | Terminal | Huella |
|:---:|:---:|:---:|:---:|
| BTCUSD, ajustado para M15 | Hedging, primero en demo | MetaTrader 5 build 5000+ | Sin DLL, sin peticiones HTTP |

> [!NOTE]
> Esta traducción puede ir por detrás del [README en inglés](../../README.md), que es la referencia.

**ArkenAlpha** es un Expert Advisor nativo en MQL5 para BTCUSD en una cuenta hedging. Gestiona una sola cesta a la vez,
ajusta la distancia entre entradas según cambia la volatilidad y controla las salidas dentro de MetaTrader 5.

Este repositorio es la casa pública del proyecto: documentación, las herramientas abiertas que corren junto al EA,
issues y discusiones. El EA se distribuye como build con licencia, ver [Conseguir ArkenAlpha](#get-arkenalpha).

## Una cesta, de la primera orden a la salida

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../img/basket-still.webp">
  <img src="../img/basket.webp" alt="Animación: una primera orden de compra, dos más cuando el precio baja un paso de grid cada vez, el punto de equilibrio que se acerca y el trailing que cierra las tres órdenes" width="100%">
</picture>

<sub>Velas reales de BTCUSD del 15 de diciembre de 2026, reproducidas con una cesta de ejemplo. El paso del grid, los lotes y el trailing son los que usa el EA. La entrada se eligió para el ejemplo, así que esto no es un resultado.</sub>

<a id="forward-test"></a>

## Prueba en tiempo real

ArkenAlpha operando BTCUSD con precios reales de mercado. Cada cesta cerrada se dibuja como crecimiento de la cuenta en porcentaje.

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../img/demo-equity.svg">
  <img src="../img/demo-equity-light.svg" alt="Prueba en tiempo real, del 19 al 26 de diciembre de 2026: 53 de 54 cestas cerradas en beneficio, +31,0 por ciento" width="100%">
</picture>
</div>

<sub>Cuenta demo, neto estimado antes de swap y comisión. Los resultados pasados no garantizan resultados futuros.</sub>

<a id="the-cockpit"></a>

## El cockpit

Pequeñas ventanas de la interfaz real, con una cesta de ejemplo y los importes ocultos.

<table>
<tr>
<td width="33%" valign="top"><img src="../img/feature/risk.webp" alt="" width="100%"><br><b>El riesgo, primero</b><br><sub>Resultado, nivel del grid y pérdida estimada en el nivel 8, por encima de todo.</sub></td>
<td width="33%" valign="top"><img src="../img/feature/basket.webp" alt="" width="100%"><br><b>La cesta abierta</b><br><sub>Punto de equilibrio, siguiente orden, trailing y objetivo, cada uno con su distancia.</sub></td>
<td width="33%" valign="top"><img src="../img/feature/exit.webp" alt="" width="100%"><br><b>La salida en el gráfico</b><br><sub>Dónde se arma el trailing, el punto de equilibrio y a qué distancia están.</sub></td>
</tr>
<tr>
<td width="33%" valign="top"><img src="../img/feature/zone.webp" alt="" width="100%"><br><b>Zonas con volumen</b><br><sub>Rangos H1 y dónde se negoció más volumen. Son visuales: ninguna entrada depende de ellas.</sub></td>
<td width="33%" valign="top"><img src="../img/feature/market.webp" alt="" width="100%"><br><b>El mercado en palabras</b><br><sub>Spread, volatilidad frente a los últimos 28 días, tendencia y niveles H4.</sub></td>
<td width="33%" valign="top"><img src="../img/feature/news.webp" alt="" width="100%"><br><b>Las noticias, antes</b><br><sub>Eventos USD de alto impacto, el tiempo que falta y cuánto suelen mover.</sub></td>
</tr>
</table>

[La pantalla completa](../img/cockpit.png) · [Sin órdenes abiertas](../img/cockpit-vertical.png) · [Cada parte explicada](DETAILS.es.md#cockpit-guide)

<a id="get-arkenalpha"></a>

## Conseguir ArkenAlpha

Cada build se compila para su dueño: solo funciona en la cuenta para la que se hizo. La licencia funciona sin conexión,
sin servidor de activación ni DLL. Para operar, MetaTrader 5 tiene que seguir abierto y conectado a tu bróker.

| Plan | Precio | Qué incluye |
|---|:---:|---|
| **Mensual** | **99 €** al mes | Un build para tu cuenta que funciona hasta la fecha final, con todas las actualizaciones publicadas en ese tiempo. Renueva para seguir. |
| **De por vida** | **399 €** pago único | Un build para tu cuenta sin fecha final, más todas las actualizaciones futuras. |

1. Escribe a [@arkenmq5](https://t.me/arkenmq5) en Telegram con el plan, tu número de cuenta de MetaTrader 5 y el nombre de su servidor, como `YourBroker-Live` (una cuenta por licencia), más la línea de aceptación de la [EULA](../../EULA.md). Sin reembolsos.
2. Paga por Wise (tarjeta, transferencia o saldo Wise, desde cualquier país) y recibes `ArkenAlpha.ex5` compilado para esa cuenta.
3. Cópialo en la carpeta `MQL5/Experts/` de tu terminal, añade **ArkenAlpha** a un gráfico BTCUSD y permite el trading algorítmico.

Ejemplo de primer mensaje:

```text
Hola, quiero ArkenAlpha, plan mensual.
Cuenta: 12345678
Bróker: <tu bróker>
I accept the ArkenAlpha EULA. I ask for delivery to start now and understand
that I lose my right of withdrawal once the build is delivered. No refunds.
```

El plan de por vida cuesta casi lo mismo que cuatro meses del mensual. Cuando un build mensual llega a su fecha final, el EA no abre cestas nuevas
y sigue gestionando la cesta abierta hasta que se cierre, así nada queda desatendido. En una cuenta para la que no se
hizo el build, el EA no arranca y lo indica en el log de Experts. Condiciones de uso: [EULA.md](../../EULA.md).

> **Requisitos:** MetaTrader 5 build 5000 o superior, una cuenta **hedging**, el símbolo `BTCUSD` (ajustado para M15) y
> el trading algorítmico activado. Los valores por defecto están pensados para BTCUSD y no hacen falta ficheros `.set`.
> Para alertas en el móvil, añade tu MetaQuotes ID en *Herramientas > Opciones > Notificaciones*.

> [!WARNING]
> **Empieza en una cuenta demo.** El grid por defecto no tiene stop loss. Un movimiento adverso sostenido puede agotar la cuenta.
> Las salidas virtuales requieren que el EA siga funcionando y recibiendo ticks. [La validación con ticks reales está pendiente](DETAILS.es.md#status-and-validation).

### Preguntas antes de comprar

<details>
<summary><b>¿Qué bróker y qué cuenta necesito?</b></summary>

Cualquier bróker de MetaTrader 5 que ofrezca `BTCUSD` en una cuenta **hedging**. El EA comprueba ambas cosas al arrancar y no funciona si no se cumplen. Un spread bajo ayuda: por defecto no entra si el spread supera 50 pips.

</details>

<details>
<summary><b>¿Cuánto capital necesito?</b></summary>

No hay un mínimo fijo, porque depende del lote mínimo de tu bróker. Pon `Lot mode` en *Risk based* y el cockpit muestra `Est. loss, L8 + 1 step`, la exposición real, antes de la primera operación. Empieza en una cuenta demo.

</details>

<details>
<summary><b>¿Necesito un VPS?</b></summary>

Para operar en real, sí. Las salidas son virtuales, así que el terminal tiene que seguir encendido y conectado. Sirve un VPS cerca del servidor de tu bróker o el hosting virtual integrado de MetaTrader.

</details>

<details>
<summary><b>¿Necesita internet o un servidor de activación?</b></summary>

No. La licencia va compilada dentro de tu build. El EA no hace peticiones web ni carga DLL.

</details>

<details>
<summary><b>¿Qué pasa cuando termina una licencia mensual?</b></summary>

El EA deja de abrir cestas nuevas y sigue gestionando la cesta abierta hasta que se cierra. El cockpit muestra la fecha final y se pone en ámbar los últimos siete días. Renueva y recibes un build nuevo.

</details>

<details>
<summary><b>¿Puedo cambiar de cuenta o de bróker?</b></summary>

Sí. Escribe a [@arkenmq5](https://t.me/arkenmq5) con el número de la cuenta nueva y recibes un build para ella. Un build nunca funciona en dos cuentas.

</details>

<details>
<summary><b>¿Puedo compartir o revender mi copia?</b></summary>

No. Cada build está bloqueado a una cuenta y la [EULA](../../EULA.md) prohíbe copiarlo, compartirlo y revenderlo.

</details>

<details>
<summary><b>¿Cómo llegan las actualizaciones?</b></summary>

Cada versión nueva te llega por Telegram, en privado, como un build para tu cuenta. El plan mensual incluye las que salgan durante el periodo pagado y el de por vida, todas las futuras. Mira el [changelog](../../CHANGELOG.md).

</details>

<details>
<summary><b>¿Hay reembolso?</b></summary>

No. Cada build se compila para tu cuenta y se entrega en el momento, así que todas las ventas son finales. Antes de pagar envías la línea de aceptación de la [EULA](../../EULA.md), que lo incluye. Prueba antes en demo y en el Strategy Tester.

</details>

<details>
<summary><b>¿Puedo hacer backtest antes?</b></summary>

Sí. El Strategy Tester siempre está permitido, en cualquier cuenta y sin fecha final.

</details>

## Funciones

| Área | Detalle |
|---|---|
| Entradas | Tres familias de señales, un orden de prioridad, con la media de cuatro horas y los imbalances recientes de H1 para elegir el lado |
| Salidas | Trailing virtual que crece solo, hasta la mitad más, cuando el mercado está más agitado de lo normal |
| Perfiles | Custom, Conservative, Aggressive, y un **lote según riesgo** que calcula el lote inicial a partir del balance. El cockpit muestra `Est. loss, L8 + 1 step` |
| Alertas | Notificaciones push al móvil: cesta abierta y cerrada, drawdown 5 y 10 %, noticias USD en 15 minutos |
| Validación | Cada input se comprueba al inicio con un mensaje que nombra el input, el rango permitido y el valor recibido |
| Seguridad | Comprobación de hedging y BTCUSD, filtros de spread, sesión y lateral, objetivos diario y flotante y stop de equity opcionales |
| Huella | Sin peticiones HTTP ni DLL. El EA escribe la instantánea `gp_status.json` y el diario `gp_journal.sqlite` |

<a id="what-to-know-first"></a>

## Lo que debes saber antes

- **El grid por defecto no tiene stop loss.** Un movimiento sostenido en contra de la cesta puede vaciar la cuenta.
- **Las entradas no tienen ventaja demostrada** frente a entradas aleatorias en simulación. El resultado y el riesgo los decide el grid.
- **Nunca se ha validado en el Strategy Tester con ticks reales.** La prueba en tiempo real de arriba es una cuenta demo y cubre pocos días.

El cockpit muestra el riesgo antes de la primera operación. [Qué se ha medido y qué no](DETAILS.es.md#status-and-validation).

<a id="documentation"></a>

## Documentación

| Página | Qué encontrarás |
|---|---|
| [Primeros pasos (en inglés)](../getting-started.md) | Instalación, primeras comprobaciones, tamaño y avisos al móvil |
| [Solución de problemas (en inglés)](../troubleshooting.md) | Qué significa cada mensaje y qué hacer |
| [Cómo funciona](DETAILS.es.md#how-it-works) | Señales, estructura, grid y salidas |
| [Estado y validación](DETAILS.es.md#status-and-validation) | Pruebas realizadas y sus límites |
| [Configuración](DETAILS.es.md#configuration) | Perfiles, lote según riesgo y posiciones que gestiona el EA |
| [Herramientas abiertas](DETAILS.es.md#open-tools) | Informe de operaciones, notificador de Telegram, datos de mercado y más |
| [Hoja de ruta](DETAILS.es.md#roadmap) | Próximos trabajos |
| [Todos los inputs (en inglés)](../reference/inputs.md) | Cada input, su valor por defecto y lo que hace |

## Comunidad

[Discusiones](https://github.com/hawtrey/ArkenAlpha/discussions) · [Soporte](../../.github/SUPPORT.md) ·
[Código de conducta](../../.github/CODE_OF_CONDUCT.md) · [Contribuir](../../.github/CONTRIBUTING.md) · Telegram [@arkenmq5](https://t.me/arkenmq5)

## Licencia

Las herramientas, tests y documentación de este repositorio tienen [licencia MIT](../../LICENSE).
El EA ArkenAlpha es propietario y se licencia por cliente según el [EULA](../../EULA.md).

<div align="center">

<sub>Operar productos apalancados conlleva un alto riesgo de pérdida. Los resultados simulados no garantizan resultados futuros.</sub>

<br>

**[Volver arriba](#top)**

</div>
