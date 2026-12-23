<div align="center">

<a id="top"></a>

<img src="../img/social-preview.png" alt="ArkenAlpha: motor de grid adaptativo para BTCUSD en MetaTrader 5" width="100%">

<h3>Motor de grid adaptativo para BTCUSD en MetaTrader 5</h3>

<p>Una cesta cada vez, un paso de grid que sigue a la volatilidad, salidas virtuales y un cockpit completo en el gráfico.</p>

[English](../../README.md) &nbsp;|&nbsp; **Español** &nbsp;|&nbsp; [Português](README.pt-BR.md) &nbsp;|&nbsp; [Русский](README.ru.md) &nbsp;|&nbsp; [简体中文](README.zh-CN.md)

<br>

[![CI](https://img.shields.io/github/actions/workflow/status/hawtrey/ArkenAlpha/ci.yml?branch=main&style=flat-square&label=CI&logo=githubactions&logoColor=white)](https://github.com/hawtrey/ArkenAlpha/actions/workflows/ci.yml)
[![Version](https://img.shields.io/badge/version-3.12-2ea44f?style=flat-square)](../../CHANGELOG.md)
[![Platform](https://img.shields.io/badge/MetaTrader-5-0b5394?style=flat-square)](#get-arkenalpha)
[![Symbol](https://img.shields.io/badge/BTCUSD-M15-f7931a?style=flat-square&logo=bitcoin&logoColor=white)](#get-arkenalpha)
[![Licence](https://img.shields.io/badge/EA-licensed-555?style=flat-square)](../../EULA.md)
[![Tools](https://img.shields.io/badge/tools-MIT-2ea44f?style=flat-square)](../../LICENSE)
[![Telegram](https://img.shields.io/badge/Telegram-@arkenmq5-26a5e4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/arkenmq5)

[![Consigue ArkenAlpha en Telegram](https://img.shields.io/badge/Consigue_ArkenAlpha-@arkenmq5-26a5e4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/arkenmq5)

<table>
<tr>
<td align="center" width="25%"><h2>+1.312 €</h2><sub>beneficio neto, cestas cerradas</sub></td>
<td align="center" width="25%"><h2>+18,3 %</h2><sub>crecimiento de la cuenta desde el 19 dic 2026</sub></td>
<td align="center" width="25%"><h2>29 / 29</h2><sub>cestas cerradas en beneficio</sub></td>
<td align="center" width="25%"><h2>99 €</h2><sub>al mes, o 399 € de por vida</sub></td>
</tr>
</table>

<sub>Prueba en tiempo real en cuenta demo, actualizada el 23 dic 2026. <a href="#forward-test">Ver la gráfica</a></sub>

**[Prueba en tiempo real](#forward-test)** &nbsp;·&nbsp;
**[Conseguir ArkenAlpha](#get-arkenalpha)** &nbsp;·&nbsp;
**[Cómo funciona](#how-it-works)** &nbsp;·&nbsp;
**[Resultados de simulación](#simulation-results)** &nbsp;·&nbsp;
**[Configuración](#configuration)** &nbsp;·&nbsp;
**[Herramientas](#open-tools)** &nbsp;·&nbsp;
**[Hoja de ruta](#roadmap)**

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

<a id="forward-test"></a>

## Prueba en tiempo real

La versión actual operando BTCUSD con precios reales de mercado. Cada cesta cerrada se dibuja como crecimiento de la cuenta en porcentaje.

<div align="center">
<img src="../img/demo-equity.svg" alt="Prueba en tiempo real, del 19 al 23 de diciembre de 2026: 29 cestas cerradas, todas en beneficio, más 18,3 por ciento" width="100%">
</div>

<sub>Cuenta demo, neto estimado antes de swap y comisión. Los resultados pasados no garantizan resultados futuros.</sub>

<a id="get-arkenalpha"></a>

## Conseguir ArkenAlpha

Cada build se compila para su dueño: solo funciona en la cuenta para la que se hizo y no necesita internet,
ni servidor de activación, ni DLL.

| Plan | Precio | Qué incluye |
|---|:---:|---|
| **Mensual** | **99 €** al mes | Un build para tu cuenta que funciona hasta la fecha final, con todas las actualizaciones publicadas en ese tiempo. Renueva para seguir. |
| **De por vida** | **399 €** pago único | Un build para tu cuenta sin fecha final, más todas las actualizaciones futuras. |

1. Escribe a [@arkenmq5](https://t.me/arkenmq5) en Telegram con el plan y tu número de cuenta de MetaTrader 5 (una cuenta por licencia), más la línea de aceptación de la [EULA](../../EULA.md). Sin reembolsos.
2. Paga por Wise (tarjeta, transferencia o saldo Wise, desde cualquier país) y recibes `ArkenAlpha.ex5` compilado para esa cuenta.
3. Cópialo en la carpeta `MQL5/Experts/` de tu terminal, añade **ArkenAlpha** a un gráfico BTCUSD y permite el trading algorítmico.

Ejemplo de primer mensaje:

```text
Hola, quiero ArkenAlpha, plan mensual.
Cuenta: 12345678
Bróker: <tu bróker>
I accept the ArkenAlpha EULA. I ask for delivery to start now and understand that I lose my right of withdrawal once the build is delivered. No refunds.
```

El plan de por vida cuesta casi lo mismo que cuatro meses del mensual. Cuando un build mensual llega a su fecha final, el EA no abre cestas nuevas
y sigue gestionando la cesta abierta hasta que se cierre, así nada queda desatendido. En una cuenta para la que no se
hizo el build, el EA no arranca y lo indica en el log de Experts. Condiciones de uso: [EULA.md](../../EULA.md).

> **Requisitos:** MetaTrader 5 build 5000 o superior, una cuenta **hedging**, el símbolo `BTCUSD` (ajustado para M15) y
> el trading algorítmico activado. Los valores por defecto están pensados para BTCUSD y no hacen falta ficheros `.set`.
> Para alertas en el móvil, añade tu MetaQuotes ID en *Herramientas > Opciones > Notificaciones*.

> [!WARNING]
> **Empieza en una cuenta demo.** El grid por defecto no tiene stop loss. Un movimiento adverso sostenido puede agotar la cuenta.
> Las salidas virtuales requieren que el EA siga funcionando y recibiendo ticks. [La validación con ticks reales está pendiente](#status-and-validation).

### Preguntas antes de comprar

<details>
<summary><b>¿Qué bróker y qué cuenta necesito?</b></summary>

Cualquier bróker de MetaTrader 5 que ofrezca `BTCUSD` en una cuenta **hedging**. El EA comprueba ambas cosas al arrancar y no funciona si no se cumplen. Un spread bajo ayuda: por defecto no entra si el spread supera 50 pips.

</details>

<details>
<summary><b>¿Cuánto capital necesito?</b></summary>

No hay un mínimo fijo, porque depende del lote mínimo de tu bróker. Pon `Lot mode` en *Risk based* y el cockpit muestra `Risk at L8`, la exposición real, antes de la primera operación. Empieza en una cuenta demo.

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

## El cockpit

<p align="center">
  <img src="../img/cockpit.png" alt="Cockpit de ArkenAlpha junto al gráfico BTCUSD M15" width="100%">
</p>

[Ver la vista vertical](../img/cockpit-vertical.png) · Los importes de la cuenta demo están ocultos.

<details>
<summary><b>Cómo leer el panel y las marcas del gráfico</b></summary>

- **Se adapta a cualquier pantalla.** Todo se dibuja en píxeles lógicos y una capa de escala los convierte con el DPI que
  informa el terminal. El factor se revisa cada segundo: al mover el gráfico a otro monitor el cockpit se reconstruye.
- **Riesgo de un vistazo.** El marco se vuelve **naranja** por encima del 5 % de drawdown o un tercio del grid, y **rojo**
  por encima del 10 % o dos tercios. Las barras muestran el drawdown y la profundidad del grid.
- **Marcas en el gráfico.** Niveles de swing con píldoras HH/HL/LH/LL, la marca de entrada con su motivo, píldoras
  BE / TP / TRAIL, los tres siguientes niveles del grid con su lote y el nivel donde se arma el trailing.
- **Zonas de mercado.** Rangos H1 con su área de valor y perfil de volumen (de ticks). El rango se dibuja tenue mientras se forma y
  solo recibe el nombre ACCUMULATION o DISTRIBUTION cuando la rotura se confirma. Son visuales: ninguna entrada depende de ellas.
- **Contexto.** Máximo y mínimo del día anterior, apertura del día, las EMA 400 / 800 y una franja entre el punto de equilibrio y el precio.
- **Datos de mercado opcionales.** Flujo de BTC, operaciones grandes y titulares, recogidos por [`tools/market_feed.py`](../../tools/market_feed.py) fuera del EA.
- **Sparkline del P&L flotante** y una **tira de últimas cestas** con el total acumulado.
- **Cuenta atrás de la vela**, caja de **noticias USD de alto impacto**, plegado al pulsar la cabecera (se recuerda).
- **Fila de licencia** con el plan y los días restantes.

</details>

## Funciones

| Área | Detalle |
|---|---|
| Entradas | Tres familias de señales, un orden de prioridad |
| Perfiles | Custom, Conservative, Aggressive, y un **lote según riesgo** que calcula el lote inicial a partir del balance. El cockpit muestra `Risk at L8` |
| Alertas | Notificaciones push al móvil: cesta abierta y cerrada, drawdown 5 y 10 %, noticias USD en 15 minutos |
| Validación | Cada input se comprueba al inicio con un mensaje que nombra el input, el rango permitido y el valor recibido |
| Seguridad | Comprobación de hedging y BTCUSD, filtros de spread, sesión y lateral, objetivos diario y flotante y stop de equity opcionales |
| Huella | Sin peticiones HTTP ni DLL. El EA escribe la instantánea `gp_status.json` y el diario `gp_journal.sqlite` |

<a id="how-it-works"></a>

## Cómo funciona

```mermaid
flowchart LR
    T([Tick]) --> S[Escanear posiciones]
    S --> B{¿Cesta abierta?}
    B -- no --> F[Filtros: sesión, spread, lateral]
    F --> G[Señal: barrido, vela de giro, retroceso]
    G --> O[Abrir primera orden]
    B -- sí --> X{Comprobar salida}
    X -- salida --> C[Cerrar cesta]
    X -- mantener --> L{¿Paso alcanzado y filtros OK?}
    C --> W([Esperar])
    L -- sí --> A[Añadir nivel: lote x multiplicador]
    L -- no --> W
    O --> W
    A --> W
```

<details>
<summary><b>Señales, estructura y grid en detalle</b></summary>

- **Señales, por prioridad:** barrido de liquidez; vela de giro en un suelo o techo estructural (pin bar, envolvente,
  giro de impulso, clímax de volumen); retroceso dentro de la tendencia.
- **Estructura:** un zig-zag ATR (1,5 ATR) sobre las últimas 400 velas cerradas da tendencia, tramo, retroceso, suelo y techo.
  Cada umbral es un múltiplo del ATR o del rango medio.
- **Grid:** el nivel `n` usa `lote x multiplicador^n`, redondeado al paso de lote del bróker. La separación es
  `paso x VolScale`, con `VolScale = sqrt(ATR actual / ATR medio de 500 velas)` limitado a 0,5-2. El take profit y el trailing **no** se escalan.
- **Salida:** un único breakeven ponderado por lote, take profit y trailing virtuales, cerrando primero el lote mayor.
- **Recuperación:** reconstruye la cesta tras reiniciar el terminal y **adopta** las órdenes propias del EA si cambió el
  número mágico (llevan el comentario del EA).

</details>

<a id="simulation-results"></a>

## Resultados de simulación

Una palanca fue consistente en cuatro años de simulación: **que el paso del grid siga a la volatilidad**.

<div align="center">
<img src="../img/adaptive-step.png" alt="Drawdown máximo, paso fijo frente a paso adaptativo, 2023 a 2026" width="80%">
</div>

Las señales de entrada, en cambio, **no mostraron una ventaja estadísticamente significativa frente a entradas aleatorias**
(915.000 combinaciones pasaron un test robusto tan a menudo como sus gemelas aleatorias). El riesgo lo decide el grid, por
eso el proyecto invierte en el grid, el cockpit y los controles de riesgo en lugar de en más señales.

<a id="configuration"></a>

## Configuración

| Perfil | Paso | Multiplicador | Máx. órdenes |
|---|---|---|---|
| Custom | tus inputs | tus inputs | tus inputs |
| Conservative | 900 pips | 1,10 | 31 |
| Aggressive | 400 pips | 1,27 | 31 |

`Lot mode = Risk based` elige el mayor lote inicial cuya pérdida queda dentro de `Risk percent` del balance si la cesta
llega al nivel 8 y el precio se mueve un paso más en contra. Nunca baja del lote mínimo del bróker.

Cada input, su valor por defecto y lo que hace (en inglés): [docs/reference/inputs.md](../reference/inputs.md).

## Alcance de posiciones

- En el símbolo del gráfico, el EA sigue las posiciones con su número mágico, con mágico 0 (incluidas las manuales) y las
  de otro mágico cuyo comentario coincide con el contacto del EA. Otros símbolos quedan fuera.
- Las salidas automáticas de la cesta pueden cerrar **posiciones manuales** además de las del bot.
- **CLOSE ALL TRADES** intenta cerrar todas las posiciones seguidas y cancelar las pendientes de este símbolo con el
  mágico del EA o mágico 0. Revisa el terminal después de pulsarlo.

<a id="status-and-validation"></a>

## Estado y validación

- Compila con **0 errores y 0 avisos**, y cada módulo compila también por separado.
- **Nunca validado en el Strategy Tester de MetaTrader 5 con ticks reales.**
- Las simulaciones usan 2,08 millones de velas M1 (2023-2026), ignoran swap y comisión y usan velas, no ticks.

<a id="open-tools"></a>

## Herramientas abiertas

Todo esto tiene licencia MIT, corre **fuera** del EA, lee sus logs o ficheros locales y nunca cambia cómo opera.

| Herramienta | Qué hace |
|---|---|
| [`tools/journal.py`](../../tools/journal.py) | Informe de operaciones desde el diario del EA o desde los logs de Experts |
| [`tools/notifier.py`](../../tools/notifier.py) | Notificador de Telegram: cesta abierta y cerrada, avisos. El EA sigue sin hacer llamadas de red |
| [`tools/market_feed.py`](../../tools/market_feed.py) | Flujo de BTC, operaciones grandes y titulares para el cockpit, de fuentes públicas. Escribe un archivo local que el EA lee, solo informativo |
| [`tools/reconcile.py`](../../tools/reconcile.py) | Compara el resultado liquidado por posición de una exportación de deals con el diario, solo lectura |
| [`tools/mtlog.py`](../../tools/mtlog.py) | Lector de logs de Experts compartido por el diario y el notificador |

Las contribuciones a las herramientas y a la documentación son bienvenidas: lee [CONTRIBUTING.md](../../CONTRIBUTING.md)
y las [decisiones de arquitectura](../adr/README.md).

## Seguridad

El EA no importa DLL ni hace llamadas de red, tampoco para la licencia. Sus ficheros locales y el log de Experts contienen
el estado de la cuenta: guárdalos en local y oculta los importes antes de compartir. Ver [SECURITY.md](../../SECURITY.md).

<a id="roadmap"></a>

## Hoja de ruta

| Prioridad | Trabajo |
|---|---|
| 1 | Conciliar el diario SQLite con el log de Experts en una cesta demo cerrada |
| 2 | Establecer una base en el Strategy Tester con ticks reales en un terminal demo aislado |
| 3 | Comprobar la fidelidad del simulador en el mismo periodo |
| 4 | Probar los controles de margen: margen insuficiente, picos de spread, cierres interrumpidos y reinicios |
| 5 | Evaluar la robustez con parámetros congelados en periodos no vistos, incluidos los periodos con pérdidas |

## Comunidad

[Discusiones](https://github.com/hawtrey/ArkenAlpha/discussions) · [Soporte](../../SUPPORT.md) ·
[Código de conducta](../../CODE_OF_CONDUCT.md) · [Contribuir](../../CONTRIBUTING.md) · Telegram [@arkenmq5](https://t.me/arkenmq5)

## Licencia

Las herramientas, tests y documentación de este repositorio tienen [licencia MIT](../../LICENSE).
El EA ArkenAlpha es propietario y se licencia por cliente según el [EULA](../../EULA.md).

<div align="center">

<sub>Operar productos apalancados conlleva un alto riesgo de pérdida. Los resultados simulados no garantizan resultados futuros.</sub>

<br>

**[Volver arriba](#top)**

</div>
