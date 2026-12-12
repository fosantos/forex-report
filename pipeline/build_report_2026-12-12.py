#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12/12/2026 Saturday week-ahead edition, on the Friday 11/12 ECB fixing
(605 sessions — no weekend session, so all levels are Friday's).

The US leg spent itself: weak payrolls (-6k), a hawkish FOMC hike to
4.00-4.25% and an in-line CPI (3.7%, core 2.9%) with the DXY at a 21-month
high left EUR/USD 19 pips and GBP/USD 8 pips over their 9-month lows, while
AUD/USD sank to a fresh 9-month-low close. Next week belongs to everyone
else: China data + UK labour Tue, UK CPI Wed, AU jobs + BoE + ECB Thu, BoJ
Fri. The Aussie is the only pair with no central bank in the way, so it
gets the breakdown ticket (Mon close under 0.6534 confirmed Tue post-China);
the other five stay on WAIT.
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
OLD_TS = "28/11/2026 09:58 UTC"
BASIS = "605 sessions, 01/08/2024 to 11/12/2026"
BASIS_PT = "605 pregões, 01/08/2024 a 11/12/2026"

def pair(quote, bias, bias_type, pt, en):
    return {"quote": quote, "bias": bias, "biasType": bias_type, "pt": pt, "en": en}

EUR = pair("1.0820", "BAIXA", "bear",
    pt={
        "fundamental": "Edição de sábado 12/12/2026, sobre a taxa de referência BCE/Frankfurter de sexta 11/12/2026 (sem pregão no fim de semana): o EUR/USD fechou a sexta em 1,0820, caindo -0,32% (-35 pips) a partir de 1,0855. A semana foi toda da perna americana: o payroll de sexta 04/12 (-6 mil vagas, contra +90 mil esperadas, desemprego 4,0%) imprimiu a mínima de 9 meses em 1,0801; o FOMC de quarta subiu +25 pb para 4,00-4,25% com dots hawkish e repicou o par a 1,0880; o CPI de quinta (-0,1% m/m, 3,7% a/a, núcleo 2,9%) somado ao DXY na máxima de 21 meses em 105,6 devolveu tudo — sexta fechou 19 pips acima da mínima, sem nenhum segundo fechamento sob 1,0801. O BCE decide quinta 17/12 às 13:15 UTC (depósito 2,50%, +25 pb esperados para 2,75%): vender euro a dias de uma alta precificada do próprio BCE briga com o filtro de eventos. O piso de 1,5σ20 é de 51 pips. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sob a SMA200 (1,1439) com a SMA50 (1,1078) abaixo dela — alinhamento de baixa pleno. A mínima de 10/20 pregões e de 9 meses segue 1,0801 (04/12, dia do payroll), 19 pips abaixo. A máxima de 10 pregões é 1,0907 (01/12). A de 20 pregões é 1,1014 (16/11), colada na Fib 78,6% em 1,1014.",
        "support": "1,0801 (a mínima de 9 meses, 19 pips abaixo) e 1,0750.",
        "resistance": "1,0855 (o fechamento de quinta, 35 pips acima) e 1,0907 (a máxima de 10 pregões).",
        "priceAction": "Payroll imprimiu a mínima, FOMC repicou a 1,0880, CPI + DXY devolveram a 19 pips da mínima. Nenhum rompimento confirmado; o BCE decide quinta. Sem ticket.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Nenhum gatilho impresso: sexta fechou 19 pips sobre a mínima de 9 meses. Um short pede dois fechamentos sob 1,0801 — e a confirmação cairia na véspera do BCE, contra uma alta precificada do euro. Sem gatilho novo — reavaliar depois do BCE de quinta.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "O mapa é de baixa, mas a perna americana da semana se esgotou e a europeia decide quinta. Vender a mínima antes do próprio BCE não é ticket."
    },
    en={
        "fundamental": "Saturday 12/12/2026 edition, on the Friday 11/12/2026 ECB/Frankfurter reference rate (no weekend fixing): EUR/USD closed Friday at 1.0820, down -0.32% (-35 pips) from 1.0855. The week belonged to the US leg: Friday's payrolls (Dec 4: -6k jobs vs +90k eyed, unemployment 4.0%) printed the 9-month low at 1.0801; Wednesday's FOMC (+25bp to 4.00-4.25% with hawkish dots) bounced the pair to 1.0880; Thursday's CPI (-0.1% m/m, 3.7% y/y, core 2.9%) plus the DXY's 21-month high at 105.6 handed it all back — Friday closed 19 pips over the low, with no second close under 1.0801. The ECB decides Thursday Dec 17 at 13:15 UTC (deposit 2.50%, +25bp eyed to 2.75%): shorting the euro days before a priced hike from its own central bank fights the event filter. The 1.5-sigma20 floor is 51 pips. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close under the SMA200 (1.1439) with the SMA50 (1.1078) below it — full bear alignment. The 10/20-day and 9-month low is still 1.0801 (Dec 4, payrolls day), 19 pips below. The 10-day high is 1.0907 (Dec 1). The 20-day high is 1.1014 (Nov 16), pinned to the 78.6% Fib at 1.1014.",
        "support": "1.0801 (the 9-month low, 19 pips below) and 1.0750.",
        "resistance": "1.0855 (Thursday's close, 35 pips above) and 1.0907 (the 10-day high).",
        "priceAction": "Payrolls printed the low, the FOMC bounced it to 1.0880, CPI + DXY handed it back to 19 pips off the low. No confirmed breakdown; the ECB decides Thursday. No ticket.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No trigger printed: Friday closed 19 pips over the 9-month low. A short needs two closes under 1.0801 — and the confirmation would land on ECB eve, into a priced euro hike. No new trigger — reassess after Thursday's ECB.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "The map is bearish, but the week's US leg is spent and the European leg decides Thursday. Shorting the low into its own central bank is not a ticket."
    })

USDJPY = pair("161.20", "NEUTRO", "neutral",
    pt={
        "fundamental": "Edição de sábado 12/12/2026, sobre a taxa de referência BCE/Frankfurter de sexta 11/12/2026 (sem pregão no fim de semana): o USD/JPY fechou a sexta cravado em 161,20, estável (+0,00%, 0 pips) — 16 pips sob a máxima de 10/20 pregões em 161,36 (02/12). A espetada de quinta no spot (161,74, topo de 4 meses no dia do CPI) encontrou a escalada verbal: Katayama repetiu que o Japão 'não hesitará em agir com decisão' e que Washington e Tóquio concordam que moeda desvalorizada é indesejável, com Mimura junto — e o MoF já havia informado zero intervenção de 29/10 a 26/11. Duas intervenções em 2026 saíram depois que 160,00 cedeu, a zona 162-163 é o limite do perigo e a operação conjunta de julho saiu perto de 163: o risco de intervenção segue ATIVO e o piso segue em 2,5σ20 (154 pips). O BoJ decide sexta 18/12 (1,25%, alta para 1,50% amplamente precificada) depois de um FOMC hawkish (4,00-4,25%). Fechamento sobre a SMA200 (159,16) com a SMA50 (158,91) abaixo dela: mapa MISTO. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento acima da SMA200 (159,16) com a SMA50 (158,91) abaixo dela — MISTO, sem alinhamento. A máxima de 10/20 pregões é 161,36 (02/12), 16 pips acima, 4 pips sob a Fib 23,6% em 161,40. A mínima de 10 pregões é 159,64 (30/11); a de 20 é 158,64 (20/11). O intervalo de 9 meses segue 163,91/153,27.",
        "support": "160.00 (o redondo, 120 pips abaixo) e 159,16 (a SMA200).",
        "resistance": "161.36 (a máxima de 10/20 pregões, 16 pips acima) e 162,00.",
        "priceAction": "Quinta espetou 161,74 no CPI e apanhou o sermão do MoF; sexta zerou no fixing, 16 pips sob o topo. Mapa misto, BoJ sexta. Sem ticket.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Nenhum rompimento impresso: 161,36 trava o topo, 159,64 segura o fundo. O mapa misto pede um fechamento além de um deles — comprar o teto sob ameaça de intervenção antes do BoJ, ou vender o fundo contra o dólar pós-FOMC, brigam com o manual. Sem gatilho.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "O par dormiu no topo com o MoF acordado e o BoJ na sexta. Mapa misto sob intervenção não gera ticket."
    },
    en={
        "fundamental": "Saturday 12/12/2026 edition, on the Friday 11/12/2026 ECB/Frankfurter reference rate (no weekend fixing): USD/JPY closed Friday dead flat at 161.20 (+0.00%, 0 pips) — 16 pips under the 10/20-day high at 161.36 (Dec 2). Thursday's spot spike (161.74, a 4-month high on CPI day) met the verbal escalation: Katayama repeated Japan 'won't hesitate to take decisive action' and that Washington and Tokyo agree an undervalued currency is undesirable, with Mimura alongside — and the MoF had already reported zero intervention from Oct 29 to Nov 26. Two 2026 interventions came after 160.00 gave way, the 162-163 zone is the danger line and July's joint operation went near 163: intervention risk stays ACTIVE and the floor stays at 2.5-sigma20 (154 pips). The BoJ decides Friday Dec 18 (1.25%, a hike to 1.50% widely priced) after a hawkish FOMC (4.00-4.25%). Close over the SMA200 (159.16) with the SMA50 (158.91) below it: MIXED map. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close above the SMA200 (159.16) with the SMA50 (158.91) below it — MIXED, neither alignment. The 10/20-day high is 161.36 (Dec 2), 16 pips above, 4 pips under the 23.6% Fib at 161.40. The 10-day low is 159.64 (Nov 30); the 20-day low is 158.64 (Nov 20). The 9-month range is still 163.91/153.27.",
        "support": "160.00 (the round, 120 pips below) and 159.16 (the SMA200).",
        "resistance": "161.36 (the 10/20-day high, 16 pips above) and 162.00.",
        "priceAction": "Thursday spiked to 161.74 on CPI and caught the MoF sermon; Friday printed flat, 16 pips under the top. Mixed map, BoJ Friday. No ticket.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No breakout has printed: 161.36 caps the top, 159.64 holds the bottom. The mixed map needs a close beyond one of them — buying the cap under intervention threat into the BoJ, or selling the bottom against the post-FOMC dollar, both fight the rulebook. No trigger.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "The pair slept at the top with the MoF awake and the BoJ on Friday. A mixed map under intervention writes no tickets."
    })

AUD = pair("0.6533", "BAIXA", "bear",
    pt={
        "fundamental": "Edição de sábado 12/12/2026, sobre a taxa de referência BCE/Frankfurter de sexta 11/12/2026 (sem pregão no fim de semana): o AUD/USD fechou a sexta em 0,6533, caindo -0,78% (-51 pips) a partir de 0,6585 — um NOVO fechamento de mínima de 9 meses (a anterior era 0,6570 de 25/11). O RBA manteve 4,85% por unanimidade na terça 08/12 (próxima decisão só em 09/02/2027) com Bullock mantendo o risco de aperto vivo; o CPI de outubro (4,9%) está digerido. A perna do dólar esgotou o calendário: payroll fraco (-6 mil), FOMC hawkish (4,00-4,25%) e CPI em linha (3,7%, núcleo 2,9%) já passaram. Restam dois dados: a atividade de novembro da China na terça às 02:00 UTC (após o outubro fraco: indústria 4,8%, varejo 0,4%) e o emprego australiano de novembro na quinta às 00:30 UTC (+25 mil esperados, outubro -43,5 mil, desemprego 4,9%). É o único par da semana sem decisão de banco central no caminho — e o short pede dois fechamentos sob 0,6534 com a confirmação na terça, pós-China e 35h antes do emprego australiano. O piso de 1,5σ20 é de 54 pips. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sob a SMA200 (0,7010) com a SMA50 (0,6833) abaixo dela — alinhamento de baixa pleno. A mínima de 10/20 pregões e de 9 meses é o próprio fechamento de sexta: 0,6533 (11/12). A máxima de 10 pregões é 0,6649 (01/12). A de 20 pregões é 0,6757 (16/11).",
        "support": "0.6500 (o redondo em céu aberto abaixo do rompimento) e 0,6534 (o fechamento de sexta — a linha do rompimento).",
        "resistance": "0.6585 (o fechamento de quinta, 51 pips acima) e 0,6600 (o redondo que coroa a prateleira do stop).",
        "priceAction": "Sexta afundou 51 pips e fechou na mínima de 9 meses — o rompimento está impresso, falta a confirmação. RBA resolvido, China terça, emprego quinta. Ticket de venda no rompimento.",
        "recommendation": "VENDA (SHORT) NO ROMPIMENTO",
        "trigger": "Fechamento de segunda 14/12 sob 0,6534 (a perna do rompimento) seguido de fechamento de terça 15/12 sob o de segunda (a confirmação, já pós-dado da China das 02:00 UTC) — short no fechamento de terça (ref de entrada 0,6520). Anulado se o rompimento começar na terça ou depois: a confirmação de quarta cairia dentro da janela de 24h do emprego australiano (quinta 00:30 UTC). Válido só nos fechamentos de 14-15/12.",
        "stop": "0,6605 (85 pips da ref de entrada 0,6520, acima da prateleira 0,6578-0,6592 e do redondo 0,6600; ≥ o piso de 54 pips de 1,5σ20) · risco sugerido ≤ 1% por operação.",
        "target": "0,6350 (170 pips, 1:2,00; céu aberto de mínima de 9 meses — sem estrutura de swing, Donchian ou SMA entre a entrada e o alvo; 0,6500/0,6400 são só redondos de passagem).",
        "rr": "1:2.00",
        "rrValue": 50,
        "justification": "Baixa alinhada, rompimento impresso na mínima de 9 meses, sem BC no caminho e geometria que paga 1:2 com stop estrutural. A confirmação dupla filtra o falso rompimento; a janela expira antes do emprego australiano."
    },
    en={
        "fundamental": "Saturday 12/12/2026 edition, on the Friday 11/12/2026 ECB/Frankfurter reference rate (no weekend fixing): AUD/USD closed Friday at 0.6533, down -0.78% (-51 pips) from 0.6585 — a NEW 9-month-low close (the prior one was 0.6570 on Nov 25). The RBA held 4.85% unanimously on Tuesday Dec 8 (next decision only on Feb 9 2027) with Bullock keeping tightening risk alive; October CPI (4.9%) is digested. The dollar leg exhausted the calendar: weak payrolls (-6k), a hawkish FOMC (4.00-4.25%) and an in-line CPI (3.7%, core 2.9%) all passed. Two data points remain: China's November activity Tuesday at 02:00 UTC (after a soft October: industry 4.8%, retail 0.4%) and Australia's November jobs Thursday at 00:30 UTC (+25k eyed, October -43.5k, unemployment 4.9%). It is the week's only pair with no central-bank decision in the way — and the short needs two closes under 0.6534 with the confirmation on Tuesday, post-China and 35h before AU jobs. The 1.5-sigma20 floor is 54 pips. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close under the SMA200 (0.7010) with the SMA50 (0.6833) below it — full bear alignment. The 10/20-day and 9-month low is Friday's close itself: 0.6533 (Dec 11). The 10-day high is 0.6649 (Dec 1). The 20-day high is 0.6757 (Nov 16).",
        "support": "0.6500 (the round in open air under the breakdown) and 0.6534 (Friday's close — the breakdown line).",
        "resistance": "0.6585 (Thursday's close, 51 pips above) and 0.6600 (the round crowning the stop shelf).",
        "priceAction": "Friday sank 51 pips and closed on the 9-month low — the breakdown is printed, the confirmation is missing. RBA resolved, China Tuesday, jobs Thursday. Short-on-breakdown ticket.",
        "recommendation": "SELL (SHORT) ON BREAKOUT",
        "trigger": "Monday 14/12 close under 0.6534 (the breakdown leg) followed by a Tuesday 15/12 close under Monday's (the confirmation, post-China-data at 02:00 UTC) — short at the Tuesday close (entry ref 0.6520). Void if the breakdown starts Tuesday or later: a Wednesday confirmation would land inside the AU-jobs (Thu 00:30 UTC) 24h window. Valid on the 14-15/12 closes only.",
        "stop": "0.6605 (85 pips from the 0.6520 entry ref, over the 0.6578-0.6592 congestion shelf and the 0.6600 round; >= the 54-pip 1.5-sigma20 floor) · suggested risk ≤ 1% per trade.",
        "target": "0.6350 (170 pips, 1:2.00; fresh 9-month-low air — no swing, Donchian or SMA structure between entry and target; 0.6500/0.6400 are round-number waypoints only).",
        "rr": "1:2.00",
        "rrValue": 50,
        "justification": "Aligned bear trend, breakdown printed on the 9-month low, no central bank in the way, and geometry that pays 1:2 with a structural stop. The double confirmation filters the false break; the window expires before AU jobs."
    })

GBP = pair("1.2957", "BAIXA", "bear",
    pt={
        "fundamental": "Edição de sábado 12/12/2026, sobre a taxa de referência BCE/Frankfurter de sexta 11/12/2026 (sem pregão no fim de semana): o GBP/USD fechou a sexta em 1,2957, caindo -0,43% (-55 pips) a partir de 1,3013 — 8 pips acima da mínima de 9 meses em 1,2949 (sexta 04/12, dia do payroll). A libra copiou o euro a semana inteira: mínima no payroll fraco (-6 mil), repique no FOMC hawkish (+25 pb para 4,00-4,25%, topo de fechamento 1,3047 na quarta) e devolução no CPI (3,7%, núcleo 2,9%) com o DXY na máxima de 21 meses em 105,6. Agora é a vez dela: mercado de trabalho britânico na terça, CPI do Reino Unido na quarta às 07:00 de Londres e BoE na quinta às 12:00 UTC (Bank Rate 4,00%, +25 pb esperados para 4,25%). Um short pede dois fechamentos sob 1,2949 — a confirmação mais cedo sai na terça, dentro da janela de 24h do CPI de quarta, contra uma alta precificada da libra. O piso de 1,5σ20 é de 53 pips. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sob a SMA200 (1,3369) com a SMA50 (1,3222) abaixo dela — alinhamento de baixa pleno. A mínima de 10/20 pregões e de 9 meses segue 1,2949 (04/12, dia do payroll), 8 pips abaixo. A máxima de 10 pregões é 1,3056 (01/12). A de 20 pregões é 1,3198 (16/11).",
        "support": "1,2949 (a mínima de 9 meses, 8 pips abaixo) e 1,2900.",
        "resistance": "1,3013 (o fechamento de quinta, 55 pips acima) e 1,3056 (a máxima de 10 pregões).",
        "priceAction": "Sexta devolveu 55 pips e estacionou 8 pips sobre a mínima. CPI quarta e BoE quinta mandam na libra. Sem ticket.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Nenhum gatilho impresso: sexta fechou 8 pips sobre a mínima de 9 meses, sem rompimento. Um short pede dois fechamentos sob 1,2949 — a confirmação cairia na janela do CPI de quarta, contra a alta precificada do BoE. Sem gatilho novo — reavaliar depois do BoE de quinta.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "A libra dormiu colada na mínima com os dois eventos dela na semana. Vender o colchão antes do CPI e do BoE não é ticket."
    },
    en={
        "fundamental": "Saturday 12/12/2026 edition, on the Friday 11/12/2026 ECB/Frankfurter reference rate (no weekend fixing): GBP/USD closed Friday at 1.2957, down -0.43% (-55 pips) from 1.3013 — 8 pips above the 9-month low at 1.2949 (Friday Dec 4, payrolls day). Sterling copied the euro all week: low on weak payrolls (-6k), bounce on the hawkish FOMC (+25bp to 4.00-4.25%, closing high 1.3047 Wednesday) and fade on CPI (3.7%, core 2.9%) with the DXY at a 21-month high of 105.6. Now it is her turn: UK labour data Tuesday, UK CPI Wednesday at 07:00 London and the BoE Thursday at 12:00 UTC (Bank Rate 4.00%, +25bp eyed to 4.25%). A short needs two closes under 1.2949 — the earliest confirmation lands Tuesday, inside Wednesday CPI's 24h window, into a priced sterling hike. The 1.5-sigma20 floor is 53 pips. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close under the SMA200 (1.3369) with the SMA50 (1.3222) below it — full bear alignment. The 10/20-day and 9-month low is still 1.2949 (Dec 4, payrolls day), 8 pips below. The 10-day high is 1.3056 (Dec 1). The 20-day high is 1.3198 (Nov 16).",
        "support": "1.2949 (the 9-month low, 8 pips below) and 1.2900.",
        "resistance": "1.3013 (Thursday's close, 55 pips above) and 1.3056 (the 10-day high).",
        "priceAction": "Friday handed back 55 pips and parked 8 pips over the low. Wednesday's CPI and Thursday's BoE own sterling. No ticket.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No trigger printed: Friday closed 8 pips over the 9-month low, no breakdown. A short needs two closes under 1.2949 — the confirmation would land inside Wednesday CPI's window, into the priced BoE hike. No new trigger — reassess after Thursday's BoE.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "Sterling slept glued to the low with both of its events this week. Shorting the mattress into CPI and the BoE is not a ticket."
    })

EURJPY = pair("174.42", "BAIXA", "bear",
    pt={
        "fundamental": "Edição de sábado 12/12/2026, sobre a taxa de referência BCE/Frankfurter de sexta 11/12/2026 (sem pregão no fim de semana): o EUR/JPY fechou a sexta em 174,42, caindo -0,32% (-56 pips) a partir de 174,98 — 81 pips acima da mínima de 9 meses em 173,61 (quinta 03/12). O cruzado passou a semana espremido entre dois BCs hawkish: o BCE decide quinta 17/12 às 13:15 UTC (depósito 2,50%, +25 pb esperados para 2,75%) e o BoJ decide sexta 18/12 (1,25%, alta para 1,50% amplamente precificada) — os dois lados do cruzado decidem em 48 horas. A escalada verbal do MoF na quinta (Katayama + Mimura, após o spot espetar 161,74 no USD/JPY) mantém o risco de intervenção ATIVO: o piso segue em 2,5σ20 (192 pips) — um stop legal daqui cruza 176,00 e a SMA50 em 176,02. Alinhamento de baixa, sem geometria operável. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sob a SMA200 (182,05) com a SMA50 (176,02) abaixo dela — alinhamento de baixa pleno. A mínima de 10/20 pregões e de 9 meses segue 173,61 (03/12), 81 pips abaixo. A máxima de 10 pregões é 175,37 (09/12, dia do FOMC). A de 20 pregões é 175,84 (19/11).",
        "support": "173.61 (a mínima de 10/20 pregões e de 9 meses, 81 pips abaixo).",
        "resistance": "174.98 (o fechamento de quinta, 56 pips acima), com a SMA50 em 176,02.",
        "priceAction": "Sexta devolveu 56 pips e segue 81 fora da mínima. BCE quinta, BoJ sexta, piso 192. Sem ticket.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Nenhum rompimento por perto: sexta fechou 81 pips sobre 173,61, e o piso de 192 pips não cabe em nenhum short daqui. BCE e BoJ decidem em 48 horas. Sem gatilho — reavaliar depois do BoJ de sexta.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "O cruzado encara os dois BCs dele em dois dias com o MoF acordado. Não há gatilho que sobreviva aos dois."
    },
    en={
        "fundamental": "Saturday 12/12/2026 edition, on the Friday 11/12/2026 ECB/Frankfurter reference rate (no weekend fixing): EUR/JPY closed Friday at 174.42, down -0.32% (-56 pips) from 174.98 — 81 pips above the 9-month low at 173.61 (Thursday Dec 3). The cross spent the week squeezed between two hawkish central banks: the ECB decides Thursday Dec 17 at 13:15 UTC (deposit 2.50%, +25bp eyed to 2.75%) and the BoJ decides Friday Dec 18 (1.25%, a hike to 1.50% widely priced) — both sides of the cross decide inside 48 hours. Thursday's MoF verbal escalation (Katayama + Mimura, after spot spiked to 161.74 in USD/JPY) keeps intervention risk ACTIVE: the floor stays at 2.5-sigma20 (192 pips) — a legal stop from here crosses 176.00 and the SMA50 at 176.02. Bear alignment, no tradeable geometry. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close under the SMA200 (182.05) with the SMA50 (176.02) below it — full bear alignment. The 10/20-day and 9-month low is still 173.61 (Dec 3), 81 pips below. The 10-day high is 175.37 (Dec 9, FOMC day). The 20-day high is 175.84 (Nov 19).",
        "support": "173.61 (the 10/20-day and 9-month low, 81 pips below).",
        "resistance": "174.98 (Thursday's close, 56 pips above), with the SMA50 at 176.02.",
        "priceAction": "Friday handed back 56 pips and sits 81 off the low. ECB Thursday, BoJ Friday, floor 192. No ticket.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No breakdown is near: Friday closed 81 pips over 173.61, and the 192-pip floor fits no short from here. The ECB and BoJ decide inside 48 hours. No trigger — reassess after Friday's BoJ.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "The cross faces both of its central banks in two days with the MoF awake. There is no trigger that survives both."
    })

GBPJPY = pair("208.87", "BAIXA", "bear",
    pt={
        "fundamental": "Edição de sábado 12/12/2026, sobre a taxa de referência BCE/Frankfurter de sexta 11/12/2026 (sem pregão no fim de semana): o GBP/JPY fechou a sexta em 208,87, caindo -0,43% (-89 pips) a partir de 209,76 — 91 pips acima da mínima de 20 pregões em 207,96 (23/11), com a mínima de 9 meses em 207,91 (09/09) logo abaixo. É o par mais travado da semana: CPI britânico na quarta às 07:00 de Londres, BoE na quinta às 12:00 UTC (4,00%, +25 pb esperados para 4,25%) e BoJ na sexta (1,25%, alta para 1,50% amplamente precificada) — três eventos top em três dias. A escalada verbal do MoF na quinta mantém o piso em 2,5σ20: 240 pips — um stop legal daqui cruza 210,00, a SMA50 em 210,09 e a máxima de 10 pregões em 210,31 (colada na Fib 78,6% em 210,31). Alinhamento de baixa, sem geometria operável. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sob a SMA200 (212,77) e sob a SMA50 (210,09), com a SMA50 sob a SMA200 — alinhamento de baixa pleno. A mínima de 20 pregões é 207,96 (23/11), 91 pips abaixo; a mínima de 9 meses é 207,91 (09/09). A máxima de 10 pregões é 210,31 (09/12, dia do FOMC), colada na Fib 78,6% em 210,31. A de 20 pregões é 210,65 (16/11).",
        "support": "207.96 (a mínima de 20 pregões, 91 pips abaixo) e 207,91 (a mínima de 9 meses).",
        "resistance": "209.76 (o fechamento de quinta, 89 pips acima) e 210,31 (a máxima de 10 pregões).",
        "priceAction": "Sexta afundou 89 pips, ainda 91 sobre o fundo. Três eventos em três dias, piso 240. Sem ticket.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Nenhum rompimento por perto: sexta fechou 91 pips sobre 207,96, e o piso de 240 pips não cabe em nenhum short daqui. CPI quarta, BoE quinta, BoJ sexta. Sem gatilho — reavaliar depois do BoJ.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "O cruzado mais travado da mesa: três eventos top em três dias e um piso de 240 pips. Só resta esperar o BoJ."
    },
    en={
        "fundamental": "Saturday 12/12/2026 edition, on the Friday 11/12/2026 ECB/Frankfurter reference rate (no weekend fixing): GBP/JPY closed Friday at 208.87, down -0.43% (-89 pips) from 209.76 — 91 pips above the 20-day low at 207.96 (Nov 23), with the 9-month low at 207.91 (Sep 9) just below. It is the week's most gated pair: UK CPI Wednesday at 07:00 London, the BoE Thursday at 12:00 UTC (4.00%, +25bp eyed to 4.25%) and the BoJ Friday (1.25%, a hike to 1.50% widely priced) — three top-tier events in three days. Thursday's MoF verbal escalation keeps the floor at 2.5-sigma20: 240 pips — a legal stop from here crosses 210.00, the SMA50 at 210.09 and the 10-day high at 210.31 (pinned to the 78.6% Fib at 210.31). Bear alignment, no tradeable geometry. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close under the SMA200 (212.77) and under the SMA50 (210.09), with the SMA50 under the SMA200 — full bear alignment. The 20-day low is 207.96 (Nov 23), 91 pips below; the 9-month low is 207.91 (Sep 9). The 10-day high is 210.31 (Dec 9, FOMC day), pinned to the 78.6% Fib at 210.31. The 20-day high is 210.65 (Nov 16).",
        "support": "207.96 (the 20-day low, 91 pips below) and 207.91 (the 9-month low).",
        "resistance": "209.76 (Thursday's close, 89 pips above) and 210.31 (the 10-day high).",
        "priceAction": "Friday sank 89 pips, still 91 over the bottom. Three events in three days, floor 240. No ticket.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No breakdown is near: Friday closed 91 pips over 207.96, and the 240-pip floor fits no short from here. CPI Wednesday, BoE Thursday, BoJ Friday. No trigger — reassess after the BoJ.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "The desk's most gated cross: three top-tier events in three days and a 240-pip floor. Only waiting out the BoJ is left."
    })

DATA = {
    "EUR/USD": EUR, "USD/JPY": USDJPY, "AUD/USD": AUD,
    "GBP/USD": GBP, "EUR/JPY": EURJPY, "GBP/JPY": GBPJPY,
}
DRIVERS = {
    "EUR/USD": {
        "en": ["1.0820 fades to 19 pips off the low", "FOMC hike + CPI fade the bounce", "ECB Thu gates the short"],
        "pt": ["1,0820 murcha a 19 pips da mínima", "Alta do FOMC + CPI devolvem o repique", "BCE 5ª trava o short"],
    },
    "USD/JPY": {
        "en": ["161.20 flat, 16 pips under the cap", "MoF sermon after 161.74 spike", "MIXED map, BoJ Fri, floor 154"],
        "pt": ["161,20 zerado, 16 pips sob o teto", "Sermão do MoF após 161,74", "Mapa MISTO, BoJ 6ª, piso 154"],
    },
    "AUD/USD": {
        "en": ["0.6533 fresh 9-month-low close", "SHORT on Mon/Tue breakdown, R/R 2.0", "China Tue, AU jobs Thu gate it"],
        "pt": ["0,6533 nova mínima de 9 meses", "VENDA no rompimento 2ª/3ª, R/R 2,0", "China 3ª, emprego AU 5ª balizam"],
    },
    "GBP/USD": {
        "en": ["1.2957 parks 8 pips over the low", "UK CPI Wed + BoE Thu own it", "Breakdown needs proof after BoE"],
        "pt": ["1,2957 estaciona 8 pips sobre a mínima", "CPI 4ª + BoE 5ª mandam nela", "Rompimento pede prova pós-BoE"],
    },
    "EUR/JPY": {
        "en": ["174.42, 81 pips off the low", "ECB Thu + BoJ Fri inside 48h", "Floor 192 fits no short"],
        "pt": ["174,42, 81 pips da mínima", "BCE 5ª + BoJ 6ª em 48h", "Piso 192 não cabe em short"],
    },
    "GBP/JPY": {
        "en": ["208.87 sinks 89, still 91 over base", "CPI Wed + BoE Thu + BoJ Fri", "Floor 240, most gated cross"],
        "pt": ["208,87 afunda 89, 91 sobre o fundo", "CPI 4ª + BoE 5ª + BoJ 6ª", "Piso 240, cruzado mais travado"],
    },
}

NEWS_ITEM_JS = r'''                {
                    date: "12/12/2026",
                    category: "macro",
                    impact: "high",
                    pairs: ["EUR/USD", "USD/JPY", "AUD/USD", "GBP/USD", "EUR/JPY", "GBP/JPY"],
                    pt: {
                        headline: "Edição de sábado para a semana: a alta do Fed a 4,25% e o CPI de núcleo quente imprimem nova mínima de 9 meses no AUD/USD — um ticket de rompimento enquanto a super semana trava os outros cinco",
                        summary: "Edição de sábado 12/12/2026, sobre o fixing BCE/Frankfurter de sexta 11/12 (605 pregões) — sem pregão no fim de semana, então os níveis são os de sexta. EUR/USD 1,0820 (−0,32%) devolveu o repique do FOMC no CPI + DXY na máxima de 21 meses em 105,6, fechando 19 pips sobre a mínima de 9 meses 1,0801; o BCE (5ª 13:15 UTC, +25 pb esperados para 2,75%) trava qualquer short. USD/JPY 161,20 (+0,00%) zerou 16 pips sob o teto 161,36 depois que a espetada de quinta a 161,74 apanhou a escalada verbal Katayama/Mimura; segue MISTO com BoJ sexta e piso de 2,5σ em 154. AUD/USD 0,6533 (−0,78%) afundou 51 pips para um novo fechamento de mínima de 9 meses — o único ticket da mesa: venda no fechamento de segunda sob 0,6534 com confirmação na terça pós-China, stop 0,6605, alvo 0,6350, 1:2,00. GBP/USD 1,2957 (−0,43%) estacionou 8 pips sobre a mínima com CPI britânico quarta e BoE quinta no caminho. EUR/JPY 174,42 (−0,32%) segue 81 pips fora da mínima para BCE quinta + BoJ sexta com piso de 192; GBP/JPY 208,87 (−0,43%) encara CPI quarta, BoE quinta e BoJ sexta com piso de 240. A semana: dados da China + emprego britânico terça, CPI do RU quarta, emprego AU + BoE + BCE quinta, BoJ sexta.",
                        take: "Cinco pares esperam a super semana passar; o Aussie — o único sem banco central no caminho — leva o ticket de rompimento, mas só com a confirmação de terça pós-China."
                    },
                    en: {
                        headline: "Saturday week-ahead edition: the Fed's hike to 4.25% and a hot-core CPI print a fresh 9-month low in AUD/USD — one breakdown ticket as the super week gates the other five",
                        summary: "Saturday 12/12/2026 edition, on the Friday 11/12 ECB/Frankfurter fixing (605 sessions) — no weekend session, so the levels are Friday's. EUR/USD 1.0820 (−0.32%) faded the FOMC bounce on CPI + a 21-month DXY high at 105.6, closing 19 pips over the 9-month low 1.0801; the ECB (Thu 13:15 UTC, +25bp eyed to 2.75%) gates any short. USD/JPY 161.20 (+0.00%) printed flat 16 pips under the 161.36 cap after Thursday's 161.74 spike caught the Katayama/Mimura verbal escalation; still MIXED with the BoJ Friday and the 2.5-sigma floor at 154. AUD/USD 0.6533 (−0.78%) sank 51 pips to a fresh 9-month-low close — the desk's only ticket: short on a Monday close under 0.6534 confirmed Tuesday post-China, stop 0.6605, target 0.6350, 1:2.00. GBP/USD 1.2957 (−0.43%) parked 8 pips over its low with UK CPI Wednesday and the BoE Thursday in the way. EUR/JPY 174.42 (−0.32%) sits 81 pips off its low into ECB Thursday + BoJ Friday with a 192-pip floor; GBP/JPY 208.87 (−0.43%) faces CPI Wednesday, BoE Thursday and BoJ Friday with a 240-pip floor. The week: China data + UK labour Tuesday, UK CPI Wednesday, AU jobs + BoE + ECB Thursday, BoJ Friday.",
                        take: "Five pairs wait out the super week; the Aussie — the only pair with no central bank in the way — gets the breakdown ticket, but only with Tuesday's post-China confirmation."
                    }
                },
'''

NEWS_CARD = r'''                <!-- News 12/12/2026: Saturday week-ahead edition; Fed hike + hot-core CPI; AUD/USD breakdown ticket; super week gates five -->
                <article class="news-card">
                    <div class="news-card-top">
                        <span class="news-cat"><span class="lang-en">Macro Data</span><span class="lang-pt" style="display:none;">Dados Macro</span></span>
                        <span class="impact-badge high"><span class="lang-en">High Impact</span><span class="lang-pt" style="display:none;">Impacto Alto</span></span>
                        <span class="news-date">12/12/2026</span>
                    </div>
                    <h2 class="news-title">
                        <span class="lang-en">Saturday week-ahead edition: the Fed's hike to 4.25% and a hot-core CPI print a fresh 9-month low in AUD/USD — one breakdown ticket as the super week gates the other five</span>
                        <span class="lang-pt" style="display:none;">Edição de sábado para a semana: a alta do Fed a 4,25% e o CPI de núcleo quente imprimem nova mínima de 9 meses no AUD/USD — um ticket de rompimento enquanto a super semana trava os outros cinco</span>
                    </h2>
                    <p class="news-summary">
                        <span class="lang-en">Saturday 12/12/2026 edition, on the Friday 11/12 ECB/Frankfurter fixing (605 sessions) — no weekend session, so the levels are Friday's. EUR/USD 1.0820 (−0.32%) faded the FOMC bounce on CPI + a 21-month DXY high at 105.6, closing 19 pips over the 9-month low 1.0801; the ECB (Thu 13:15 UTC, +25bp eyed to 2.75%) gates any short. USD/JPY 161.20 (+0.00%) printed flat 16 pips under the 161.36 cap after Thursday's 161.74 spike caught the Katayama/Mimura verbal escalation; still MIXED with the BoJ Friday and the 2.5-sigma floor at 154. AUD/USD 0.6533 (−0.78%) sank 51 pips to a fresh 9-month-low close — the desk's only ticket: short on a Monday close under 0.6534 confirmed Tuesday post-China, stop 0.6605, target 0.6350, 1:2.00. GBP/USD 1.2957 (−0.43%) parked 8 pips over its low with UK CPI Wednesday and the BoE Thursday in the way. EUR/JPY 174.42 (−0.32%) sits 81 pips off its low into ECB Thursday + BoJ Friday with a 192-pip floor; GBP/JPY 208.87 (−0.43%) faces CPI Wednesday, BoE Thursday and BoJ Friday with a 240-pip floor. The week: China data + UK labour Tuesday, UK CPI Wednesday, AU jobs + BoE + ECB Thursday, BoJ Friday.</span>
                        <span class="lang-pt" style="display:none;">Edição de sábado 12/12/2026, sobre o fixing BCE/Frankfurter de sexta 11/12 (605 pregões) — sem pregão no fim de semana, então os níveis são os de sexta. EUR/USD 1,0820 (−0,32%) devolveu o repique do FOMC no CPI + DXY na máxima de 21 meses em 105,6, fechando 19 pips sobre a mínima de 9 meses 1,0801; o BCE (5ª 13:15 UTC, +25 pb esperados para 2,75%) trava qualquer short. USD/JPY 161,20 (+0,00%) zerou 16 pips sob o teto 161,36 depois que a espetada de quinta a 161,74 apanhou a escalada verbal Katayama/Mimura; segue MISTO com BoJ sexta e piso de 2,5σ em 154. AUD/USD 0,6533 (−0,78%) afundou 51 pips para um novo fechamento de mínima de 9 meses — o único ticket da mesa: venda no fechamento de segunda sob 0,6534 com confirmação na terça pós-China, stop 0,6605, alvo 0,6350, 1:2,00. GBP/USD 1,2957 (−0,43%) estacionou 8 pips sobre a mínima com CPI britânico quarta e BoE quinta no caminho. EUR/JPY 174,42 (−0,32%) segue 81 pips fora da mínima para BCE quinta + BoJ sexta com piso de 192; GBP/JPY 208,87 (−0,43%) encara CPI quarta, BoE quinta e BoJ sexta com piso de 240. A semana: dados da China + emprego britânico terça, CPI do RU quarta, emprego AU + BoE + BCE quinta, BoJ sexta.</span>
                    </p>
                    <div class="news-take">
                        <span class="take-tag"><span class="lang-en">Desk take</span><span class="lang-pt" style="display:none;">Leitura da mesa</span></span>
                        <span class="lang-en">Five pairs wait out the super week; the Aussie — the only pair with no central bank in the way — gets the breakdown ticket, but only with Tuesday's post-China confirmation.</span>
                        <span class="lang-pt" style="display:none;">Cinco pares esperam a super semana passar; o Aussie — o único sem banco central no caminho — leva o ticket de rompimento, mas só com a confirmação de terça pós-China.</span>
                    </div>
                    <div class="news-pairs">
                        <span class="np-label"><span class="lang-en">Watch</span><span class="lang-pt" style="display:none;">Acompanhar</span></span>
                        <a href="eur-usd.html" class="pair-link-chip">EUR/USD</a><a href="usd-jpy.html" class="pair-link-chip">USD/JPY</a><a href="aud-usd.html" class="pair-link-chip">AUD/USD</a><a href="gbp-usd.html" class="pair-link-chip">GBP/USD</a><a href="eur-jpy.html" class="pair-link-chip">EUR/JPY</a><a href="gbp-jpy.html" class="pair-link-chip">GBP/JPY</a>
                    </div>
                </article>

'''

NEW_CAL = '''                <div class="cal-cell">
                    <span class="cal-date">15/12</span>
                    <span class="cal-event"><span class="lang-en">China Nov data 02:00 UTC · UK labour</span><span class="lang-pt" style="display:none;">Dados da China 02:00 UTC · emprego RU</span></span>
                    <div class="cal-meta"><span class="cal-impact high" aria-hidden="true"></span><span class="cal-cur">AUD</span></div>
                </div>
                <div class="cal-cell">
                    <span class="cal-date">16/12</span>
                    <span class="cal-event"><span class="lang-en">UK CPI 07:00 London</span><span class="lang-pt" style="display:none;">CPI britânico 07:00 Londres</span></span>
                    <div class="cal-meta"><span class="cal-impact high" aria-hidden="true"></span><span class="cal-cur">GBP</span></div>
                </div>
                <div class="cal-cell">
                    <span class="cal-date">17/12</span>
                    <span class="cal-event"><span class="lang-en">AU jobs 00:30 · BoE 12:00 · ECB 13:15 UTC</span><span class="lang-pt" style="display:none;">Emprego AU 00:30 · BoE 12:00 · BCE 13:15 UTC</span></span>
                    <div class="cal-meta"><span class="cal-impact high" aria-hidden="true"></span><span class="cal-cur">GBP</span></div>
                </div>
                <div class="cal-cell">
                    <span class="cal-date">18/12</span>
                    <span class="cal-event"><span class="lang-en">BoJ decision, hike to 1.50% priced</span><span class="lang-pt" style="display:none;">Decisão do BoJ, alta a 1,50% precificada</span></span>
                    <div class="cal-meta"><span class="cal-impact high" aria-hidden="true"></span><span class="cal-cur">JPY</span></div>
                </div>'''

AUD_TICKET = {
    "pair": "AUD/USD",
    "reportDate": "12/12/2026",
    "direction": "short",
    "setup": "breakdown",
    "entry": 0.652,
    "stop": 0.6605,
    "target": 0.635,
    "plannedR": 2.0,
    "triggerRule": "Monday 14/12 close under 0.6534 (Friday's 9-month-low close) followed by a Tuesday 15/12 confirming close under Monday's (post-China-data, Tue 02:00 UTC) — entry = the Tuesday close (ref 0.6520); void if the breakdown starts Tuesday or later: a Wednesday confirming close lands inside the AU-jobs (Thu 00:30 UTC) 24h window; only closes after the 12/12 report count; valid on the 14-15/12 closes",
}


def main():
    print("STAMP", TS)
    with open(INDEX, encoding="utf-8") as f:
        idx = f.read()
    if idx.count(OLD_TS) != 4:
        raise SystemExit("expected 4 old timestamps, found %d" % idx.count(OLD_TS))
    idx = idx.replace(OLD_TS, TS)
    idx = idx.replace(
        'nextEvent: "EZ flash CPI Tue · ISM + JOLTS · NFP Friday"',
        'nextEvent: "China Tue · UK CPI Wed · BoE + ECB Thu · BoJ Fri"')
    idx = idx.replace(
        'nextEvent: "CPI da ZE 3ª · ISM + JOLTS · payroll 6ª"',
        'nextEvent: "China 3ª · CPI RU 4ª · BoE + BCE 5ª · BoJ 6ª"')

    start = idx.find("        const forexData = {")
    end = idx.find("        /* ==========================================\n           B. Market metadata")
    if start < 0 or end < 0:
        raise SystemExit("forexData markers missing")
    idx = idx[:start] + "        const forexData = " + json.dumps(DATA, ensure_ascii=False, indent=4) + ";\n\n" + idx[end:]

    d0 = idx.find("        const dailyChanges = {")
    d1 = idx.find("        const macroDrivers = {")
    changes = {
        "EUR/USD": "-0.32%", "USD/JPY": "+0.00%", "AUD/USD": "-0.78%",
        "GBP/USD": "-0.43%", "EUR/JPY": "-0.32%", "GBP/JPY": "-0.43%",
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
    assert ledger["watching"] == [] and ledger["open"] == []
    ledger["watching"] = [AUD_TICKET]
    ledger["meta"]["lastUpdated"] = "12/12/2026"
    with open(LEDGER, "w", encoding="utf-8", newline="\n") as f:
        json.dump(ledger, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("ledger: book was empty, appended AUD/USD watching short")

    with open(NEWS, encoding="utf-8") as f:
        news = f.read()
    news = news.replace(
        "Market Wire · Holiday Bounce, Hawkish Minutes, Soft FR/ES CPI, Still No Ticket",
        "Market Wire · Fed Hikes to 4.25%, DXY 21-Month High, Super Week Gates Five")
    news = news.replace(
        "Telégrafo da Mesa · Repique de Feriado, Ata Hawkish, CPI Fraco FR/ES, Ainda Sem Ticket",
        "Telégrafo da Mesa · Fed Sobe a 4,25%, DXY na Máxima de 21 Meses, Super Semana Trava Cinco")
    if news.count(OLD_TS) != 2:
        raise SystemExit("expected 2 news timestamps, found %d" % news.count(OLD_TS))
    news = news.replace(OLD_TS, TS)
    news = news.replace(
        "6 pairs · Friday's bounce · ECB minutes · Tokyo CPI 2.9% · NFP week",
        "6 pairs · Fed 4.00-4.25% · CPI 3.7% · BoE + ECB Thu · BoJ Fri")
    news = news.replace(
        "6 pares · repique de sexta · ata do BCE · CPI de Tóquio 2,9% · semana de payroll",
        "6 pares · Fed 4,00-4,25% · CPI 3,7% · BoE + BCE 5ª · BoJ 6ª")
    start = news.find('                <div class="cal-cell">')
    end = news.find("            </div>\n        </section>", start)
    if start < 0 or end < 0:
        raise SystemExit("calendar block missing")
    news = news[:start] + NEW_CAL + "\n" + news[end:]
    marker = "                <!-- News 28/11/2026:"
    if marker not in news:
        raise SystemExit("news marker missing")
    news = news.replace(marker, NEWS_CARD + marker, 1)
    with open(NEWS, "w", encoding="utf-8", newline="\n") as f:
        f.write(news)
    print("news.html patched")

    with open(SITEMAP, encoding="utf-8") as f:
        sm = f.read()
    n = sm.count("2026-11-28")
    if n != 9:
        raise SystemExit("expected 9 sitemap dates, found %d" % n)
    sm = sm.replace("2026-11-28", "2026-12-12")
    with open(SITEMAP, "w", encoding="utf-8", newline="\n") as f:
        f.write(sm)
    print("sitemap patched")

    with open(VERIFY, encoding="utf-8") as f:
        v = f.read()
    v = v.replace('TODAY_TS = "28/11/2026 09:58 UTC"', 'TODAY_TS = "%s"' % TS)
    v = v.replace(
        'TODAY_DATE = "28/11/2026"  # report edition: 28/11/2026, on the 27/11/2026 basis session',
        'TODAY_DATE = "12/12/2026"  # report edition: 12/12/2026, on the 11/12/2026 basis session')
    v = v.replace(
        'TICKER = [("EUR/USD","-0.16%"),("USD/JPY","+0.18%"),("AUD/USD","+0.50%"),\n'
        '          ("GBP/USD","+0.14%"),("EUR/JPY","+0.01%"),("GBP/JPY","+0.31%")]',
        'TICKER = [("EUR/USD","-0.32%"),("USD/JPY","+0.00%"),("AUD/USD","-0.78%"),\n'
        '          ("GBP/USD","-0.43%"),("EUR/JPY","-0.32%"),("GBP/JPY","-0.43%")]')
    with open(VERIFY, "w", encoding="utf-8", newline="\n") as f:
        f.write(v)
    print("verify constants patched")

if __name__ == "__main__":
    main()
