<div align="center">

<a id="top"></a>

<img src="../img/social-preview.png" alt="ArkenAlpha: motor de grid adaptativo para BTCUSD no MetaTrader 5" width="100%">

<h3>Motor de grid adaptativo para BTCUSD no MetaTrader 5</h3>

<p>Uma cesta por vez, um passo de grid que acompanha a volatilidade, saídas virtuais e um cockpit completo no gráfico.</p>

[English](../../README.md) &nbsp;|&nbsp; [Español](README.es.md) &nbsp;|&nbsp; **Português** &nbsp;|&nbsp; [Русский](README.ru.md) &nbsp;|&nbsp; [简体中文](README.zh-CN.md)

<br>

[![CI](https://img.shields.io/github/actions/workflow/status/hawtrey/ArkenAlpha/ci.yml?branch=main&style=flat-square&label=CI&logo=githubactions&logoColor=white)](https://github.com/hawtrey/ArkenAlpha/actions/workflows/ci.yml)
[![Version](https://img.shields.io/badge/version-3.14-2ea44f?style=flat-square)](../../CHANGELOG.md)
[![Platform](https://img.shields.io/badge/MetaTrader-5-0b5394?style=flat-square)](#get-arkenalpha)
[![Symbol](https://img.shields.io/badge/BTCUSD-M15-f7931a?style=flat-square&logo=bitcoin&logoColor=white)](#get-arkenalpha)
[![Licence](https://img.shields.io/badge/EA-licensed-555?style=flat-square)](../../EULA.md)
[![Tools](https://img.shields.io/badge/tools-MIT-2ea44f?style=flat-square)](../../LICENSE)
[![Telegram](https://img.shields.io/badge/Telegram-@arkenmq5-26a5e4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/arkenmq5)

[![Adquira o ArkenAlpha no Telegram](https://img.shields.io/badge/Adquira_o_ArkenAlpha-@arkenmq5-26a5e4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/arkenmq5)

<table>
<tr>
<td align="center" valign="top" width="25%"><h2>+R$ 13.389</h2><sub>lucro estimado antes de swap e comissão, +2.216 EUR ao câmbio de 24 dez</sub></td>
<td align="center" valign="top" width="25%"><h2>+31,0%</h2><sub>crescimento por cestas fechadas desde 19 dez 2026</sub></td>
<td align="center" valign="top" width="25%"><h2>53 / 54</h2><sub>cestas fechadas com lucro</sub></td>
<td align="center" valign="top" width="25%"><h2>99 EUR</h2><sub>por mês, ou 399 EUR vitalício</sub></td>
</tr>
</table>

<sub>Teste em tempo real em conta demo, atualizado em 26 dez 2026. <a href="#forward-test">Ver o gráfico</a></sub>

**[Página web](https://hawtrey.github.io/ArkenAlpha/)** &nbsp;·&nbsp;
**[Teste em tempo real](#forward-test)** &nbsp;·&nbsp;
**[Obter o ArkenAlpha](#get-arkenalpha)** &nbsp;·&nbsp;
**[O cockpit](#the-cockpit)** &nbsp;·&nbsp;
**[O que saber antes](#what-to-know-first)** &nbsp;·&nbsp;
**[Documentação](#documentation)**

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

ArkenAlpha operando BTCUSD com preços reais de mercado. Cada cesta fechada aparece como crescimento da conta em porcentagem.

<div align="center">
<img src="../img/demo-equity.svg" alt="Teste em tempo real, de 19 a 26 de dezembro de 2026: 53 de 54 cestas fechadas com lucro, +31,0 por cento" width="100%">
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
I accept the ArkenAlpha EULA. I ask for delivery to start now and understand
that I lose my right of withdrawal once the build is delivered. No refunds.
```

O vitalício custa quase o mesmo que quatro meses do mensal. Quando um build mensal chega à data final, o EA não abre novas cestas e continua
gerenciando a cesta aberta até ela fechar, então nada fica sem controle. Numa conta para a qual o build não foi feito,
o EA não inicia e informa isso no log de Experts. Termos de uso: [EULA.md](../../EULA.md).

> **Requisitos:** MetaTrader 5 build 5000 ou mais recente, uma conta **hedging**, o símbolo `BTCUSD` (ajustado para M15) e
> o trading algorítmico ativado. Os padrões são para BTCUSD e não é preciso arquivo `.set`. Para alertas no celular,
> adicione seu MetaQuotes ID em *Ferramentas > Opções > Notificações*.

> [!WARNING]
> **Comece numa conta demo.** O grid padrão não tem stop loss. Um movimento adverso prolongado pode esgotar a conta.
> As saídas virtuais exigem que o EA continue rodando e recebendo ticks. [A validação com ticks reais está pendente](DETAILS.pt-BR.md#status-and-validation).

### Perguntas antes de comprar

<details>
<summary><b>Que corretora e que conta eu preciso?</b></summary>

Qualquer corretora MetaTrader 5 que ofereça `BTCUSD` numa conta **hedging**. O EA verifica as duas coisas ao iniciar e não roda se não forem atendidas. Spread baixo ajuda: por padrão ele não entra com spread acima de 50 pips.

</details>

<details>
<summary><b>Quanto capital eu preciso?</b></summary>

Não há mínimo fixo, porque depende do lote mínimo da sua corretora. Coloque `Lot mode` em *Risk based* e o cockpit mostra `Est. loss, L8 + 1 step`, a exposição real, antes da primeira operação. Comece numa conta demo.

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

<a id="the-cockpit"></a>

## O cockpit

<p align="center">
  <img src="../img/cockpit.png" alt="Cockpit do ArkenAlpha ao lado do gráfico BTCUSD M15" width="100%">
</p>

A interface real com uma cesta de exemplo. Os valores da conta estão ocultos. [Ver o painel sem ordens abertas](../img/cockpit-vertical.png)

<details>
<summary><b>Como ler o painel e as marcas do gráfico</b></summary>

- **O que importa vem primeiro.** P&L flutuante, nível do grid e risco no nível 8 ficam no topo. Os dados da cesta só aparecem com ordens abertas.
- **Nomes que não atrapalham.** O nome de cada zona ocupa o lugar que menos esconde, e as zonas antigas ficam mais fracas que a atual.
- **Adapta-se a qualquer tela.** Tudo é desenhado em pixels lógicos e uma camada de escala os converte com o DPI que o
  terminal informa. O fator é verificado a cada segundo: ao arrastar o gráfico para outro monitor o cockpit é refeito.
- **Risco num relance.** A moldura fica **laranja** acima de 5 % de drawdown ou um terço do grid, e **vermelha** acima de
  10 % ou dois terços. As barras mostram o drawdown e a profundidade do grid.
- **Marcas no gráfico.** Níveis de swing com pílulas HH/HL/LH/LL, a marca de entrada com o motivo, pílulas BE / TP / TRAIL,
  os três próximos níveis do grid com o lote e o nível onde o trailing é armado.
- **Zonas de mercado.** Faixas H1 com área de valor e perfil de volume (de ticks). A faixa aparece suave enquanto se forma e
  só recebe o nome ACCUMULATION ou DISTRIBUTION quando o rompimento é confirmado. São visuais: nenhuma entrada depende delas.
- **Contexto.** Máxima e mínima do dia anterior, abertura do dia, o swing aberto de H4 mais próximo acima e abaixo, as EMA 400 / 800 e uma faixa entre o ponto de equilíbrio e o preço.
- **Imbalances.** Preços de H1, M15 e M5 que uma vela forte saltou e ninguém negociou desde então. Encolhem quando o preço entra e somem ao serem preenchidos.
- **Mercado calmo, normal ou agitado.** O cockpit compara o mercado atual com os seus últimos 28 dias.
- **Dados de mercado opcionais.** Fluxo de BTC, operações grandes e manchetes, coletados por [`tools/market_feed.py`](../../tools/market_feed.py) fora do EA.
- **Sparkline do P&L flutuante** e uma **faixa das últimas cestas** com o total acumulado.
- **Diz por que espera.** `Waiting for` indica o filtro que segura a próxima cesta, e o estado fica vermelho se o algo trading estiver desligado ou sem conexão.
- **CLOSE ALL pede dois cliques**, para que um clique por engano não feche a cesta.
- **Contagem regressiva da vela**, caixa de **notícias USD de alto impacto**, recolher ao clicar no cabeçalho (lembrado).
- **Linha de licença** com o plano e os dias restantes.

</details>

## Recursos

| Área | Detalhe |
|---|---|
| Entradas | Três famílias de sinais, uma ordem de prioridade, com a média de quatro horas e os imbalances recentes de H1 para escolher o lado |
| Saídas | Trailing virtual que cresce sozinho, até metade a mais, quando o mercado está mais agitado que o normal |
| Perfis | Custom, Conservative, Aggressive, mais um **lote por risco** que dimensiona o lote inicial pelo saldo. O cockpit mostra `Est. loss, L8 + 1 step` |
| Alertas | Notificações push no celular: cesta aberta e fechada, drawdown 5 e 10 %, notícias USD em 15 minutos |
| Validação | Cada input é verificado no início com uma mensagem que nomeia o input, a faixa permitida e o valor recebido |
| Segurança | Checagem de hedging e BTCUSD, filtros de spread, sessão e lateral, metas diária e flutuante e stop de equity opcionais |
| Pegada | Sem requisições HTTP nem DLL. O EA grava o instantâneo `gp_status.json` e o diário `gp_journal.sqlite` |

<a id="what-to-know-first"></a>

## O que saber antes

- **O grid padrão não tem stop loss.** Um movimento sustentado contra a cesta pode zerar a conta.
- **As entradas não têm vantagem comprovada** sobre entradas aleatórias em simulação. O grid decide o resultado e o risco.
- **Nunca foi validado no Strategy Tester com ticks reais.** O teste em tempo real acima é uma conta demo e cobre poucos dias.

O cockpit mostra o risco antes da primeira operação. [O que foi medido e o que não foi](DETAILS.pt-BR.md#status-and-validation).

<a id="documentation"></a>

## Documentação

| Página | O que você encontra |
|---|---|
| [Primeiros passos (em inglês)](../getting-started.md) | Instalação, primeiras verificações, tamanho e alertas no celular |
| [Solução de problemas (em inglês)](../troubleshooting.md) | O que cada mensagem significa e o que fazer |
| [Como funciona](DETAILS.pt-BR.md#how-it-works) | Sinais, estrutura, grid e saídas |
| [Estado e validação](DETAILS.pt-BR.md#status-and-validation) | Testes realizados e seus limites |
| [Configuração](DETAILS.pt-BR.md#configuration) | Perfis, lote por risco e posições que o EA gerencia |
| [Ferramentas abertas](DETAILS.pt-BR.md#open-tools) | Relatório de operações, notificador do Telegram, dados de mercado e mais |
| [Roteiro](DETAILS.pt-BR.md#roadmap) | Próximos trabalhos |
| [Todos os inputs (em inglês)](../reference/inputs.md) | Cada input, seu valor padrão e o que faz |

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
