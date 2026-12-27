# ArkenAlpha: Detalhes técnicos

[Voltar à página principal](README.pt-BR.md)

<a id="how-it-works"></a>

## Como funciona

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#161922", "primaryTextColor": "#eceff6", "primaryBorderColor": "#e0b634", "lineColor": "#8e96aa", "edgeLabelBackground": "#282e40", "tertiaryTextColor": "#eceff6", "noteBkgColor": "#282e40", "noteTextColor": "#eceff6", "noteBorderColor": "#ff9f40", "labelBoxBkgColor": "#282e40", "transitionLabelColor": "#eceff6", "transitionColor": "#8e96aa", "stateLabelColor": "#eceff6", "labelBackgroundColor": "#282e40"}}}%%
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
  `passo x VolScale`, com `VolScale = sqrt(ATR atual / ATR médio de 500 velas)` limitado a 1-2: nunca menos que o seu input. O trailing usa os seus inputs na metade mais calma dos últimos 28 dias e cresce sozinho até x1,5 na mais agitada. O take profit **não** é escalado.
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

Contribuições para as ferramentas e a documentação são bem-vindas: leia [CONTRIBUTING.md](../../.github/CONTRIBUTING.md) e as
[decisões de arquitetura](../adr/README.md).

## Segurança

O EA não importa DLL nem faz chamadas de rede, nem mesmo para a licença. Seus arquivos locais e o log de Experts guardam
o estado da conta: mantenha-os locais e oculte os valores antes de compartilhar. Veja [SECURITY.md](../../.github/SECURITY.md).

<a id="roadmap"></a>

## Roteiro

| Prioridade | Trabalho |
|---|---|
| 1 | Conciliar o diário SQLite com o log de Experts numa cesta demo fechada |
| 2 | Criar uma base no Strategy Tester com ticks reais num terminal demo isolado |
| 3 | Verificar a fidelidade do simulador no mesmo período |
| 4 | Testar os controles de margem: margem insuficiente, picos de spread, fechamentos interrompidos e reinícios |
| 5 | Avaliar a robustez com parâmetros congelados em períodos não vistos, incluindo os períodos de perda |

[Voltar à página principal](README.pt-BR.md)

<a id="cockpit-guide"></a>

## Como ler o painel e as marcas do gráfico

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
