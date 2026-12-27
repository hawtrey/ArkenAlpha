# ArkenAlpha: Detalles técnicos

[Volver a la página principal](README.es.md)

<a id="how-it-works"></a>

## Cómo funciona

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#161922", "primaryTextColor": "#eceff6", "primaryBorderColor": "#e0b634", "lineColor": "#8e96aa", "edgeLabelBackground": "#282e40", "tertiaryTextColor": "#eceff6", "noteBkgColor": "#282e40", "noteTextColor": "#eceff6", "noteBorderColor": "#ff9f40", "labelBoxBkgColor": "#282e40", "transitionLabelColor": "#eceff6", "transitionColor": "#8e96aa", "stateLabelColor": "#eceff6", "labelBackgroundColor": "#282e40"}}}%%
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
  `paso x VolScale`, con `VolScale = sqrt(ATR actual / ATR medio de 500 velas)` limitado a 1-2: nunca menos que tu input. El trailing usa tus inputs en la mitad más tranquila de los últimos 28 días y crece solo hasta x1,5 en la más agitada. El take profit **no** se escala.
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

Las contribuciones a las herramientas y a la documentación son bienvenidas: lee [CONTRIBUTING.md](../../.github/CONTRIBUTING.md)
y las [decisiones de arquitectura](../adr/README.md).

## Seguridad

El EA no importa DLL ni hace llamadas de red, tampoco para la licencia. Sus ficheros locales y el log de Experts contienen
el estado de la cuenta: guárdalos en local y oculta los importes antes de compartir. Ver [SECURITY.md](../../.github/SECURITY.md).

<a id="roadmap"></a>

## Hoja de ruta

| Prioridad | Trabajo |
|---|---|
| 1 | Conciliar el diario SQLite con el log de Experts en una cesta demo cerrada |
| 2 | Establecer una base en el Strategy Tester con ticks reales en un terminal demo aislado |
| 3 | Comprobar la fidelidad del simulador en el mismo periodo |
| 4 | Probar los controles de margen: margen insuficiente, picos de spread, cierres interrumpidos y reinicios |
| 5 | Evaluar la robustez con parámetros congelados en periodos no vistos, incluidos los periodos con pérdidas |

[Volver a la página principal](README.es.md)

<a id="cockpit-guide"></a>

## Cómo leer el panel y las marcas del gráfico

- **Lo importante, primero.** P&L flotante, nivel del grid y riesgo en el nivel 8 están arriba. Los datos de la cesta solo aparecen con órdenes abiertas.
- **Nombres que no estorban.** El nombre de cada zona ocupa el sitio que menos tapa, y las zonas antiguas se ven más tenues que la actual.
- **Se adapta a cualquier pantalla.** Todo se dibuja en píxeles lógicos y una capa de escala los convierte con el DPI que
  informa el terminal. El factor se revisa cada segundo: al mover el gráfico a otro monitor el cockpit se reconstruye.
- **Riesgo de un vistazo.** El marco se vuelve **naranja** por encima del 5 % de drawdown o un tercio del grid, y **rojo**
  por encima del 10 % o dos tercios. Las barras muestran el drawdown y la profundidad del grid.
- **Marcas en el gráfico.** Niveles de swing con píldoras HH/HL/LH/LL, la marca de entrada con su motivo, píldoras
  BE / TP / TRAIL, los tres siguientes niveles del grid con su lote y el nivel donde se arma el trailing.
- **Zonas de mercado.** Rangos H1 con su área de valor y perfil de volumen (de ticks). El rango se dibuja tenue mientras se forma y
  solo recibe el nombre ACCUMULATION o DISTRIBUTION cuando la rotura se confirma. Son visuales: ninguna entrada depende de ellas.
- **Contexto.** Máximo y mínimo del día anterior, apertura del día, el swing abierto de H4 más cercano por arriba y por abajo, las EMA 400 / 800 y una franja entre el punto de equilibrio y el precio.
- **Imbalances.** Precios de H1, M15 y M5 que una vela fuerte saltó y nadie ha operado desde entonces. Encogen cuando el precio entra y desaparecen al llenarse.
- **Mercado tranquilo, normal o agitado.** El cockpit compara el mercado actual con sus últimos 28 días.
- **Datos de mercado opcionales.** Flujo de BTC, operaciones grandes y titulares, recogidos por [`tools/market_feed.py`](../../tools/market_feed.py) fuera del EA.
- **Sparkline del P&L flotante** y una **tira de últimas cestas** con el total acumulado.
- **Dice por qué espera.** `Waiting for` nombra el filtro que retiene la siguiente cesta, y el estado se pone rojo si el trading algorítmico está apagado o no hay conexión.
- **CLOSE ALL pide dos clics**, para que un clic por error no cierre la cesta.
- **Cuenta atrás de la vela**, caja de **noticias USD de alto impacto**, plegado al pulsar la cabecera (se recuerda).
- **Fila de licencia** con el plan y los días restantes.
