<div align="center">

<a id="top"></a>

<img src="../img/social-preview.png" alt="ArkenAlpha: motor de grid adaptativo para BTCUSD no MetaTrader 5" width="100%">

<h3>Motor de grid adaptativo para BTCUSD no MetaTrader 5</h3>

<p>Uma cesta por vez, um passo de grid que acompanha a volatilidade, saídas virtuais e um cockpit completo no gráfico.</p>

[English](../../README.md) &nbsp;|&nbsp; [Español](README.es.md) &nbsp;|&nbsp; **Português** &nbsp;|&nbsp; [Русский](README.ru.md) &nbsp;|&nbsp; [简体中文](README.zh-CN.md)

<br>

[![CI](https://img.shields.io/github/actions/workflow/status/hawtrey/ArkenAlpha/ci.yml?branch=main&style=flat-square&label=CI&logo=githubactions&logoColor=white)](https://github.com/hawtrey/ArkenAlpha/actions/workflows/ci.yml)
[![Version](https://img.shields.io/badge/version-3.11-2ea44f?style=flat-square)](../../CHANGELOG.md)
[![Platform](https://img.shields.io/badge/MetaTrader-5-0b5394?style=flat-square)](#get-arkenalpha)
[![Symbol](https://img.shields.io/badge/BTCUSD-M15-f7931a?style=flat-square&logo=bitcoin&logoColor=white)](#get-arkenalpha)
[![Licence](https://img.shields.io/badge/EA-licensed-555?style=flat-square)](../../EULA.md)
[![Tools](https://img.shields.io/badge/tools-MIT-2ea44f?style=flat-square)](../../LICENSE)
[![Telegram](https://img.shields.io/badge/Telegram-@arkenmq5-26a5e4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/arkenmq5)

[![Adquira o ArkenAlpha no Telegram](https://img.shields.io/badge/Adquira_o_ArkenAlpha-@arkenmq5-26a5e4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/arkenmq5)

<table>
<tr>
<td align="center" width="25%"><h2>+1.312 EUR</h2><sub>lucro líquido, cestas fechadas</sub></td>
<td align="center" width="25%"><h2>+18,3%</h2><sub>crescimento da conta desde 19 dez 2026</sub></td>
<td align="center" width="25%"><h2>29 / 29</h2><sub>cestas fechadas com lucro</sub></td>
<td align="center" width="25%"><h2>99 EUR</h2><sub>por mês, ou 399 EUR vitalício</sub></td>
</tr>
</table>

<sub>Teste em tempo real em conta demo, atualizado em 23 dez 2026. <a href="#forward-test">Ver o gráfico</a></sub>

**[Teste em tempo real](#forward-test)** &nbsp;·&nbsp;
**[Obter o ArkenAlpha](#get-arkenalpha)** &nbsp;·&nbsp;
**[Como funciona](#how-it-works)** &nbsp;·&nbsp;
**[Resultados de simulação](#simulation-results)** &nbsp;·&nbsp;
**[Configuração](#configuration)** &nbsp;·&nbsp;
**[Ferramentas](#open-tools)** &nbsp;·&nbsp;
**[Roteiro](#roadmap)**

</div>

<br>

| Símbolo | Conta | Terminal | Pegada |
|:---:|:---:|:---:|:---:|
| BTCUSD, ajustado para M15 | Hedging, primeiro em demo | MetaTrader 5 build 5000+ | Sem DLL, sem requisições HTTP |

> [!NOTE]
> Esta tradução pode estar atrás do [README em inglês](../../README.md), que é a referência.

**ArkenAlpha** é um Expert Advisor nativo em MQL5 para BTCUSD em conta hedging. Gerencia uma cesta por vez, ajusta a
distância entre entradas conforme a volatilidade muda e controla as saídas dentro do MetaTrader 5.

Este repositório é a casa pública do projeto: documentação, as ferramentas abertas que rodam ao lado do EA, issues e
discussões. O EA é distribuído como build licenciado, veja [Obter o ArkenAlpha](#get-arkenalpha).

<a id="forward-test"></a>

## Teste em tempo real

A versão atual operando BTCUSD com preços reais de mercado. Cada cesta fechada aparece como crescimento da conta em porcentagem.

<div align="center">
<img src="../img/demo-equity.svg" alt="Teste em tempo real, de 19 a 23 de dezembro de 2026: 29 cestas fechadas, todas com lucro, mais 18,3 por cento" width="100%">
</div>

<sub>Conta demo, líquido estimado antes de swap e comissão. Resultados passados não garantem resultados futuros.</sub>

<a id="get-arkenalpha"></a>

## Obter o ArkenAlpha

Cada build é compilado para o seu dono: só roda na conta para a qual foi feito e não precisa de internet, servidor
de ativação nem DLL.

| Plano | Preço | O que inclui |
|---|:---:|---|
| **Mensal** | **99 EUR** por mês | Um build para a sua conta que roda até a data final, com todas as atualizações lançadas nesse período. Renove para continuar. |
| **Vitalício** | **399 EUR** pagamento único | Um build para a sua conta sem data final, mais todas as atualizações futuras. |

1. Escreva para [@arkenmq5](https://t.me/arkenmq5) no Telegram com o plano e o número da sua conta MetaTrader 5 (uma conta por licença), mais a linha de aceitação da [EULA](../../EULA.md). Sem reembolso.
2. Pague pela Wise (cartão, transferência ou saldo Wise, de qualquer país) e receba o `ArkenAlpha.ex5` compilado para essa conta.
3. Copie-o para a pasta `MQL5/Experts/` do terminal, anexe o **ArkenAlpha** a um gráfico BTCUSD e permita o trading algorítmico.

Exemplo de primeira mensagem:

```text
Olá, quero o ArkenAlpha, plano mensal.
Conta: 12345678
Corretora: <sua corretora>
I accept the ArkenAlpha EULA. I ask for delivery to start now and understand that I lose my right of withdrawal once the build is delivered. No refunds.
```

O vitalício custa quase o mesmo que quatro meses do mensal. Quando um build mensal chega à data final, o EA não abre novas cestas e continua
gerenciando a cesta aberta até ela fechar, então nada fica sem controle. Numa conta para a qual o build não foi feito,
o EA não inicia e informa isso no log de Experts. Termos de uso: [EULA.md](../../EULA.md).

> **Requisitos:** MetaTrader 5 build 5000 ou mais recente, uma conta **hedging**, o símbolo `BTCUSD` (ajustado para M15) e
> o trading algorítmico ativado. Os padrões são para BTCUSD e não é preciso arquivo `.set`. Para alertas no celular,
> adicione seu MetaQuotes ID em *Ferramentas > Opções > Notificações*.

> [!WARNING]
> **Comece numa conta demo.** O grid padrão não tem stop loss. Um movimento adverso prolongado pode esgotar a conta.
> As saídas virtuais exigem que o EA continue rodando e recebendo ticks. [A validação com ticks reais está pendente](#status-and-validation).

### Perguntas antes de comprar

<details>
<summary><b>Que corretora e que conta eu preciso?</b></summary>

Qualquer corretora MetaTrader 5 que ofereça `BTCUSD` numa conta **hedging**. O EA verifica as duas coisas ao iniciar e não roda se não forem atendidas. Spread baixo ajuda: por padrão ele não entra com spread acima de 50 pips.

</details>

<details>
<summary><b>Quanto capital eu preciso?</b></summary>

Não há mínimo fixo, porque depende do lote mínimo da sua corretora. Coloque `Lot mode` em *Risk based* e o cockpit mostra `Risk at L8`, a exposição real, antes da primeira operação. Comece numa conta demo.

</details>

<details>
<summary><b>Preciso de uma VPS?</b></summary>

Para operar em real, sim. As saídas são virtuais, então o terminal precisa ficar ligado e conectado. Serve uma VPS perto do servidor da sua corretora ou a hospedagem virtual integrada do MetaTrader.

</details>

<details>
<summary><b>Precisa de internet ou de um servidor de ativação?</b></summary>

Não. A licença vai compilada dentro do seu build. O EA não faz requisições web nem carrega DLL.

</details>

<details>
<summary><b>O que acontece quando uma licença mensal termina?</b></summary>

O EA para de abrir cestas novas e continua gerenciando a cesta aberta até ela fechar. O cockpit mostra a data final e fica âmbar nos últimos sete dias. Renove e você recebe um build novo.

</details>

<details>
<summary><b>Posso trocar de conta ou de corretora?</b></summary>

Sim. Escreva para [@arkenmq5](https://t.me/arkenmq5) com o número da conta nova e você recebe um build para ela. Um build nunca roda em duas contas.

</details>

<details>
<summary><b>Posso compartilhar ou revender minha cópia?</b></summary>

Não. Cada build fica travado a uma conta e a [EULA](../../EULA.md) proíbe copiar, compartilhar e revender.

</details>

<details>
<summary><b>Como chegam as atualizações?</b></summary>

Cada versão nova chega a você pelo Telegram, em privado, como um build para a sua conta. O plano mensal inclui as lançadas durante o período pago e o vitalício, todas as futuras. Veja o [changelog](../../CHANGELOG.md).

</details>

<details>
<summary><b>Tem reembolso?</b></summary>

Não. Cada build é compilado para a sua conta e entregue na hora, então todas as vendas são finais. Antes de pagar você envia a linha de aceitação da [EULA](../../EULA.md), que inclui isso. Teste antes em demo e no Strategy Tester.

</details>

<details>
<summary><b>Posso fazer backtest antes?</b></summary>

Sim. O Strategy Tester é sempre permitido, em qualquer conta e sem data final.

</details>

## O cockpit

<p align="center">
  <img src="../img/cockpit.png" alt="Cockpit do ArkenAlpha ao lado do gráfico BTCUSD M15" width="100%">
</p>

[Ver a versão vertical](../img/cockpit-vertical.png) · Os valores da conta demo estão ocultos.

<details>
<summary><b>Como ler o painel e as marcas do gráfico</b></summary>

- **Adapta-se a qualquer tela.** Tudo é desenhado em pixels lógicos e uma camada de escala os converte com o DPI que o
  terminal informa. O fator é verificado a cada segundo: ao arrastar o gráfico para outro monitor o cockpit é refeito.
- **Risco num relance.** A moldura fica **laranja** acima de 5 % de drawdown ou um terço do grid, e **vermelha** acima de
  10 % ou dois terços. As barras mostram o drawdown e a profundidade do grid.
- **Marcas no gráfico.** Níveis de swing com pílulas HH/HL/LH/LL, a marca de entrada com o motivo, pílulas BE / TP / TRAIL,
  os três próximos níveis do grid com o lote e o nível onde o trailing é armado.
- **Zonas de mercado.** Faixas H1 com área de valor e perfil de volume (de ticks). A faixa aparece suave enquanto se forma e
  só recebe o nome ACCUMULATION ou DISTRIBUTION quando o rompimento é confirmado. São visuais: nenhuma entrada depende delas.
- **Contexto.** Máxima e mínima do dia anterior, abertura do dia, as EMA 400 / 800 e uma faixa entre o ponto de equilíbrio e o preço.
- **Dados de mercado opcionais.** Fluxo de BTC, operações grandes e manchetes, coletados por [`tools/market_feed.py`](../../tools/market_feed.py) fora do EA.
- **Sparkline do P&L flutuante** e uma **faixa das últimas cestas** com o total acumulado.
- **Contagem regressiva da vela**, caixa de **notícias USD de alto impacto**, recolher ao clicar no cabeçalho (lembrado).
- **Linha de licença** com o plano e os dias restantes.

</details>

## Recursos

| Área | Detalhe |
|---|---|
| Entradas | Três famílias de sinais, uma ordem de prioridade |
| Perfis | Custom, Conservative, Aggressive, mais um **lote por risco** que dimensiona o lote inicial pelo saldo. O cockpit mostra `Risk at L8` |
| Alertas | Notificações push no celular: cesta aberta e fechada, drawdown 5 e 10 %, notícias USD em 15 minutos |
| Validação | Cada input é verificado no início com uma mensagem que nomeia o input, a faixa permitida e o valor recebido |
| Segurança | Checagem de hedging e BTCUSD, filtros de spread, sessão e lateral, metas diária e flutuante e stop de equity opcionais |
| Pegada | Sem requisições HTTP nem DLL. O EA grava o instantâneo `gp_status.json` e o diário `gp_journal.sqlite` |

<a id="how-it-works"></a>

## Como funciona

```mermaid
flowchart LR
    T([Tick]) --> S[Ler posições]
    S --> B{Cesta aberta?}
    B -- não --> F[Filtros: sessão, spread, lateral]
    F --> G[Sinal: varredura, vela de reversão, pullback]
    G --> O[Abrir primeira ordem]
    B -- sim --> X{Checar saída}
    X -- saída --> C[Fechar cesta]
    X -- manter --> L{Passo atingido e filtros OK?}
    C --> W([Aguardar])
    L -- sim --> A[Adicionar nível: lote x multiplicador]
    L -- não --> W
    O --> W
    A --> W
```

<details>
<summary><b>Sinais, estrutura e grid em detalhe</b></summary>

- **Sinais, por prioridade:** varredura de liquidez; vela de reversão num fundo ou topo estrutural (pin bar, engolfo,
  reversão de impulso, clímax de volume); pullback dentro da tendência.
- **Estrutura:** um zig-zag ATR (1,5 ATR) sobre as últimas 400 velas fechadas dá tendência, perna, retração, fundo e topo.
  Cada limite é um múltiplo do ATR ou do range médio.
- **Grid:** o nível `n` usa `lote x multiplicador^n`, arredondado ao passo de lote da corretora. O espaçamento é
  `passo x VolScale`, com `VolScale = sqrt(ATR atual / ATR médio de 500 velas)` limitado a 0,5-2. Take profit e trailing **não** são escalados.
- **Saída:** um único breakeven ponderado por lote, take profit e trailing virtuais, fechando primeiro o maior lote.
- **Recuperação:** reconstrói a cesta após reiniciar o terminal e **adota** as ordens do próprio EA se o número mágico
  mudou (elas levam o comentário do EA).

</details>

<a id="simulation-results"></a>

## Resultados de simulação

Uma alavanca foi consistente em quatro anos de simulação: **fazer o passo do grid acompanhar a volatilidade**.

<div align="center">
<img src="../img/adaptive-step.png" alt="Drawdown máximo, passo fixo versus passo adaptativo, 2023 a 2026" width="80%">
</div>

Os sinais de entrada, por outro lado, **não mostraram vantagem estatisticamente significativa sobre entradas aleatórias**
(915.000 combinações passaram num teste robusto tão frequentemente quanto suas gêmeas aleatórias). O risco é decidido pelo
grid, por isso o projeto investe no grid, no cockpit e nos controles de risco em vez de em mais sinais.

<a id="configuration"></a>

## Configuração

| Perfil | Passo | Multiplicador | Máx. ordens |
|---|---|---|---|
| Custom | seus inputs | seus inputs | seus inputs |
| Conservative | 900 pips | 1,10 | 31 |
| Aggressive | 400 pips | 1,27 | 31 |

`Lot mode = Risk based` escolhe o maior lote inicial cuja perda fica dentro de `Risk percent` do saldo se a cesta chegar
ao nível 8 e o preço andar mais um passo contra. Nunca fica abaixo do lote mínimo da corretora.

Cada input, seu padrão e o que faz (em inglês): [docs/reference/inputs.md](../reference/inputs.md).

## Escopo das posições

- No símbolo do gráfico, o EA acompanha as posições com o seu número mágico, com mágico 0 (incluindo as manuais) e as de
  outro mágico cujo comentário coincide com o contato do EA. Outros símbolos ficam de fora.
- As saídas automáticas da cesta podem fechar **posições manuais** além das do robô.
- **CLOSE ALL TRADES** tenta fechar todas as posições acompanhadas e cancelar as pendentes deste símbolo com o mágico do
  EA ou mágico 0. Confira o terminal depois de clicar.

<a id="status-and-validation"></a>

## Estado e validação

- Compila com **0 erros e 0 avisos**, e cada módulo também compila sozinho.
- **Nunca validado no Strategy Tester do MetaTrader 5 com ticks reais.**
- As simulações usam 2,08 milhões de velas M1 (2023-2026), ignoram swap e comissão e usam velas, não ticks.

<a id="open-tools"></a>

## Ferramentas abertas

Tudo aqui tem licença MIT, roda **fora** do EA, lê seus logs ou arquivos locais e nunca muda como ele opera.

| Ferramenta | O que faz |
|---|---|
| [`tools/journal.py`](../../tools/journal.py) | Relatório de operações a partir do diário do EA ou dos logs de Experts |
| [`tools/notifier.py`](../../tools/notifier.py) | Notificador do Telegram: cesta aberta e fechada, avisos. O EA continua sem chamadas de rede |
| [`tools/market_feed.py`](../../tools/market_feed.py) | Fluxo de BTC, operações grandes e manchetes para o cockpit, de fontes públicas. Grava um arquivo local que o EA lê, apenas informativo |
| [`tools/reconcile.py`](../../tools/reconcile.py) | Compara o resultado liquidado por posição de uma exportação de deals com o diário, só leitura |
| [`tools/mtlog.py`](../../tools/mtlog.py) | Leitor de logs de Experts usado pelo diário e pelo notificador |

Contribuições para as ferramentas e a documentação são bem-vindas: leia [CONTRIBUTING.md](../../CONTRIBUTING.md) e as
[decisões de arquitetura](../adr/README.md).

## Segurança

O EA não importa DLL nem faz chamadas de rede, nem mesmo para a licença. Seus arquivos locais e o log de Experts guardam
o estado da conta: mantenha-os locais e oculte os valores antes de compartilhar. Veja [SECURITY.md](../../SECURITY.md).

<a id="roadmap"></a>

## Roteiro

| Prioridade | Trabalho |
|---|---|
| 1 | Conciliar o diário SQLite com o log de Experts numa cesta demo fechada |
| 2 | Criar uma base no Strategy Tester com ticks reais num terminal demo isolado |
| 3 | Verificar a fidelidade do simulador no mesmo período |
| 4 | Testar os controles de margem: margem insuficiente, picos de spread, fechamentos interrompidos e reinícios |
| 5 | Avaliar a robustez com parâmetros congelados em períodos não vistos, incluindo os períodos de perda |

## Comunidade

[Discussões](https://github.com/hawtrey/ArkenAlpha/discussions) · [Suporte](../../SUPPORT.md) ·
[Código de conduta](../../CODE_OF_CONDUCT.md) · [Contribuir](../../CONTRIBUTING.md) · Telegram [@arkenmq5](https://t.me/arkenmq5)

## Licença

As ferramentas, testes e documentação deste repositório têm [licença MIT](../../LICENSE).
O EA ArkenAlpha é proprietário e licenciado por cliente conforme o [EULA](../../EULA.md).

<div align="center">

<sub>Operar produtos alavancados envolve alto risco de perda. Resultados simulados não garantem resultados futuros.</sub>

<br>

**[Voltar ao topo](#top)**

</div>
