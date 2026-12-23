#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""23/12/2026 Wednesday edition, on the Wednesday 23/12 ECB fixing (613 sessions).

Hot November PCE (core +0.2% m/m but 3.4% y/y, a 3-year high; headline 3.8%
vs 3.7% eyed) + confirmed Q3 GDP 4.3% + firm claims (181k) took the January
Fed hike to ~85% and fired the euro breakdown short at the 1.0678 close
(stop 1.0754 / target 1.0550, expires 08/01) — on the day the ECB's own hike
to 2.75% took effect. The BoJ October minutes (more hikes, pace split) and
Ueda's Thursday speech frame the yen; the AUD short rides at -0.33R;
sterling stopped 2 pips over its low. Christmas gates everything fresh.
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
OLD_TS = "22/12/2026 23:04 UTC"
BASIS = "613 sessions, 01/08/2024 to 23/12/2026"
BASIS_PT = "613 pregões, 01/08/2024 a 23/12/2026"

def pair(quote, bias, bias_type, pt, en):
    return {"quote": quote, "bias": bias, "biasType": bias_type, "pt": pt, "en": en}

EUR = pair("1.0678", "BAIXA", "bear",
    pt={
        "fundamental": "Edição de quarta 23/12/2026, sobre a taxa de referência BCE/Frankfurter de quarta 23/12/2026: o EUR/USD fechou em 1,0678, caindo -0,11% (-12 pips) a partir de 1,0690 — um NOVO fechamento de mínima de 9 meses e a confirmação do rompimento. O PCE de novembro veio quente às 13:30 GMT: núcleo +0,2% m/m (em linha) mas 3,4% a/a (máxima em 3 anos, acima dos 3,3% esperados); cheio +0,1% m/m com 3,8% a/a (inalterado, acima dos 3,7% esperados). PIB final do 3T confirmado em 4,3%, claims em 181 mil (abaixo dos ~190 mil esperados) — só os duráveis (-1,6%, bem pior que os -0,5% esperados) destoaram. Alta do Fed em janeiro agora a ~85%. E o euro afundou no dia em que a própria alta do BCE passou a valer (2,75%/2,90%/3,15%, terceira alta de 2026; fontes veem fevereiro como altamente improvável; Lagarde preside só até 3-4/2, de Cos assume em 8/2). SHORT DISPARADO a 1,0678. O piso de 1,5σ20 é de 48 pips. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sob a SMA200 (1,1404) com a SMA50 (1,1000) abaixo dela — alinhamento de baixa pleno. A mínima de 10/20 pregões e de 9 meses é o próprio fechamento de quarta: 1,0678. A máxima de 10 pregões é 1,0855 (10/12). A de 20 pregões é 1,0975 (26/11).",
        "support": "1,0600 (o redondo em céu aberto abaixo do rompimento).",
        "resistance": "1,0690 (o fechamento de terça, 12 pips acima) e 1,0704 (a base rompida).",
        "priceAction": "PCE quente, PIB forte e o euro fechando na mínima de 9 meses no dia em que a alta do BCE passou a valer — o short disparou no fechamento.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Sem gatilho novo: o short de quarta segue aberto e não há dobra na véspera de Natal. Proteger o ticket — entrada 1,0678, stop 1,0754, alvo 1,0550, expira 08/01.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "Um par, um ticket: o short recém-disparado trabalha a 0,00R com o PCE quente a favor, e quinta é véspera de Natal. Proteger, não dobrar."
    },
    en={
        "fundamental": "Wednesday 23/12/2026 edition, on the Wednesday 23/12/2026 ECB/Frankfurter reference rate: EUR/USD closed at 1.0678, down -0.11% (-12 pips) from 1.0690 — a NEW 9-month-low close and the breakdown confirmation. November PCE came hot at 13:30 GMT: core +0.2% m/m (in line) but 3.4% y/y (a 3-year high, above the 3.3% eyed); headline +0.1% m/m with 3.8% y/y (unchanged, above the 3.7% eyed). Final Q3 GDP confirmed at 4.3%, claims at 181k (below the ~190k eyed) — only durables (-1.6%, far worse than the -0.5% eyed) missed. A January Fed hike now ~85%. And the euro sank on the day its own ECB hike took effect (2.75%/2.90%/3.15%, the third hike of 2026; sources see February as highly unlikely; Lagarde chairs only through Feb 3-4, de Cos takes over Feb 8). SHORT FIRED at 1.0678. The 1.5-sigma20 floor is 48 pips. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close under the SMA200 (1.1404) with the SMA50 (1.1000) below it — full bear alignment. The 10/20-day and 9-month low is Wednesday's close itself: 1.0678. The 10-day high is 1.0855 (Dec 10). The 20-day high is 1.0975 (Nov 26).",
        "support": "1.0600 (the round in open air under the breakdown).",
        "resistance": "1.0690 (Tuesday's close, 12 pips above) and 1.0704 (the broken base).",
        "priceAction": "Hot PCE, strong GDP and the euro closing on the 9-month low the day the ECB hike took effect — the short fired at the close.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No fresh trigger: Wednesday's short stays open and there is no double on Christmas Eve. Protect the ticket — entry 1.0678, stop 1.0754, target 1.0550, expires 08/01.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "One pair, one ticket: the freshly fired short works at 0.00R with hot PCE behind it, and Thursday is Christmas Eve. Protect, don't double."
    })

USDJPY = pair("161.76", "ALTA", "bull",
    pt={
        "fundamental": "Edição de quarta 23/12/2026, sobre a taxa de referência BCE/Frankfurter de quarta: o USD/JPY fechou em 161,76, subindo +0,05% (+8 pips) a partir de 161,68 — o spot rondou 161,66-161,86 colado no teto 162,04. O PCE quente (núcleo 3,4%, máxima em 3 anos) + PIB 4,3% + claims 181 mil levaram a alta do Fed em janeiro a ~85% (CME FedWatch). Do outro lado, a ata de outubro do BoJ (divulgada quarta) mostra o colegiado de acordo que mais altas são necessárias, dividido só no ritmo até o neutro — e Ueda fala quinta na Keidanren. MoF segue em alerta sem intervenção confirmada: piso em 2,5σ20 (136 pips). Tape de quarta: S&P 7.378 (+0,82%), DXY ~106,4 (+0,2%), ouro futuro ~$3.640 (+0,9%), 10Y ~5,03% (tocou 5,032%), 2Y ~4,86%, WTI ~$81,30 (-3,6%). Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sobre a SMA200 (159,30) com a SMA50 (159,45) acima dela — alinhamento de alta pleno (o cruzamento dourado). A máxima de 10/20 pregões é 162,04 (terça 15/12, o teto). A mínima de 10 pregões é 161,19 (quinta 17/12, o mergulho). A de 20 pregões é 159,26.",
        "support": "161,19 (a mínima do mergulho de quinta).",
        "resistance": "162,04 (o teto de 15/12 — a linha do MoF).",
        "priceAction": "Oito pips com o PCE quente e o spot beijando 161,86: o teto 162,04 segura na véspera da véspera.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Sem gatilho: a retração às SMAs (~159,40) está a 230+ pips e o rompimento sobre 162,04 corre para a linha do MoF na véspera de Natal, com Ueda falando quinta. Reavaliar após o Natal.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "Mapa de alta com o preço pinado sob o teto, o MoF em alerta e o Natal fechando tudo. Long aqui é aposta no vazio, não ticket."
    },
    en={
        "fundamental": "Wednesday 23/12/2026 edition, on the Wednesday ECB/Frankfurter reference rate: USD/JPY closed at 161.76, up +0.05% (+8 pips) from 161.68 — spot hovered 161.66-161.86 glued to the 162.04 ceiling. Hot PCE (core 3.4%, a 3-year high) + 4.3% GDP + 181k claims took the January Fed hike to ~85% (CME FedWatch). On the other side, the BoJ's October minutes (released Wednesday) show the board agreed more hikes are needed, split only on the pace to neutral — and Ueda speaks Thursday at Keidanren. MoF stays on alert with no confirmed intervention: floor at 2.5-sigma20 (136 pips). Wednesday's tape: S&P 7,378 (+0.82%), DXY ~106.4 (+0.2%), gold futures ~$3,640 (+0.9%), 10Y ~5.03% (touched 5.032%), 2Y ~4.86%, WTI ~$81.30 (-3.6%). Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close over the SMA200 (159.30) with the SMA50 (159.45) above it — full bull alignment (the golden cross). The 10/20-day high is 162.04 (Tuesday Dec 15, the ceiling). The 10-day low is 161.19 (Thursday Dec 17, the plunge). The 20-day low is 159.26.",
        "support": "161.19 (Thursday's plunge low).",
        "resistance": "162.04 (the Dec-15 ceiling — the MoF line).",
        "priceAction": "Eight pips with hot PCE and spot kissing 161.86: the 162.04 ceiling holds on the eve of the eve.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No trigger: the pullback to the SMAs (~159.40) sits 230+ pips away and a breakout over 162.04 runs into the MoF line on Christmas Eve, with Ueda speaking Thursday. Reassess after Christmas.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "Bull map with price pinned under the ceiling, the MoF on alert and Christmas closing everything. A long here bets on the void, not a ticket."
    })

AUD = pair("0.6496", "BAIXA", "bear",
    pt={
        "fundamental": "Edição de quarta 23/12/2026, sobre a taxa de referência BCE/Frankfurter de quarta: o AUD/USD fechou em 0,6496, subindo +0,02% (+1 pip) a partir de 0,6495 — parado no dia do PCE quente (núcleo 3,4%) e do PIB 4,3%: a quinta alta seguida (0,6440 a 0,6496, +56 pips) perdeu o fôlego. Nem os duráveis fracos (-1,6%) derrubaram o dólar com claims em 181 mil. O ticket segue ABERTO a -0,33R não realizado (stop 0,6605 / alvo 0,6350, expira no fechamento de 30/12): 146 pips do alvo, 96 pips devolvidos desde a mínima 0,6401, nenhum nível cruzado em fechamento — 6 de 10 pregões até expirar. O piso de 1,5σ20 é de 54 pips. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sob a SMA200 (0,6986) com a SMA50 (0,6752) abaixo dela — alinhamento de baixa pleno. A mínima de 10/20 pregões e de 9 meses é 0,6401 (quarta 16/12). A máxima de 10 pregões é 0,6585 (10/12). A de 20 pregões é 0,6668.",
        "support": "0,6401 (a mínima de 9 meses de quarta 16/12).",
        "resistance": "0,6500 (o redondo, 4 pips acima) e 0,6534 (a linha do rompimento de 11/12).",
        "priceAction": "Cinco altas seguidas e o aussie parou a 4 pips do redondo 0,6500 no dia do PCE quente — o short respira, mas não afrouxa.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Sem gatilho novo: o short de 15/12 segue aberto e não há dobra na véspera de Natal. Proteger o ticket — stop 0,6605, alvo 0,6350, expira 30/12.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "Um par, um ticket: o short aberto segura a -0,33R com o dólar forte pós-PCE a favor, e o calendário morreu. Proteger até 30/12."
    },
    en={
        "fundamental": "Wednesday 23/12/2026 edition, on the Wednesday ECB/Frankfurter reference rate: AUD/USD closed at 0.6496, up +0.02% (+1 pip) from 0.6495 — pinned on the day of hot PCE (core 3.4%) and 4.3% GDP: the fifth straight gain (0.6440 to 0.6496, +56 pips) ran out of breath. Not even soft durables (-1.6%) dented the dollar with claims at 181k. The ticket stays OPEN at -0.33R unrealized (stop 0.6605 / target 0.6350, expires at the 30/12 close): 146 pips off target, 96 pips handed back since the 0.6401 low, neither level close-crossed — 6 of 10 sessions to expiry. The 1.5-sigma20 floor is 54 pips. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close under the SMA200 (0.6986) with the SMA50 (0.6752) below it — full bear alignment. The 10/20-day and 9-month low is 0.6401 (Wednesday Dec 16). The 10-day high is 0.6585 (Dec 10). The 20-day high is 0.6668.",
        "support": "0.6401 (the Wednesday Dec-16 9-month low).",
        "resistance": "0.6500 (the round, 4 pips above) and 0.6534 (the Dec-11 breakdown line).",
        "priceAction": "Five straight gains and the Aussie stalled 4 pips under the 0.6500 round on hot-PCE day — the short breathes, but doesn't loosen.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No fresh trigger: the Dec-15 short stays open and there is no double on Christmas Eve. Protect the ticket — stop 0.6605, target 0.6350, expires 30/12.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "One pair, one ticket: the open short holds at -0.33R with the post-PCE strong dollar behind it, and the calendar is dead. Protect into 30/12."
    })

GBP = pair("1.2762", "BAIXA", "bear",
    pt={
        "fundamental": "Edição de quarta 23/12/2026, sobre a taxa de referência BCE/Frankfurter de quarta: o GBP/USD fechou em 1,2762, caindo -0,19% (-24 pips) a partir de 1,2786 — a 2 pips da mínima de 9 meses 1,2760, sem rompê-la. Seis pregões de base (1,2760-1,2797) e o PCE quente + PIB 4,3% empurraram a libra para o rodapé sem fechar abaixo. Sem perna de rompimento, sem confirmação para armar na véspera de Natal. BoE digerido (próxima decisão 4/2). O piso de 1,5σ20 é de 59 pips. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sob a SMA200 (1,3346) com a SMA50 (1,3152) abaixo dela — alinhamento de baixa pleno. A mínima de 10/20 pregões e de 9 meses é 1,2760 (quarta 16/12), 2 pips abaixo. A máxima de 10 pregões é 1,3013 (10/12). A de 20 pregões é 1,3121.",
        "support": "1,2760 (a mínima de 9 meses de quarta 16/12, 2 pips abaixo).",
        "resistance": "1,2797 (o fechamento de sexta) e 1,2825 (o fechamento de terça 15/12).",
        "priceAction": "Vinte e quatro pips para o rodapé da base no dia do PCE quente — e a base segurou por 2 pips. Sem perna, sem ticket.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Sem gatilho: nenhum fechamento sob 1,2760, e armar confirmação na véspera de Natal é operar o vazio. Reavaliar após o Natal.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "Mapa de baixa a 2 pips da mínima com o calendário morto. A perna não imprimiu — e a confirmação cairia no Natal."
    },
    en={
        "fundamental": "Wednesday 23/12/2026 edition, on the Wednesday ECB/Frankfurter reference rate: GBP/USD closed at 1.2762, down -0.19% (-24 pips) from 1.2786 — 2 pips over the 1.2760 9-month low, without breaking it. Six sessions of base (1.2760-1.2797) and hot PCE + 4.3% GDP pushed sterling to the footer without closing under. No breakdown leg, no confirmation to arm on Christmas Eve. BoE digested (next decision Feb 4). The 1.5-sigma20 floor is 59 pips. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close under the SMA200 (1.3346) with the SMA50 (1.3152) below it — full bear alignment. The 10/20-day and 9-month low is 1.2760 (Wednesday Dec 16), 2 pips below. The 10-day high is 1.3013 (Dec 10). The 20-day high is 1.3121.",
        "support": "1.2760 (the Wednesday Dec-16 9-month low, 2 pips below).",
        "resistance": "1.2797 (Friday's close) and 1.2825 (Tuesday Dec-15's close).",
        "priceAction": "Twenty-four pips to the base footer on hot-PCE day — and the base held by 2 pips. No leg, no ticket.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No trigger: no close under 1.2760, and arming a confirmation on Christmas Eve is trading the void. Reassess after Christmas.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "Bear map 2 pips off the low with the calendar dead. The leg didn't print — and the confirmation would land on Christmas."
    })

EURJPY = pair("172.73", "BAIXA", "bear",
    pt={
        "fundamental": "Edição de quarta 23/12/2026, sobre a taxa de referência BCE/Frankfurter de quarta: o EUR/JPY fechou em 172,73, caindo -0,06% (-11 pips) a partir de 172,84 — a 8 pips da mínima de 9 meses 172,65. A alta do BCE passou a valer quarta (2,75%/2,90%/3,15%) e o cruzado caiu mesmo assim, com o euro em mínima contra o dólar. A ata de outubro do BoJ (quarta) pede mais altas, dividida só no ritmo — e Ueda fala quinta na Keidanren. MoF em alerta sem intervenção confirmada: piso em 2,5σ20 (154 pips). Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sob a SMA200 (181,65) com a SMA50 (175,37) abaixo dela — alinhamento de baixa pleno. A mínima de 10/20 pregões e de 9 meses é 172,65 (quinta 17/12), 8 pips abaixo. A máxima de 10 pregões é 174,98 (10/12). A de 20 pregões é 175,37 (09/12).",
        "support": "172,65 (a mínima de 9 meses de quinta, 8 pips abaixo).",
        "resistance": "173,05 (o fechamento de segunda) e 173,42 (o fechamento de quarta 16/12).",
        "priceAction": "Onze pips para o fundo no dia em que a alta do BCE passou a valer: fraqueza relativa escancarada, sem gatilho.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Sem gatilho: a 8 pips da mínima, com piso de 154 pips e Ueda falando na véspera de Natal. Reavaliar em janeiro.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "Baixa alinhada colada na mínima, mas confirmar rompimento no Natal não é ticket. Esperar é o ticket."
    },
    en={
        "fundamental": "Wednesday 23/12/2026 edition, on the Wednesday ECB/Frankfurter reference rate: EUR/JPY closed at 172.73, down -0.06% (-11 pips) from 172.84 — 8 pips over the 172.65 9-month low. The ECB hike took effect Wednesday (2.75%/2.90%/3.15%) and the cross fell anyway, with the euro on lows against the dollar. The BoJ's October minutes (Wednesday) call for more hikes, split only on pace — and Ueda speaks Thursday at Keidanren. MoF on alert with no confirmed intervention: floor at 2.5-sigma20 (154 pips). Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close under the SMA200 (181.65) with the SMA50 (175.37) below it — full bear alignment. The 10/20-day and 9-month low is 172.65 (Thursday Dec 17), 8 pips below. The 10-day high is 174.98 (Dec 10). The 20-day high is 175.37 (Dec 9).",
        "support": "172.65 (Thursday's 9-month low, 8 pips below).",
        "resistance": "173.05 (Monday's close) and 173.42 (Wednesday Dec-16's close).",
        "priceAction": "Eleven pips toward the bottom the day the ECB hike took effect: glaring relative weakness, no trigger.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No trigger: 8 pips off the low, with a 154-pip floor and Ueda speaking on Christmas Eve. Reassess in January.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "Aligned bear trend glued to the low, but confirming a breakdown over Christmas is no ticket. Waiting is the ticket."
    })

GBPJPY = pair("206.44", "BAIXA", "bear",
    pt={
        "fundamental": "Edição de quarta 23/12/2026, sobre a taxa de referência BCE/Frankfurter de quarta: o GBP/JPY fechou em 206,44, caindo -0,14% (-28 pips) a partir de 206,72. PCE quente (núcleo 3,4%) + PIB 4,3% de um lado, ata hawkish do BoJ (mais altas, ritmo em aberto) e Ueda falando quinta do outro — e o cruzado escorregou 28 pips para o meio do range 205,91-206,73. BoE dovish digerido (4/2), MoF em alerta sem intervenção: piso em 2,5σ20 (216 pips) — o maior da mesa. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sob a SMA200 (212,59) com a SMA50 (209,68) abaixo dela — alinhamento de baixa pleno. A mínima de 10/20 pregões e de 9 meses é 205,91 (quinta 17/12). A máxima de 10 pregões é 209,76 (10/12). A de 20 pregões é 210,31 (09/12).",
        "support": "205,91 (a mínima de 9 meses de quinta).",
        "resistance": "206,73 (o fechamento de quarta 16/12) e 207,82 (o fechamento de terça 15/12).",
        "priceAction": "Vinte e oito pips para baixo no dia do PCE quente: o cruzado acordou, mas sem perna de rompimento.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Sem gatilho: piso de 216 pips, meio de range e Natal na porta. Reavaliar após o Natal.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "O cruzado mais travado da mesa dorme até janeiro: baixa alinhada, piso gigante e zero evento tradeável."
    },
    en={
        "fundamental": "Wednesday 23/12/2026 edition, on the Wednesday ECB/Frankfurter reference rate: GBP/JPY closed at 206.44, down -0.14% (-28 pips) from 206.72. Hot PCE (core 3.4%) + 4.3% GDP on one side, hawkish BoJ minutes (more hikes, pace open) and Ueda speaking Thursday on the other — and the cross slipped 28 pips to mid-range 205.91-206.73. Dovish BoE digested (Feb 4), MoF on alert with no intervention: floor at 2.5-sigma20 (216 pips) — the widest on the desk. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close under the SMA200 (212.59) with the SMA50 (209.68) below it — full bear alignment. The 10/20-day and 9-month low is 205.91 (Thursday Dec 17). The 10-day high is 209.76 (Dec 10). The 20-day high is 210.31 (Dec 9).",
        "support": "205.91 (Thursday's 9-month low).",
        "resistance": "206.73 (Wednesday Dec-16's close) and 207.82 (Tuesday Dec-15's close).",
        "priceAction": "Twenty-eight pips down on hot-PCE day: the cross woke up, but with no breakdown leg.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No trigger: a 216-pip floor, mid-range and Christmas at the door. Reassess after Christmas.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "The desk's most gated cross sleeps into January: aligned bear trend, giant floor and zero tradeable event."
    })

DATA = {
    "EUR/USD": EUR, "USD/JPY": USDJPY, "AUD/USD": AUD,
    "GBP/USD": GBP, "EUR/JPY": EURJPY, "GBP/JPY": GBPJPY,
}
DRIVERS = {
    "EUR/USD": {
        "en": ["1.0678, SHORT FIRED at the close", "Hot PCE 3.4% plus GDP 4.3% did it", "Stop 1.0754, target 1.0550"],
        "pt": ["1,0678, SHORT DISPAROU no fechamento", "PCE quente 3,4% mais PIB 4,3%", "Stop 1,0754, alvo 1,0550"],
    },
    "USD/JPY": {
        "en": ["161.76, Jan hike now 85%", "BoJ minutes want more hikes", "Ueda speaks on Christmas Eve"],
        "pt": ["161,76, alta em janeiro a 85%", "Ata do BoJ quer mais altas", "Ueda fala na véspera de Natal"],
    },
    "AUD/USD": {
        "en": ["0.6496 pinned, 5 straight gains", "Open short at minus 0.33R", "Expiry at the 30/12 close"],
        "pt": ["0,6496 parado, 5 altas seguidas", "Short aberto a menos 0,33R", "Expira no fechamento de 30/12"],
    },
    "GBP/USD": {
        "en": ["1.2762, 2 pips over the low", "Six sessions basing, no break", "Hot PCE, sterling still based"],
        "pt": ["1,2762, 2 pips sobre a mínima", "Seis pregões de base, sem romper", "PCE quente, libra segue na base"],
    },
    "EUR/JPY": {
        "en": ["172.73, 8 pips over the low", "ECB hike live, cross fell anyway", "Floor 154, Ueda Thu"],
        "pt": ["172,73, 8 pips sobre a mínima", "Alta do BCE valendo, caiu mesmo", "Piso 154, Ueda 5ª"],
    },
    "GBP/JPY": {
        "en": ["206.44 down 28 on hot PCE", "Floor 216, widest on the desk", "Christmas gates everything"],
        "pt": ["206,44 cai 28 no PCE quente", "Piso 216, o maior da mesa", "Natal trava tudo"],
    },
}

NEWS_ITEM_JS = r'''                {
                    date: "23/12/2026",
                    category: "macro",
                    impact: "high",
                    pairs: ["EUR/USD", "USD/JPY", "AUD/USD", "GBP/USD", "EUR/JPY", "GBP/JPY"],
                    pt: {
                        headline: "Edição de quarta: PCE quente (núcleo 3,4%) dispara o short do euro — PIB 4,3%, ata do BoJ hawkish, rali de Natal",
                        summary: "Edição de quarta 23/12/2026, sobre o fixing BCE/Frankfurter de quarta (613 pregões). PCE de novembro quente às 13:30 GMT: núcleo +0,2% m/m com 3,4% a/a (máxima em 3 anos, acima dos 3,3% esperados), cheio 3,8% a/a (acima dos 3,7% esperados); PIB final do 3T confirmado em 4,3%, claims em 181 mil, duráveis fracos em -1,6% — alta do Fed em janeiro a ~85%. EUR/USD 1,0678 (−0,11%) fechou na mínima de 9 meses e o SHORT DISPAROU a 1,0678 (stop 1,0754, alvo 1,0550, expira 08/01) — no dia em que a alta do BCE a 2,75% passou a valer. USD/JPY 161,76 (+0,05%) colado no teto com a ata do BoJ pedindo mais altas e Ueda falando quinta. AUD/USD 0,6496 (+0,02%) parado: short ABERTO a -0,33R, expira 30/12. GBP/USD 1,2762 (−0,19%) a 2 pips da mínima sem romper; EUR/JPY 172,73 (−0,06%) a 8 pips do fundo; GBP/JPY 206,44 (−0,14%) no meio do range. Tape: S&P 7.378 (+0,82%), DXY ~106,4 (+0,2%), ouro futuro ~$3.640 (+0,9%), 10Y ~5,03%, WTI ~$81,30 (−3,6%). Pela frente: véspera de Natal quinta (fecha cedo, Ueda fala), Natal sexta, reabre segunda 28/12 — sem ticket novo.\",
                        take: "Dois tickets abertos, zero pressa: o PCE quente disparou o short do euro e a mesa protege os dois até o Natal passar."
                    },
                    en: {
                        headline: "Wednesday edition: hot PCE (core 3.4%) fires the euro short — GDP 4.3%, hawkish BoJ minutes, Santa rally",
                        summary: "Wednesday 23/12/2026 edition, on Wednesday's ECB/Frankfurter fixing (613 sessions). Hot November PCE at 13:30 GMT: core +0.2% m/m with 3.4% y/y (a 3-year high, above the 3.3% eyed), headline 3.8% y/y (above the 3.7% eyed); final Q3 GDP confirmed at 4.3%, claims at 181k, soft durables at -1.6% — January Fed hike at ~85%. EUR/USD 1.0678 (−0.11%) closed on the 9-month low and the SHORT FIRED at 1.0678 (stop 1.0754, target 1.0550, expires 08/01) — the day the ECB hike to 2.75% took effect. USD/JPY 161.76 (+0.05%) glued to the ceiling with the BoJ minutes calling for more hikes and Ueda speaking Thursday. AUD/USD 0.6496 (+0.02%) pinned: short OPEN at -0.33R, expires 30/12. GBP/USD 1.2762 (−0.19%) 2 pips off the low unbroken; EUR/JPY 172.73 (−0.06%) 8 pips off the bottom; GBP/JPY 206.44 (−0.14%) mid-range. Tape: S&P 7,378 (+0.82%), DXY ~106.4 (+0.2%), gold futures ~$3,640 (+0.9%), 10Y ~5.03%, WTI ~$81.30 (−3.6%). Ahead: Christmas Eve Thursday (early close, Ueda speaks), Christmas Friday, reopen Monday 28/12 — no fresh ticket.\",
                        take: "Two open tickets, zero rush: hot PCE fired the euro short and the desk protects both through Christmas."
                    }
                },
'''

NEWS_CARD = r'''                <!-- News 23/12/2026: Wednesday edition; hot PCE fires the euro short; GDP 4.3%; BoJ minutes hawkish; Santa rally -->
                <article class="news-card">
                    <div class="news-card-top">
                        <span class="news-cat"><span class="lang-en">Macro Data</span><span class="lang-pt" style="display:none;">Dados Macro</span></span>
                        <span class="impact-badge high"><span class="lang-en">High Impact</span><span class="lang-pt" style="display:none;">Impacto Alto</span></span>
                        <span class="news-date">23/12/2026</span>
                    </div>
                    <h2 class="news-title">
                        <span class="lang-en">Wednesday edition: hot PCE (core 3.4%) fires the euro short — GDP 4.3%, hawkish BoJ minutes, Santa rally</span>
                        <span class="lang-pt" style="display:none;">Edição de quarta: PCE quente (núcleo 3,4%) dispara o short do euro — PIB 4,3%, ata do BoJ hawkish, rali de Natal</span>
                    </h2>
                    <p class="news-summary">
                        <span class="lang-en">Wednesday 23/12/2026 edition, on Wednesday's ECB/Frankfurter fixing (613 sessions). Hot November PCE at 13:30 GMT: core +0.2% m/m with 3.4% y/y (a 3-year high, above the 3.3% eyed), headline 3.8% y/y (above the 3.7% eyed); final Q3 GDP confirmed at 4.3%, claims at 181k, soft durables at -1.6% — January Fed hike at ~85%. EUR/USD 1.0678 (−0.11%) closed on the 9-month low and the SHORT FIRED at 1.0678 (stop 1.0754, target 1.0550, expires 08/01) — the day the ECB hike to 2.75% took effect. USD/JPY 161.76 (+0.05%) glued to the ceiling with the BoJ minutes calling for more hikes and Ueda speaking Thursday. AUD/USD 0.6496 (+0.02%) pinned: short OPEN at -0.33R, expires 30/12. GBP/USD 1.2762 (−0.19%) 2 pips off the low unbroken; EUR/JPY 172.73 (−0.06%) 8 pips off the bottom; GBP/JPY 206.44 (−0.14%) mid-range. Tape: S&P 7,378 (+0.82%), DXY ~106.4 (+0.2%), gold futures ~$3,640 (+0.9%), 10Y ~5.03%, WTI ~$81.30 (−3.6%). Ahead: Christmas Eve Thursday (early close, Ueda speaks), Christmas Friday, reopen Monday 28/12 — no fresh ticket.</span>
                        <span class="lang-pt" style="display:none;">Edição de quarta 23/12/2026, sobre o fixing BCE/Frankfurter de quarta (613 pregões). PCE de novembro quente às 13:30 GMT: núcleo +0,2% m/m com 3,4% a/a (máxima em 3 anos, acima dos 3,3% esperados), cheio 3,8% a/a (acima dos 3,7% esperados); PIB final do 3T confirmado em 4,3%, claims em 181 mil, duráveis fracos em -1,6% — alta do Fed em janeiro a ~85%. EUR/USD 1,0678 (−0,11%) fechou na mínima de 9 meses e o SHORT DISPAROU a 1,0678 (stop 1,0754, alvo 1,0550, expira 08/01) — no dia em que a alta do BCE a 2,75% passou a valer. USD/JPY 161,76 (+0,05%) colado no teto com a ata do BoJ pedindo mais altas e Ueda falando quinta. AUD/USD 0,6496 (+0,02%) parado: short ABERTO a -0,33R, expira 30/12. GBP/USD 1,2762 (−0,19%) a 2 pips da mínima sem romper; EUR/JPY 172,73 (−0,06%) a 8 pips do fundo; GBP/JPY 206,44 (−0,14%) no meio do range. Tape: S&P 7.378 (+0,82%), DXY ~106,4 (+0,2%), ouro futuro ~$3.640 (+0,9%), 10Y ~5,03%, WTI ~$81,30 (−3,6%). Pela frente: véspera de Natal quinta (fecha cedo, Ueda fala), Natal sexta, reabre segunda 28/12 — sem ticket novo.</span>
                    </p>
                    <div class="news-take">
                        <span class="take-tag"><span class="lang-en">Desk take</span><span class="lang-pt" style="display:none;">Leitura da mesa</span></span>
                        <span class="lang-en">Two open tickets, zero rush: hot PCE fired the euro short and the desk protects both through Christmas.</span>
                        <span class="lang-pt" style="display:none;">Dois tickets abertos, zero pressa: o PCE quente disparou o short do euro e a mesa protege os dois até o Natal passar.</span>
                    </div>
                    <div class="news-pairs">
                        <span class="np-label"><span class="lang-en">Watch</span><span class="lang-pt" style="display:none;">Acompanhar</span></span>
                        <a href="eur-usd.html" class="pair-link-chip">EUR/USD</a><a href="usd-jpy.html" class="pair-link-chip">USD/JPY</a><a href="aud-usd.html" class="pair-link-chip">AUD/USD</a><a href="gbp-usd.html" class="pair-link-chip">GBP/USD</a><a href="eur-jpy.html" class="pair-link-chip">EUR/JPY</a><a href="gbp-jpy.html" class="pair-link-chip">GBP/JPY</a>
                    </div>
                </article>

'''

NEW_CAL = '''                <div class="cal-cell">
                    <span class="cal-date">24/12</span>
                    <span class="cal-event"><span class="lang-en">Christmas Eve early close · Ueda speaks</span><span class="lang-pt" style="display:none;">Véspera de Natal, fecha cedo · Ueda fala</span></span>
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
        'nextEvent: "PCE + GDP Wed · Christmas Eve Thu · Christmas Fri"',
        'nextEvent: "Christmas Eve Thu · Christmas Fri · Reopen Mon 28th"',
        "nextEvent EN")
    idx = rep(idx,
        'nextEvent: "PCE + PIB 4ª · Véspera 5ª · Natal 6ª"',
        'nextEvent: "Véspera 5ª · Natal 6ª · reabre 2ª 28/12"',
        "nextEvent PT")
    idx = rep(idx,
        "612 daily sessions (01/08/2024–22/12/2026)",
        "613 daily sessions (01/08/2024–23/12/2026)",
        "dataBasis EN")
    idx = rep(idx,
        "612 pregões (01/08/2024 a 22/12/2026)",
        "613 pregões (01/08/2024 a 23/12/2026)",
        "dataBasis PT")

    start = idx.find("        const forexData = {")
    end = idx.find("        /* ==========================================\n           B. Market metadata")
    if start < 0 or end < 0:
        raise SystemExit("forexData markers missing")
    idx = idx[:start] + "        const forexData = " + json.dumps(DATA, ensure_ascii=False, indent=4) + ";\n\n" + idx[end:]

    d0 = idx.find("        const dailyChanges = {")
    d1 = idx.find("        const macroDrivers = {")
    changes = {
        "EUR/USD": "-0.11%", "USD/JPY": "+0.05%", "AUD/USD": "+0.02%",
        "GBP/USD": "-0.19%", "EUR/JPY": "-0.06%", "GBP/JPY": "-0.14%",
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
    assert len(ledger["watching"]) == 1 and ledger["watching"][0]["pair"] == "EUR/USD"
    assert len(ledger["open"]) == 1 and ledger["open"][0]["pair"] == "AUD/USD"
    eur = ledger["watching"][0]
    assert eur["reportDate"] == "22/12/2026" and eur["direction"] == "short"
    assert eur["stop"] == 1.0754 and eur["target"] == 1.055
    # Resolution: Wed 23/12 close 1.06781 under Tuesday's 1.0690 (post-PCE/GDP)
    # -> triggered. Same close crosses neither 1.0754 nor 1.0550 -> open.
    eur["entry"] = 1.06781
    eur["entryDate"] = "23/12/2026"
    eur["note"] = ("triggered at the 23/12 close: the 22/12 close 1.0690 broke under the 1.0704 base "
                   "and the 23/12 close 1.06781 confirmed under Tuesday's post-PCE/GDP (core 3.4% "
                   "3y-high, GDP 4.3% confirmed) — close-based stop 1.0754 / target 1.0550, "
                   "10-session expiry at the 08/01 close; entry 12 pips under the 1.0690 ref")
    aud = ledger["open"][0]
    assert aud["entry"] == 0.64421 and aud["stop"] == 0.6605 and aud["target"] == 0.635
    # Resolution: Wed 23/12 close 0.64965 — neither 0.6605 nor 0.6350
    # close-crossed (6 sessions since the 15/12 entry) -> stays open.
    old_tail = ("Tue 0.64952 extended on the RBA minutes' hawkish hold (unanimous 4.85%, "
                "restrictive 'for a time') — neither level close-crossed, still open")
    new_tail = ("Tue 0.64952 extended on the RBA minutes' hawkish hold (unanimous 4.85%, "
                "restrictive 'for a time'), Wed 0.64965 pinned flat post-PCE (hot core 3.4%, "
                "GDP 4.3%) — neither level close-crossed, still open")
    assert aud["note"].count(old_tail) == 1
    aud["note"] = aud["note"].replace(old_tail, new_tail)
    ledger["open"] = [aud, eur]
    ledger["watching"] = []
    ledger["meta"]["lastUpdated"] = "23/12/2026"
    with open(LEDGER, "w", encoding="utf-8", newline="\n") as f:
        json.dump(ledger, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("ledger: EUR/USD watching -> open at 1.06781 (23/12); AUD/USD open rides (-0.33R)")

    with open(NEWS, encoding="utf-8") as f:
        news = f.read()
    news = rep(news,
        "Market Wire · Euro Breaks, RBA Holds, PCE Wednesday",
        "Market Wire · Hot PCE, Euro Short Fires, Santa Rally",
        "news kicker EN")
    news = rep(news,
        "Telégrafo da Mesa · Euro Rompe, RBA Mantém, PCE Quarta",
        "Telégrafo da Mesa · PCE Quente, Short do Euro Dispara, Rali de Natal",
        "news kicker PT")
    if news.count(OLD_TS) != 2:
        raise SystemExit("expected 2 news timestamps, found %d" % news.count(OLD_TS))
    news = news.replace(OLD_TS, TS)
    news = rep(news,
        "6 pairs · EUR breakdown · RBA 4.85% hold · PCE + GDP Wed",
        "6 pairs · core PCE 3.4% · GDP 4.3% · EUR short fired",
        "news meta EN")
    news = rep(news,
        "6 pares · rompimento do euro · RBA mantém 4,85% · PCE + PIB 4ª",
        "6 pares · núcleo PCE 3,4% · PIB 4,3% · short de EUR disparou",
        "news meta PT")
    start = news.find('                <div class="cal-cell">')
    end = news.find("            </div>\n        </section>", start)
    if start < 0 or end < 0:
        raise SystemExit("calendar block missing")
    news = news[:start] + NEW_CAL + "\n" + news[end:]
    marker = "                <!-- News 22/12/2026:"
    if marker not in news:
        raise SystemExit("news marker missing")
    news = news.replace(marker, NEWS_CARD + marker, 1)
    with open(NEWS, "w", encoding="utf-8", newline="\n") as f:
        f.write(news)
    print("news.html patched")

    with open(SITEMAP, encoding="utf-8") as f:
        sm = f.read()
    n = sm.count("2026-12-22")
    if n != 9:
        raise SystemExit("expected 9 sitemap dates, found %d" % n)
    sm = sm.replace("2026-12-22", "2026-12-23")
    with open(SITEMAP, "w", encoding="utf-8", newline="\n") as f:
        f.write(sm)
    print("sitemap patched")

    with open(VERIFY, encoding="utf-8") as f:
        v = f.read()
    v = rep(v, 'TODAY_TS = "22/12/2026 23:04 UTC"', 'TODAY_TS = "%s"' % TS, "verify TODAY_TS")
    v = rep(v,
        'TODAY_DATE = "22/12/2026"  # report edition: 22/12/2026, on the 22/12/2026 basis session',
        'TODAY_DATE = "23/12/2026"  # report edition: 23/12/2026, on the 23/12/2026 basis session',
        "verify TODAY_DATE")
    v = rep(v,
        'TICKER = [("EUR/USD","-0.16%"),("USD/JPY","+0.04%"),("AUD/USD","+0.19%"),\n'
        '          ("GBP/USD","+0.00%"),("EUR/JPY","-0.12%"),("GBP/JPY","+0.04%")]',
        'TICKER = [("EUR/USD","-0.11%"),("USD/JPY","+0.05%"),("AUD/USD","+0.02%"),\n'
        '          ("GBP/USD","-0.19%"),("EUR/JPY","-0.06%"),("GBP/JPY","-0.14%")]',
        "verify TICKER")
    with open(VERIFY, "w", encoding="utf-8", newline="\n") as f:
        f.write(v)
    print("verify constants patched")

if __name__ == "__main__":
    main()
