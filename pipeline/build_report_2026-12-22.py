#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""22/12/2026 Tuesday edition, on the Tuesday 22/12 ECB fixing (612 sessions).

Tuesday broke the euro's four-session 1.0704 base (fresh 9-month-low close
1.0690) and the desk arms a breakdown short for Wednesday's post-PCE/GDP
close only: entry ref 1.0690, stop 1.0754, target 1.0550, 1:2.19. The RBA
minutes (unanimous 4.85%, restrictive 'for a time') lifted AUD/USD a fourth
straight session — the open short breathes at -0.33R. UK Q3 GDP cut to 0.6%
passed unnoticed by a basing sterling. MoF warnings are fresh Tuesday
(Katayama/Mimura, MUFG ~70/100): JPY 2.5-sigma floors stay. PCE + final GDP
Wednesday 13:30 GMT gate everything else into Christmas.
"""
import json
import os
from datetime import datetime, timezone

BASE = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(BASE, "..", "docs", "index.html")
LEDGER = os.path.join(BASE, "..", "docs", "track-record.json")
NEWS = os.path.join(BASE, "..", "docs", "news.html")
SITEMAP = os.path.join(BASE, "..", "docs", "sitemap.xml")
VERIFY = os.path.join(BASE, "verify_all.py")

TS = datetime.now(timezone.utc).strftime("%d/%m/%Y %H:%M UTC")
OLD_TS = "21/12/2026 22:02 UTC"
BASIS = "612 sessions, 01/08/2024 to 22/12/2026"
BASIS_PT = "612 pregões, 01/08/2024 a 22/12/2026"

def pair(quote, bias, bias_type, pt, en):
    return {"quote": quote, "bias": bias, "biasType": bias_type, "pt": pt, "en": en}

EUR = pair("1.0690", "BAIXA", "bear",
    pt={
        "fundamental": "Edição de terça 22/12/2026, sobre a taxa de referência BCE/Frankfurter de terça 22/12/2026: o EUR/USD fechou em 1,0690, caindo -0,16% (-17 pips) a partir de 1,0707 — o PRIMEIRO fechamento sob a base 1,0704 e um NOVO fechamento de mínima de 9 meses (a anterior era 1,0704 de quarta 16/12, reimpressa na sexta). Quatro pregões pinados em 1,0704-1,0711 e a terça rompeu. A confirmação cai na quarta pós-evento: PCE de novembro + PIB final dos EUA às 13:30 GMT — núcleo +0,2% m/m esperado (antes +0,3%), 3,3% a/a (divisão 3,2-3,4), cheio ~3,7% (antes 3,8%) com a gasolina em queda; PIB final visto em 4,3% (inalterado); primeira leitura de inflação desde a alta do Fed em 9/12 a 4,00-4,25%, com ~83% de nova alta em janeiro precificada. A própria alta do BCE (+25 pb a 2,75%) vale a partir de quarta 23/12 — e o euro rompeu na véspera. O piso de 1,5σ20 é de 49 pips. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sob a SMA200 (1,1408) com a SMA50 (1,1010) abaixo dela — alinhamento de baixa pleno. A mínima de 10/20 pregões e de 9 meses é o próprio fechamento de terça: 1,0690. A máxima de 10 pregões é 1,0880 (09/12, dia do FOMC). A de 20 pregões é 1,0975 (26/11).",
        "support": "1,0600 (o redondo em céu aberto abaixo do rompimento).",
        "resistance": "1,0704 (a base rompida, 14 pips acima) e 1,0754 (o fechamento de segunda, a prateleira do stop).",
        "priceAction": "Terça rompeu a base de quatro pregões em 1,0704 com um fechamento de mínima de 9 meses — a perna do rompimento está impressa, a quarta pós-PCE decide.",
        "recommendation": "VENDA (SHORT) NO ROMPIMENTO",
        "trigger": "Fechamento de quarta 23/12 sob 1,0690 (o de terça — a confirmação, já pós-PCE + PIB final dos EUA das 13:30 GMT) — short no fechamento de quarta (ref de entrada 1,0690). Válido só no fechamento de 23/12, após o evento: sem confirmação na quarta, sem ticket — quinta é véspera de Natal e sexta é Natal.",
        "stop": "1,0754 (64 pips da ref de entrada 1,0690, acima da base rompida 1,0704-1,0711, do redondo 1,0750 e do fechamento de segunda; ≥ o piso de 49 pips de 1,5σ20) · risco sugerido ≤ 1% por operação.",
        "target": "1,0550 (140 pips, 1:2,19; céu aberto de mínima de 9 meses — sem estrutura de swing, Donchian ou SMA entre a entrada e o alvo; 1,0600 é só redondo de passagem).",
        "rr": "1:2.19",
        "rrValue": 55,
        "justification": "Baixa alinhada, rompimento impresso na mínima de 9 meses, confirmação válida só após o evento e geometria que paga 1:2,19 com stop estrutural. A janela de um dia filtra o falso rompimento; sem confirmação na quarta, reavaliar após o Natal."
    },
    en={
        "fundamental": "Tuesday 22/12/2026 edition, on the Tuesday 22/12/2026 ECB/Frankfurter reference rate: EUR/USD closed at 1.0690, down -0.16% (-17 pips) from 1.0707 — the FIRST close under the 1.0704 base and a NEW 9-month-low close (the prior one was Wednesday 16/12's 1.0704, reprinted Friday). Four sessions pinned at 1.0704-1.0711, then Tuesday broke. Confirmation falls on Wednesday post-event: November PCE + final US GDP at 13:30 GMT — core +0.2% m/m eyed (prior +0.3%), 3.3% y/y (split 3.2-3.4), headline ~3.7% (prior 3.8%) on falling gasoline; final GDP seen at 4.3% (unchanged); the first inflation read since the Fed's Dec-9 hike to 4.00-4.25%, with ~83% of a January hike priced. The ECB's own hike (+25bp to 2.75%) takes effect Wednesday Dec 23 — and the euro broke on the eve. The 1.5-sigma20 floor is 49 pips. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close under the SMA200 (1.1408) with the SMA50 (1.1010) below it — full bear alignment. The 10/20-day and 9-month low is Tuesday's close itself: 1.0690. The 10-day high is 1.0880 (Dec 9, FOMC day). The 20-day high is 1.0975 (Nov 26).",
        "support": "1.0600 (the round in open air under the breakdown).",
        "resistance": "1.0704 (the broken base, 14 pips above) and 1.0754 (Monday's close, the stop shelf).",
        "priceAction": "Tuesday broke the four-session 1.0704 base with a 9-month-low close — the breakdown leg is printed, Wednesday post-PCE decides.",
        "recommendation": "SELL (SHORT) ON BREAKOUT",
        "trigger": "Wednesday 23/12 close under 1.0690 (Tuesday's — the confirmation, post-US PCE + final GDP at 13:30 GMT) — short at the Wednesday close (entry ref 1.0690). Valid on the 23/12 close only, after the event: no Wednesday confirmation, no ticket — Thursday is Christmas Eve and Friday is Christmas.",
        "stop": "1.0754 (64 pips from the 1.0690 entry ref, over the broken 1.0704-1.0711 base, the 1.0750 round and Monday's close; >= the 49-pip 1.5-sigma20 floor) · suggested risk ≤ 1% per trade.",
        "target": "1.0550 (140 pips, 1:2.19; fresh 9-month-low air — no swing, Donchian or SMA structure between entry and target; 1.0600 is a round-number waypoint only).",
        "rr": "1:2.19",
        "rrValue": 55,
        "justification": "Aligned bear trend, breakdown printed on the 9-month low, confirmation valid only after the event, and geometry that pays 1:2.19 with a structural stop. The one-day window filters the false break; no Wednesday confirmation, reassess after Christmas."
    })

USDJPY = pair("161.68", "ALTA", "bull",
    pt={
        "fundamental": "Edição de terça 22/12/2026, sobre a taxa de referência BCE/Frankfurter de terça: o USD/JPY fechou em 161,68, subindo +0,04% (+6 pips) a partir de 161,62 — zerado no tape fino, com o spot rondando 161,70. O sermão do MoF é fresco de terça: Katayama prometeu 'ação decisiva se necessário', Mimura avisou que 'movimentos excessivos serão naturalmente corrigidos' e o índice de vulnerabilidade à intervenção do MUFG/BTMU marca ~70/100. O BoJ a 1,50% (7-2) está digerido e a perna do dólar olha a quarta: PCE + PIB final às 13:30 GMT, com ~83% de alta do Fed em janeiro no preço. O cruzamento dourado segura: SMA50 (159,39) sobre a SMA200 (159,29). Tape de terça: S&P ~7.318 (-0,42%), DXY ~106,1, ouro ~$3.610, 10Y ~5,00%, WTI ~$84,50 (+3%). O piso segue em 2,5σ20 (136 pips) com a retórica do MoF ativa. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sobre a SMA200 (159,29) com a SMA50 (159,39) acima dela — alinhamento de alta pleno (o cruzamento dourado). A máxima de 10/20 pregões é 162,04 (terça 15/12, o teto). A mínima de 10 pregões é 161,19 (quinta 17/12, o mergulho). A de 20 pregões é 159,26.",
        "support": "161,19 (a mínima do mergulho de quinta).",
        "resistance": "162,04 (o teto de 15/12 — a linha do MoF).",
        "priceAction": "Seis pips num dia de sermão do MoF e véspera de PCE: ninguém quer ser o primeiro a testar 162,04 antes dos dados.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Sem gatilho: a retração às SMAs (~159,30) está a 230+ pips e o rompimento sobre 162,04 corre para a linha do MoF com o PCE de quarta no caminho. Reavaliar após o evento.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "Mapa de alta com o preço pinado sob o teto e o MoF falando alto na véspera do PCE. Long aqui é aposta no dado, não ticket."
    },
    en={
        "fundamental": "Tuesday 22/12/2026 edition, on the Tuesday ECB/Frankfurter reference rate: USD/JPY closed at 161.68, up +0.04% (+6 pips) from 161.62 — flat on thin tape, with spot hovering 161.70. The MoF sermon is fresh from Tuesday: Katayama pledged 'decisive action if needed', Mimura warned 'excessive moves will naturally be corrected' and the MUFG/BTMU intervention-vulnerability index reads ~70/100. The BoJ at 1.50% (7-2) is digested and the dollar leg looks to Wednesday: PCE + final GDP at 13:30 GMT, with ~83% of a January Fed hike priced. The golden cross holds: SMA50 (159.39) over SMA200 (159.29). Tuesday's tape: S&P ~7,318 (-0.42%), DXY ~106.1, gold ~$3,610, 10Y ~5.00%, WTI ~$84.50 (+3%). The floor stays at 2.5-sigma20 (136 pips) with MoF rhetoric active. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close over the SMA200 (159.29) with the SMA50 (159.39) above it — full bull alignment (the golden cross). The 10/20-day high is 162.04 (Tuesday Dec 15, the ceiling). The 10-day low is 161.19 (Thursday Dec 17, the plunge). The 20-day low is 159.26.",
        "support": "161.19 (Thursday's plunge low).",
        "resistance": "162.04 (the Dec-15 ceiling — the MoF line).",
        "priceAction": "Six pips on a MoF-sermon day ahead of PCE: nobody wants to be first to test 162.04 before the data.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No trigger: the pullback to the SMAs (~159.30) sits 230+ pips away and a breakout over 162.04 runs into the MoF line with Wednesday's PCE in the way. Reassess after the event.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "Bull map with price pinned under the ceiling and the MoF loud ahead of PCE. A long here bets on the data, not a ticket."
    })

AUD = pair("0.6495", "BAIXA", "bear",
    pt={
        "fundamental": "Edição de terça 22/12/2026, sobre a taxa de referência BCE/Frankfurter de terça: o AUD/USD fechou em 0,6495, subindo +0,19% (+13 pips) a partir de 0,6483 — a quarta alta seguida (0,6440, 0,6468, 0,6483, 0,6495). A ata do RBA (terça 00:30 GMT, reunião de 7-8/12) segurou o aussie: manutenção unânime a 4,85% (máxima em 18 anos), 'mérito em esperar', restritivo 'por um tempo', altas e cortes em aberto para 2027 e inflação acima de 3% até o fim de 2027 — próxima decisão só em 9/2/2027. O ticket segue ABERTO a -0,33R não realizado (stop 0,6605 / alvo 0,6350, expira no fechamento de 30/12): 145 pips do alvo, 94 pips devolvidos desde a mínima 0,6401 de quarta, nenhum nível cruzado em fechamento. O PCE + PIB dos EUA de quarta 13:30 GMT travam qualquer dobra. O piso de 1,5σ20 é de 58 pips. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sob a SMA200 (0,6989) com a SMA50 (0,6762) abaixo dela — alinhamento de baixa pleno. A mínima de 10/20 pregões e de 9 meses é 0,6401 (quarta 16/12). A máxima de 10 pregões é 0,6591 (09/12). A de 20 pregões é 0,6668.",
        "support": "0,6401 (a mínima de 9 meses de quarta).",
        "resistance": "0,6500 (o redondo, 5 pips acima) e 0,6534 (a linha do rompimento de 11/12).",
        "priceAction": "Quatro altas seguidas somam 55 pips contra o short — a ata hawkish do RBA dá fôlego ao aussie, mas 0,6500 segura por enquanto.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Sem gatilho novo: o short de 15/12 segue aberto e o PCE de quarta trava a perna do dólar. Proteger o ticket — stop 0,6605, alvo 0,6350, expira 30/12.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "Um par, um ticket: o short aberto respira a -0,33R com a ata do RBA contra, e dobrar na véspera do PCE seria aposta dupla no mesmo dólar."
    },
    en={
        "fundamental": "Tuesday 22/12/2026 edition, on the Tuesday ECB/Frankfurter reference rate: AUD/USD closed at 0.6495, up +0.19% (+13 pips) from 0.6483 — the fourth straight gain (0.6440, 0.6468, 0.6483, 0.6495). The RBA minutes (Tuesday 00:30 GMT, Dec 7-8 meeting) held the Aussie up: unanimous hold at 4.85% (18-year high), 'merit in waiting', restrictive 'for a time', hikes and cuts open for 2027 and inflation above 3% into late 2027 — next decision only on Feb 9 2027. The ticket stays OPEN at -0.33R unrealized (stop 0.6605 / target 0.6350, expires at the 30/12 close): 145 pips off target, 94 pips handed back since Wednesday's 0.6401 low, neither level close-crossed. Wednesday's US PCE + GDP at 13:30 GMT gate any double. The 1.5-sigma20 floor is 58 pips. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close under the SMA200 (0.6989) with the SMA50 (0.6762) below it — full bear alignment. The 10/20-day and 9-month low is 0.6401 (Wednesday Dec 16). The 10-day high is 0.6591 (Dec 9). The 20-day high is 0.6668.",
        "support": "0.6401 (Wednesday's 9-month low).",
        "resistance": "0.6500 (the round, 5 pips above) and 0.6534 (the Dec-11 breakdown line).",
        "priceAction": "Four straight gains add 55 pips against the short — the hawkish RBA minutes give the Aussie air, but 0.6500 holds for now.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No fresh trigger: the Dec-15 short stays open and Wednesday's PCE gates the dollar leg. Protect the ticket — stop 0.6605, target 0.6350, expires 30/12.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "One pair, one ticket: the open short breathes at -0.33R with the RBA minutes against it, and doubling ahead of PCE would be a double bet on the same dollar."
    })

GBP = pair("1.2786", "BAIXA", "bear",
    pt={
        "fundamental": "Edição de terça 22/12/2026, sobre a taxa de referência BCE/Frankfurter de terça: o GBP/USD fechou em 1,2786, estável +0,00% (+0 pips) a partir de 1,2786 — zerado pelo segundo dia. Cinco pregões numa base de 36 pips (1,2760-1,2797): quarta 1,2760, quinta 1,2774, sexta 1,2797, segunda 1,2786, terça 1,2786. O PIB final do RU do 3T (terça 07:00 Londres) cortou a 0,6% (antes 0,7%; 2T inalterado em 0,5%; anual 1,8% ante 1,9%) — surpresa leve para baixo, e a libra nem ligou. A manutenção do BoE a 4,00% no 5-4 está digerida (próxima decisão 4/2); resta o PCE + PIB dos EUA de quarta 13:30 GMT. O piso de 1,5σ20 é de 60 pips. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sob a SMA200 (1,3349) com a SMA50 (1,3162) abaixo dela — alinhamento de baixa pleno. A mínima de 10/20 pregões e de 9 meses é 1,2760 (quarta 16/12), 3 pips abaixo. A máxima de 10 pregões é 1,3047 (09/12). A de 20 pregões é 1,3122.",
        "support": "1,2760 (a mínima de 9 meses de quarta, 3 pips abaixo).",
        "resistance": "1,2797 (o fechamento de sexta) e 1,2825 (o fechamento de terça 15/12).",
        "priceAction": "Cinco pregões assentados em 36 pips: nem o corte do PIB tirou a libra da base. Base sem gatilho.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Sem gatilho: nenhum fechamento sob 1,2760, e o PCE de quarta trava a perna do dólar. Reavaliar após o evento.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "Mapa de baixa com o preço colado na mínima e o calendário atravessado. Rompimento pede dois fechamentos — o segundo cairia na véspera de Natal."
    },
    en={
        "fundamental": "Tuesday 22/12/2026 edition, on the Tuesday ECB/Frankfurter reference rate: GBP/USD closed at 1.2786, flat +0.00% (+0 pips) from 1.2786 — unchanged for the second day. Five sessions in a 36-pip base (1.2760-1.2797): Wednesday 1.2760, Thursday 1.2774, Friday 1.2797, Monday 1.2786, Tuesday 1.2786. The UK Q3 final GDP (Tuesday 07:00 London) cut to 0.6% (prior 0.7%; Q2 unrevised at 0.5%; yearly 1.8% vs 1.9%) — a mild downside surprise, and sterling didn't care. The BoE's 4.00% hold in the 5-4 is digested (next decision Feb 4); only Wednesday's US PCE + GDP at 13:30 GMT is left. The 1.5-sigma20 floor is 60 pips. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close under the SMA200 (1.3349) with the SMA50 (1.3162) below it — full bear alignment. The 10/20-day and 9-month low is 1.2760 (Wednesday Dec 16), 3 pips below. The 10-day high is 1.3047 (Dec 9). The 20-day high is 1.3122.",
        "support": "1.2760 (Wednesday's 9-month low, 3 pips below).",
        "resistance": "1.2797 (Friday's close) and 1.2825 (Tuesday Dec-15's close).",
        "priceAction": "Five sessions based in 36 pips: not even the GDP cut moved sterling off the base. A base with no trigger.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No trigger: no close under 1.2760, and Wednesday's PCE gates the dollar leg. Reassess after the event.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "Bear map with price glued to the low and the calendar in the way. A breakdown needs two closes — the second would land on Christmas Eve."
    })

EURJPY = pair("172.84", "BAIXA", "bear",
    pt={
        "fundamental": "Edição de terça 22/12/2026, sobre a taxa de referência BCE/Frankfurter de terça: o EUR/JPY fechou em 172,84, caindo -0,12% (-21 pips) a partir de 173,05. A alta do BCE (+25 pb a 2,75%) vale a partir de quarta 23/12 — e o cruzado caiu na véspera, com o euro rompendo mínimas contra o dólar. O BoJ a 1,50% (7-2) está digerido e o MoF fala alto na terça (Katayama: ação decisiva; Mimura: excessos corrigidos; MUFG ~70/100). Os dois BCs do cruzado já decidiram; resta o Natal. O piso segue em 2,5σ20 (155 pips) com a retórica do MoF ativa e sem intervenção confirmada. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sob a SMA200 (181,70) com a SMA50 (175,46) abaixo dela — alinhamento de baixa pleno. A mínima de 10/20 pregões e de 9 meses é 172,65 (quinta 17/12), 19 pips abaixo. A máxima de 10/20 pregões é 175,37 (09/12).",
        "support": "172,65 (a mínima de 9 meses de quinta, 19 pips abaixo).",
        "resistance": "173,05 (o fechamento de segunda) e 173,42 (o fechamento de quarta 16/12).",
        "priceAction": "Devolveu 21 dos 40 pips de respiro de sexta e segunda: o fundo segue intacto, sem gatilho.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Sem gatilho: a 19 pips da mínima e com piso de 155 pips, não há short que caiba antes do Natal. Reavaliar em janeiro.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "Baixa alinhada, mas o piso de intervenção engole qualquer geometria no tape fino. Esperar é o ticket."
    },
    en={
        "fundamental": "Tuesday 22/12/2026 edition, on the Tuesday ECB/Frankfurter reference rate: EUR/JPY closed at 172.84, down -0.12% (-21 pips) from 173.05. The ECB hike (+25bp to 2.75%) takes effect Wednesday Dec 23 — and the cross fell on the eve, with the euro breaking lows against the dollar. The BoJ at 1.50% (7-2) is digested and the MoF talks loud on Tuesday (Katayama: decisive action; Mimura: excesses corrected; MUFG ~70/100). Both of the cross's central banks have decided; only Christmas is left. The floor stays at 2.5-sigma20 (155 pips) with MoF rhetoric active and no confirmed intervention. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close under the SMA200 (181.70) with the SMA50 (175.46) below it — full bear alignment. The 10/20-day and 9-month low is 172.65 (Thursday Dec 17), 19 pips below. The 10/20-day high is 175.37 (Dec 9).",
        "support": "172.65 (Thursday's 9-month low, 19 pips below).",
        "resistance": "173.05 (Monday's close) and 173.42 (Wednesday Dec-16's close).",
        "priceAction": "Gave back 21 of Friday and Monday's 40 pips of breathing room: the bottom holds, no trigger.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No trigger: 19 pips off the low with a 155-pip floor, no short fits before Christmas. Reassess in January.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "Aligned bear trend, but the intervention floor swallows any geometry on thin tape. Waiting is the ticket."
    })

GBPJPY = pair("206.72", "BAIXA", "bear",
    pt={
        "fundamental": "Edição de terça 22/12/2026, sobre a taxa de referência BCE/Frankfurter de terça: o GBP/JPY fechou em 206,72, subindo +0,04% (+8 pips) a partir de 206,64 — zerado pelo segundo dia. O PIB final do RU do 3T cortado a 0,6% (terça 07:00 Londres) passou batido; a manutenção dovish do BoE a 4,00% no 5-4 e o BoJ morno a 1,50% estão digeridos. O MoF fala alto na terça (Katayama/Mimura, MUFG ~70/100) sem intervenção confirmada. O piso segue em 2,5σ20: 216 pips — o maior da mesa. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sob a SMA200 (212,62) com a SMA50 (209,76) abaixo dela — alinhamento de baixa pleno. A mínima de 10/20 pregões e de 9 meses é 205,91 (quinta 17/12). A máxima de 10/20 pregões é 210,31 (09/12).",
        "support": "205,91 (a mínima de 9 meses de quinta).",
        "resistance": "206,73 (o fechamento de quarta 16/12) e 207,82 (o fechamento de terça 15/12).",
        "priceAction": "Dois dias zerados em 206,64-206,72 após o estalo de +75 de sexta: o cruzado dorme antes do Natal.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Sem gatilho: piso de 216 pips e tape morto até janeiro. Reavaliar após o Natal.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "O cruzado mais travado da mesa: baixa alinhada, piso gigante e zero evento tradeável até o ano novo."
    },
    en={
        "fundamental": "Tuesday 22/12/2026 edition, on the Tuesday ECB/Frankfurter reference rate: GBP/JPY closed at 206.72, up +0.04% (+8 pips) from 206.64 — flat for the second day. The UK Q3 final GDP cut to 0.6% (Tuesday 07:00 London) went unnoticed; the dovish BoE hold at 4.00% in the 5-4 and the muted BoJ at 1.50% are digested. The MoF talks loud on Tuesday (Katayama/Mimura, MUFG ~70/100) with no confirmed intervention. The floor stays at 2.5-sigma20: 216 pips — the widest on the desk. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close under the SMA200 (212.62) with the SMA50 (209.76) below it — full bear alignment. The 10/20-day and 9-month low is 205.91 (Thursday Dec 17). The 10/20-day high is 210.31 (Dec 9).",
        "support": "205.91 (Thursday's 9-month low).",
        "resistance": "206.73 (Wednesday Dec-16's close) and 207.82 (Tuesday Dec-15's close).",
        "priceAction": "Two flat days at 206.64-206.72 after Friday's +75 snap: the cross sleeps into Christmas.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No trigger: a 216-pip floor and dead tape into January. Reassess after Christmas.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "The desk's most gated cross: aligned bear trend, giant floor and zero tradeable event into the new year."
    })

DATA = {
    "EUR/USD": EUR, "USD/JPY": USDJPY, "AUD/USD": AUD,
    "GBP/USD": GBP, "EUR/JPY": EURJPY, "GBP/JPY": GBPJPY,
}
DRIVERS = {
    "EUR/USD": {
        "en": ["1.0690 breaks the 1.0704 base", "SHORT on Wed post-PCE close, R/R 2.19", "ECB hike takes effect Wed"],
        "pt": ["1,0690 rompe a base 1,0704", "VENDA no fechamento 4ª pós-PCE, R/R 2,19", "Alta do BCE vale a partir de 4ª"],
    },
    "USD/JPY": {
        "en": ["161.68 flat, MoF warnings fresh", "Golden cross holds, tape untradeable", "PCE Wed gates the long"],
        "pt": ["161,68 zerado, MoF em alerta", "Cruzamento dourado segura, tape inoperável", "PCE 4ª trava o long"],
    },
    "AUD/USD": {
        "en": ["0.6495, open short at minus 0.33R", "RBA minutes hold 4.85%, both ways open", "Expiry at the 30/12 close"],
        "pt": ["0,6495, short aberto a menos 0,33R", "Ata do RBA mantém 4,85%, tudo aberto", "Expira no fechamento de 30/12"],
    },
    "GBP/USD": {
        "en": ["1.2786 flat on GDP cut to 0.6%", "Five sessions basing 1.2760-1.2797", "PCE Wed gates the short"],
        "pt": ["1,2786 zerado com PIB a 0,6%", "Cinco pregões de base 1,2760-1,2797", "PCE 4ª trava o short"],
    },
    "EUR/JPY": {
        "en": ["172.84 down 21, both CBs done", "Floor 155 fits no ticket", "Christmas the only event left"],
        "pt": ["172,84 cai 21, BCs resolvidos", "Piso 155 não cabe em ticket", "Só resta o Natal"],
    },
    "GBP/JPY": {
        "en": ["206.72 flat, GDP miss shrugged", "Floor 216, widest on the desk", "No trigger into Christmas"],
        "pt": ["206,72 zerado, PIB ignorado", "Piso 216, o maior da mesa", "Sem gatilho até o Natal"],
    },
}

NEWS_ITEM_JS = r'''                {
                    date: "22/12/2026",
                    category: "macro",
                    impact: "high",
                    pairs: ["EUR/USD", "USD/JPY", "AUD/USD", "GBP/USD", "EUR/JPY", "GBP/JPY"],
                    pt: {
                        headline: "Edição de terça: euro rompe a base 1,0704 e arma short pós-PCE — ata do RBA mantém 4,85%, PIB britânico cortado a 0,6%",
                        summary: "Edição de terça 22/12/2026, sobre o fixing BCE/Frankfurter de terça (612 pregões). EUR/USD 1,0690 (−0,16%) rompeu a base de quatro pregões em 1,0704 com um novo fechamento de mínima de 9 meses — a mesa arma VENDA no fechamento de quarta sob 1,0690, já pós-PCE + PIB dos EUA (13:30 GMT), stop 1,0754, alvo 1,0550, 1:2,19. USD/JPY 161,68 (+0,04%) zerou com o MoF falando alto na terça (Katayama/Mimura, MUFG ~70/100); cruzamento dourado com o PCE de quarta no caminho. AUD/USD 0,6495 (+0,19%): quarta alta seguida na ata hawkish do RBA (unânime a 4,85%, restritivo 'por um tempo', próxima decisão 9/2) — short ABERTO a -0,33R, stop 0,6605, alvo 0,6350, expira 30/12. GBP/USD 1,2786 (+0,00%) zerado apesar do PIB final do 3T cortado a 0,6%; cinco pregões de base em 1,2760-1,2797. EUR/JPY 172,84 (−0,12%) caiu na véspera da alta do BCE valer (quarta); GBP/JPY 206,72 (+0,04%) zerado com piso de 216. Tape: S&P ~7.318 (−0,42%), DXY ~106,1, ouro ~$3.610, 10Y ~5,00%. Pela frente: PCE (núcleo +0,2% m/m esperado, 3,3% a/a) + PIB final (4,3% esperado) quarta 13:30 GMT, véspera de Natal quinta, Natal sexta.\",
                        take: "Um rompimento impresso, uma confirmação pendente: a mesa arma o short do euro para o fechamento de quarta pós-PCE e segura todo o resto até o Natal."
                    },
                    en: {
                        headline: "Tuesday edition: euro breaks the 1.0704 base and arms a post-PCE short — RBA minutes hold 4.85%, UK GDP cut to 0.6%",
                        summary: "Tuesday 22/12/2026 edition, on Tuesday's ECB/Frankfurter fixing (612 sessions). EUR/USD 1.0690 (−0.16%) broke the four-session 1.0704 base with a fresh 9-month-low close — the desk arms SELL on a Wednesday close under 1.0690, post-US PCE + GDP (13:30 GMT), stop 1.0754, target 1.0550, 1:2.19. USD/JPY 161.68 (+0.04%) went flat with the MoF loud on Tuesday (Katayama/Mimura, MUFG ~70/100); golden cross with Wednesday's PCE in the way. AUD/USD 0.6495 (+0.19%): fourth straight gain on the hawkish RBA minutes (unanimous at 4.85%, restrictive 'for a time', next decision Feb 9) — short OPEN at -0.33R, stop 0.6605, target 0.6350, expires 30/12. GBP/USD 1.2786 (+0.00%) flat despite the Q3 final GDP cut to 0.6%; five sessions basing at 1.2760-1.2797. EUR/JPY 172.84 (−0.12%) fell on the eve of the ECB hike taking effect (Wednesday); GBP/JPY 206.72 (+0.04%) flat with a 216 floor. Tape: S&P ~7,318 (−0.42%), DXY ~106.1, gold ~$3,610, 10Y ~5.00%. Ahead: PCE (core +0.2% m/m eyed, 3.3% y/y) + final GDP (4.3% eyed) Wednesday 13:30 GMT, Christmas Eve Thursday, Christmas Friday.\",
                        take: "One breakdown printed, one confirmation pending: the desk arms the euro short for Wednesday's post-PCE close and holds everything else through Christmas."
                    }
                },
'''

NEWS_CARD = r'''                <!-- News 22/12/2026: Tuesday edition; euro breaks 1.0704 base, post-PCE short armed; RBA minutes hold; UK GDP cut -->
                <article class="news-card">
                    <div class="news-card-top">
                        <span class="news-cat"><span class="lang-en">Macro Data</span><span class="lang-pt" style="display:none;">Dados Macro</span></span>
                        <span class="impact-badge high"><span class="lang-en">High Impact</span><span class="lang-pt" style="display:none;">Impacto Alto</span></span>
                        <span class="news-date">22/12/2026</span>
                    </div>
                    <h2 class="news-title">
                        <span class="lang-en">Tuesday edition: euro breaks the 1.0704 base and arms a post-PCE short — RBA minutes hold 4.85%, UK GDP cut to 0.6%</span>
                        <span class="lang-pt" style="display:none;">Edição de terça: euro rompe a base 1,0704 e arma short pós-PCE — ata do RBA mantém 4,85%, PIB britânico cortado a 0,6%</span>
                    </h2>
                    <p class="news-summary">
                        <span class="lang-en">Tuesday 22/12/2026 edition, on Tuesday's ECB/Frankfurter fixing (612 sessions). EUR/USD 1.0690 (−0.16%) broke the four-session 1.0704 base with a fresh 9-month-low close — the desk arms SELL on a Wednesday close under 1.0690, post-US PCE + GDP (13:30 GMT), stop 1.0754, target 1.0550, 1:2.19. USD/JPY 161.68 (+0.04%) went flat with the MoF loud on Tuesday (Katayama/Mimura, MUFG ~70/100); golden cross with Wednesday's PCE in the way. AUD/USD 0.6495 (+0.19%): fourth straight gain on the hawkish RBA minutes (unanimous at 4.85%, restrictive 'for a time', next decision Feb 9) — short OPEN at -0.33R, stop 0.6605, target 0.6350, expires 30/12. GBP/USD 1.2786 (+0.00%) flat despite the Q3 final GDP cut to 0.6%; five sessions basing at 1.2760-1.2797. EUR/JPY 172.84 (−0.12%) fell on the eve of the ECB hike taking effect (Wednesday); GBP/JPY 206.72 (+0.04%) flat with a 216 floor. Tape: S&P ~7,318 (−0.42%), DXY ~106.1, gold ~$3,610, 10Y ~5.00%. Ahead: PCE (core +0.2% m/m eyed, 3.3% y/y) + final GDP (4.3% eyed) Wednesday 13:30 GMT, Christmas Eve Thursday, Christmas Friday.</span>
                        <span class="lang-pt" style="display:none;">Edição de terça 22/12/2026, sobre o fixing BCE/Frankfurter de terça (612 pregões). EUR/USD 1,0690 (−0,16%) rompeu a base de quatro pregões em 1,0704 com um novo fechamento de mínima de 9 meses — a mesa arma VENDA no fechamento de quarta sob 1,0690, já pós-PCE + PIB dos EUA (13:30 GMT), stop 1,0754, alvo 1,0550, 1:2,19. USD/JPY 161,68 (+0,04%) zerou com o MoF falando alto na terça (Katayama/Mimura, MUFG ~70/100); cruzamento dourado com o PCE de quarta no caminho. AUD/USD 0,6495 (+0,19%): quarta alta seguida na ata hawkish do RBA (unânime a 4,85%, restritivo 'por um tempo', próxima decisão 9/2) — short ABERTO a -0,33R, stop 0,6605, alvo 0,6350, expira 30/12. GBP/USD 1,2786 (+0,00%) zerado apesar do PIB final do 3T cortado a 0,6%; cinco pregões de base em 1,2760-1,2797. EUR/JPY 172,84 (−0,12%) caiu na véspera da alta do BCE valer (quarta); GBP/JPY 206,72 (+0,04%) zerado com piso de 216. Tape: S&P ~7.318 (−0,42%), DXY ~106,1, ouro ~$3.610, 10Y ~5,00%. Pela frente: PCE (núcleo +0,2% m/m esperado, 3,3% a/a) + PIB final (4,3% esperado) quarta 13:30 GMT, véspera de Natal quinta, Natal sexta.</span>
                    </p>
                    <div class="news-take">
                        <span class="take-tag"><span class="lang-en">Desk take</span><span class="lang-pt" style="display:none;">Leitura da mesa</span></span>
                        <span class="lang-en">One breakdown printed, one confirmation pending: the desk arms the euro short for Wednesday's post-PCE close and holds everything else through Christmas.</span>
                        <span class="lang-pt" style="display:none;">Um rompimento impresso, uma confirmação pendente: a mesa arma o short do euro para o fechamento de quarta pós-PCE e segura todo o resto até o Natal.</span>
                    </div>
                    <div class="news-pairs">
                        <span class="np-label"><span class="lang-en">Watch</span><span class="lang-pt" style="display:none;">Acompanhar</span></span>
                        <a href="eur-usd.html" class="pair-link-chip">EUR/USD</a><a href="usd-jpy.html" class="pair-link-chip">USD/JPY</a><a href="aud-usd.html" class="pair-link-chip">AUD/USD</a><a href="gbp-usd.html" class="pair-link-chip">GBP/USD</a><a href="eur-jpy.html" class="pair-link-chip">EUR/JPY</a><a href="gbp-jpy.html" class="pair-link-chip">GBP/JPY</a>
                    </div>
                </article>

'''

NEW_CAL = '''                <div class="cal-cell">
                    <span class="cal-date">23/12</span>
                    <span class="cal-event"><span class="lang-en">US PCE + final GDP 13:30 GMT</span><span class="lang-pt" style="display:none;">PCE + PIB final EUA 13:30 GMT</span></span>
                    <div class="cal-meta"><span class="cal-impact high" aria-hidden="true"></span><span class="cal-cur">USD</span></div>
                </div>
                <div class="cal-cell">
                    <span class="cal-date">24/12</span>
                    <span class="cal-event"><span class="lang-en">Christmas Eve early close</span><span class="lang-pt" style="display:none;">Véspera de Natal, fecha cedo</span></span>
                    <div class="cal-meta"><span class="cal-impact low" aria-hidden="true"></span><span class="cal-cur">USD</span></div>
                </div>
                <div class="cal-cell">
                    <span class="cal-date">25/12</span>
                    <span class="cal-event"><span class="lang-en">Christmas, markets closed</span><span class="lang-pt" style="display:none;">Natal, mercados fechados</span></span>
                    <div class="cal-meta"><span class="cal-impact low" aria-hidden="true"></span><span class="cal-cur">USD</span></div>
                </div>
                <div class="cal-cell">
                    <span class="cal-date">28/12</span>
                    <span class="cal-event"><span class="lang-en">Markets reopen, thin tape</span><span class="lang-pt" style="display:none;">Mercados reabrem, tape fino</span></span>
                    <div class="cal-meta"><span class="cal-impact low" aria-hidden="true"></span><span class="cal-cur">USD</span></div>
                </div>'''

def rep(haystack, old, new, label):
    n = haystack.count(old)
    if n != 1:
        raise SystemExit("expected 1 %s, found %d" % (label, n))
    return haystack.replace(old, new, 1)

def main():
    print("STAMP", TS)
    with open(INDEX, encoding="utf-8") as f:
        idx = f.read()
    if idx.count(OLD_TS) != 4:
        raise SystemExit("expected 4 old timestamps, found %d" % idx.count(OLD_TS))
    idx = idx.replace(OLD_TS, TS)
    idx = rep(idx,
        'nextEvent: "RBA minutes Tue · PCE + GDP Wed · Christmas Fri"',
        'nextEvent: "PCE + GDP Wed · Christmas Eve Thu · Christmas Fri"',
        "nextEvent EN")
    idx = rep(idx,
        'nextEvent: "Ata do RBA 3ª · PCE + PIB 4ª · Natal 6ª"',
        'nextEvent: "PCE + PIB 4ª · Véspera 5ª · Natal 6ª"',
        "nextEvent PT")
    idx = rep(idx,
        "611 daily sessions (01/08/2024–21/12/2026)",
        "612 daily sessions (01/08/2024–22/12/2026)",
        "dataBasis EN")
    idx = rep(idx,
        "611 pregões (01/08/2024 a 21/12/2026)",
        "612 pregões (01/08/2024 a 22/12/2026)",
        "dataBasis PT")

    start = idx.find("        const forexData = {")
    end = idx.find("        /* ==========================================\n           B. Market metadata")
    if start < 0 or end < 0:
        raise SystemExit("forexData markers missing")
    idx = idx[:start] + "        const forexData = " + json.dumps(DATA, ensure_ascii=False, indent=4) + ";\n\n" + idx[end:]

    d0 = idx.find("        const dailyChanges = {")
    d1 = idx.find("        const macroDrivers = {")
    changes = {
        "EUR/USD": "-0.16%", "USD/JPY": "+0.04%", "AUD/USD": "+0.19%",
        "GBP/USD": "+0.00%", "EUR/JPY": "-0.12%", "GBP/JPY": "+0.04%",
    }
    idx = idx[:d0] + "        const dailyChanges = " + json.dumps(changes, ensure_ascii=False, indent=4) + ";\n\n" + idx[d1:]

    m0 = idx.find("        const macroDrivers = {")
    m1 = idx.find("        /* ==========================================\n           B2. News")
    if m0 < 0 or m1 < 0:
        raise SystemExit("macroDrivers markers missing")
    idx = idx[:m0] + "        const macroDrivers = " + json.dumps(DRIVERS, ensure_ascii=False, indent=4) + ";\n\n\n" + idx[m1:]

    needle = "            items: [\n"
    at = idx.find(needle)
    if at < 0:
        raise SystemExit("news items missing")
    idx = idx[:at + len(needle)] + NEWS_ITEM_JS + idx[at + len(needle):]
    if idx.count(TS) != 4:
        raise SystemExit("timestamp count %d" % idx.count(TS))
    s = idx.find("const forexData = {"); s2 = idx.find("{", s)
    e = idx.find("\n};", s) + len("\n};")
    parsed = json.loads(idx[s2:e][:-1].rstrip())
    assert list(parsed) == list(DATA)
    with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
        f.write(idx)
    print("index.html patched")

    with open(LEDGER, encoding="utf-8") as f:
        ledger = json.load(f)
    assert ledger["watching"] == [], "expected no watching tickets, found %r" % ledger["watching"]
    assert len(ledger["open"]) == 1 and ledger["open"][0]["pair"] == "AUD/USD"
    ticket = ledger["open"][0]
    assert ticket["entry"] == 0.64421 and ticket["stop"] == 0.6605 and ticket["target"] == 0.635
    # Resolution: Tue 22/12 close 0.64952 — neither 0.6605 nor 0.6350
    # close-crossed (5 sessions since the 15/12 entry) -> stays open.
    old_tail = ("Fri 0.64683 / Mon 0.64826 bounced on mixed AU jobs (+17.9k, full-time -41.8k) "
                "— neither level close-crossed, still open")
    new_tail = ("Fri 0.64683 / Mon 0.64826 bounced on mixed AU jobs (+17.9k, full-time -41.8k), "
                "Tue 0.64952 extended on the RBA minutes' hawkish hold (unanimous 4.85%, "
                "restrictive 'for a time') — neither level close-crossed, still open")
    assert ticket["note"].count(old_tail) == 1
    ticket["note"] = ticket["note"].replace(old_tail, new_tail)
    ledger["open"] = [ticket]
    ledger["watching"] = [{
        "pair": "EUR/USD",
        "reportDate": "22/12/2026",
        "direction": "short",
        "setup": "breakdown",
        "entry": 1.069,
        "stop": 1.0754,
        "target": 1.055,
        "plannedR": 2.19,
        "triggerRule": ("Tuesday 22/12 close 1.0690 under the 1.0704 base (Wed 16/12 and Fri 18/12 "
                        "9-month-low closes) followed by a Wednesday 23/12 confirming close under "
                        "Tuesday's (post-PCE/GDP, Wed 13:30 GMT) — entry = the Wednesday close "
                        "(ref 1.0690); void if Wednesday doesn't confirm (close at/above 1.0690): "
                        "Thursday is Christmas Eve and Friday is Christmas — no re-arm on dead tape; "
                        "only closes after the 22/12 report count; valid on the 23/12 close only"),
    }]
    ledger["meta"]["lastUpdated"] = "22/12/2026"
    with open(LEDGER, "w", encoding="utf-8", newline="\n") as f:
        json.dump(ledger, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("ledger: AUD/USD open rides (-0.33R); EUR/USD breakdown watching added")

    with open(NEWS, encoding="utf-8") as f:
        news = f.read()
    news = rep(news,
        "Market Wire · BoE Holds, ECB and BoJ Hike, AUD Short Fires",
        "Market Wire · Euro Breaks, RBA Holds, PCE Wednesday",
        "news kicker EN")
    news = rep(news,
        "Telégrafo da Mesa · BoE Mantém, BCE e BoJ Sobem, Short de AUD Dispara",
        "Telégrafo da Mesa · Euro Rompe, RBA Mantém, PCE Quarta",
        "news kicker PT")
    if news.count(OLD_TS) != 2:
        raise SystemExit("expected 2 news timestamps, found %d" % news.count(OLD_TS))
    news = news.replace(OLD_TS, TS)
    news = rep(news,
        "6 pairs · BoE 4.00% hold · ECB 2.75% · BoJ 1.50% · Christmas week",
        "6 pairs · EUR breakdown · RBA 4.85% hold · PCE + GDP Wed",
        "news meta EN")
    news = rep(news,
        "6 pares · BoE mantém 4,00% · BCE 2,75% · BoJ 1,50% · semana de Natal",
        "6 pares · rompimento do euro · RBA mantém 4,85% · PCE + PIB 4ª",
        "news meta PT")
    start = news.find('                <div class="cal-cell">')
    end = news.find("            </div>\n        </section>", start)
    if start < 0 or end < 0:
        raise SystemExit("calendar block missing")
    news = news[:start] + NEW_CAL + "\n" + news[end:]
    marker = "                <!-- News 21/12/2026:"
    if marker not in news:
        raise SystemExit("news marker missing")
    news = news.replace(marker, NEWS_CARD + marker, 1)
    with open(NEWS, "w", encoding="utf-8", newline="\n") as f:
        f.write(news)
    print("news.html patched")

    with open(SITEMAP, encoding="utf-8") as f:
        sm = f.read()
    n = sm.count("2026-12-21")
    if n != 9:
        raise SystemExit("expected 9 sitemap dates, found %d" % n)
    sm = sm.replace("2026-12-21", "2026-12-22")
    with open(SITEMAP, "w", encoding="utf-8", newline="\n") as f:
        f.write(sm)
    print("sitemap patched")

    with open(VERIFY, encoding="utf-8") as f:
        v = f.read()
    v = rep(v, 'TODAY_TS = "21/12/2026 22:02 UTC"', 'TODAY_TS = "%s"' % TS, "verify TODAY_TS")
    v = rep(v,
        'TODAY_DATE = "21/12/2026"  # report edition: 21/12/2026, on the 21/12/2026 basis session',
        'TODAY_DATE = "22/12/2026"  # report edition: 22/12/2026, on the 22/12/2026 basis session',
        "verify TODAY_DATE")
    v = rep(v,
        'TICKER = [("EUR/USD","+0.03%"),("USD/JPY","+0.07%"),("AUD/USD","+0.22%"),\n'
        '          ("GBP/USD","-0.09%"),("EUR/JPY","+0.10%"),("GBP/JPY","-0.01%")]',
        'TICKER = [("EUR/USD","-0.16%"),("USD/JPY","+0.04%"),("AUD/USD","+0.19%"),\n'
        '          ("GBP/USD","+0.00%"),("EUR/JPY","-0.12%"),("GBP/JPY","+0.04%")]',
        "verify TICKER")
    with open(VERIFY, "w", encoding="utf-8", newline="\n") as f:
        f.write(v)
    print("verify constants patched")

if __name__ == "__main__":
    main()
