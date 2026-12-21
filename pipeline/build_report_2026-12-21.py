#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""21/12/2026 Monday edition, on the Monday 21/12 ECB fixing (611 sessions).

The super week re-dealt the map: the BoE shocked with a 5-4 HOLD at 4.00%
(Bailey's swing vote; next Feb 4), the ECB hiked as eyed (+25bp to 2.75%,
no guidance, de Cos takes over Feb 8) and the BoJ hiked as eyed (+25bp to
1.50% in a 7-2 vote, yen shrugged). Wednesday printed fresh 9-month lows in
EUR/USD (1.0704), AUD/USD (0.6401) and GBP/USD (1.2760); Thursday printed
them in EUR/JPY (172.65) and GBP/JPY (205.91, first under Sep's 207.91).
USD/JPY spiked to 162.04 (spot 162.26, first 162 since July's joint op) on
hot US PPI, plunged to 161.19 Thursday on unconfirmed intervention talk,
and printed a golden cross — bull map, untradeable tape. The 12/12 AUD/USD
short TRIGGERED Tuesday at 0.64421 (Mon 0.64851 broke, Tue 0.64421 confirmed
post-China-miss) and rides open (-0.25R, stop 0.6605 / target 0.6350,
expiry 30/12). No new tickets into Christmas: all six WAIT for fresh setups.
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
OLD_TS = "12/12/2026 18:15 UTC"
BASIS = "611 sessions, 01/08/2024 to 21/12/2026"
BASIS_PT = "611 pregões, 01/08/2024 a 21/12/2026"

def pair(quote, bias, bias_type, pt, en):
    return {"quote": quote, "bias": bias, "biasType": bias_type, "pt": pt, "en": en}

EUR = pair("1.0707", "BAIXA", "bear",
    pt={
        "fundamental": "Edição de segunda 21/12/2026, sobre a taxa de referência BCE/Frankfurter de segunda 21/12/2026: o EUR/USD fechou em 1,0707, estável +0,03% (+3 pips) a partir de 1,0704 — o quarto pregão pinado na mínima de 9 meses (quarta 1,0704, quinta 1,0711, sexta 1,0704). A super semana esmagou e depois parou: segunda 1,0754, terça 1,0733, quarta 1,0704; a alta do BCE na quinta (+25 pb para 2,75%, refi 2,90%, como esperado, sem guidance de Lagarde, valendo 23/12) mal repicou a 1,0711, e a sexta reimprimiu 1,0704. Lagarde preside só até 3-4/2 (de Cos assume em 8/2) com as projeções vendo a inflação de 2027 mais quente. Quarta traz PCE + PIB final dos EUA às 13:30 GMT e quinta é véspera de Natal: não há rompimento novo para perseguir no tape morto. O piso de 1,5σ20 é de 50 pips. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sob a SMA200 (1,1412) com a SMA50 (1,1020) abaixo dela — alinhamento de baixa pleno. A mínima de 10/20 pregões e de 9 meses segue 1,0704 (quarta, reimpressa na sexta), 3 pips abaixo. A máxima de 10 pregões é 1,0880 (09/12, dia do FOMC). A de 20 pregões é 1,0975 (26/11).",
        "support": "1,0704 (a mínima de 9 meses, impressa quarta e sexta, 3 pips abaixo).",
        "resistance": "1,0711 (o fechamento de quinta, 4 pips acima) e 1,0754 (o fechamento da segunda).",
        "priceAction": "Quatro pregões pinados em 1,0704-1,0711: nem a alta do BCE tirou o euro do fundo. Sem rompimento novo, sem ticket.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Nenhum gatilho impresso: a base de 1,0704 segura há quatro pregões. Um short novo pede dois fechamentos sob 1,0704 — a confirmação cairia na quarta do PCE ou na véspera de Natal. Sem gatilho — reavaliar depois do Natal.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "Mapa de baixa com o preço colado na mínima e o calendário morto. Perseguir rompimento na véspera de Natal não é ticket."
    },
    en={
        "fundamental": "Monday 21/12/2026 edition, on the Monday 21/12/2026 ECB/Frankfurter reference rate: EUR/USD closed at 1.0707, flat +0.03% (+3 pips) from 1.0704 — the fourth session pinned on the 9-month low (Wed 1.0704, Thu 1.0711, Fri 1.0704). The super week crushed then stalled: Monday 1.0754, Tuesday 1.0733, Wednesday 1.0704; Thursday's ECB hike (+25bp to 2.75%, refi 2.90%, as eyed, no Lagarde guidance, effective Dec 23) barely bounced to 1.0711, and Friday reprinted 1.0704. Lagarde chairs only through Feb 3-4 (de Cos takes over Feb 8) with projections seeing hotter 2027 inflation. Wednesday brings US PCE + final GDP at 13:30 GMT and Thursday is Christmas Eve: there is no fresh breakdown to chase on dead tape. The 1.5-sigma20 floor is 50 pips. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close under the SMA200 (1.1412) with the SMA50 (1.1020) below it — full bear alignment. The 10/20-day and 9-month low is still 1.0704 (Wednesday, reprinted Friday), 3 pips below. The 10-day high is 1.0880 (Dec 9, FOMC day). The 20-day high is 1.0975 (Nov 26).",
        "support": "1.0704 (the 9-month low, printed Wed and Fri, 3 pips below).",
        "resistance": "1.0711 (Thursday's close, 4 pips above) and 1.0754 (Monday's close).",
        "priceAction": "Four sessions pinned at 1.0704-1.0711: not even the ECB hike lifted the euro off the bottom. No fresh breakdown, no ticket.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No trigger printed: the 1.0704 base has held four sessions. A fresh short needs two closes under 1.0704 — the confirmation would land on PCE Wednesday or Christmas Eve. No trigger — reassess after Christmas.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "Bear map with price glued to the low and a dead calendar. Chasing a breakdown into Christmas Eve is not a ticket."
    })

USDJPY = pair("161.62", "ALTA", "bull",
    pt={
        "fundamental": "Edição de segunda 21/12/2026, sobre a taxa de referência BCE/Frankfurter de segunda 21/12/2026: o USD/JPY fechou em 161,62, subindo +0,07% (+12 pips) a partir de 161,50. A semana beijou a linha do MoF: segunda 161,87 (spot 161,99), terça 162,04 (spot 162,10-162,26 no PPI americano quente, primeiro 162 desde a operação conjunta de julho), quarta 162,01, quinta 161,19 (o mergulho, maior queda diária desde 20/11, com conversa de intervenção nunca confirmada), sexta 161,50 (BoJ subiu +25 pb para 1,50% em 7-2, e o iene encolheu os ombros). O G20 de 14-15/12 (Declaração de Doral) renovou o texto de 2021 sem acordo de câmbio — Washington sem incentivo para co-intervir. E o cruzamento dourado saiu: SMA50 (159,32) sobre a SMA200 (159,27). Mapa de ALTA, tape inoperável. O piso segue em 2,5σ20 (136 pips) com a retórica do MoF ativa. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento acima da SMA200 (159,27) com a SMA50 (159,32) acima dela por 5 pips — alinhamento de ALTA, cruzamento dourado impresso. A máxima de 10/20 pregões é 162,04 (terça), 42 pips acima. A mínima de 10 pregões é 160,66 (08/12); a de 20 é 159,07 (24/11). O intervalo de 9 meses segue 163,91/153,27.",
        "support": "161.19 (o fechamento do mergulho de quinta, 43 pips abaixo).",
        "resistance": "162.04 (a máxima de 10/20 pregões, 42 pips acima) e 162,26 (o pico spot da semana).",
        "priceAction": "Terça beijou 162,04, quinta mergulhou a 161,19, sexta ignorou a alta do BoJ. Cruzamento dourado sob o MoF. Sem ticket.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Nenhum gatilho operável: o rompimento de compra sobre 162,04 compraria DENTRO da linha do MoF (zona 162-163, Katayama prometendo agir) com piso de 136 pips na semana do Natal; a âncora de retração (SMA200 159,27) está 235 pips abaixo, inalcançável. Mapa de alta, tape que não se opera. Sem gatilho.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "O primeiro mapa de alta do par em meses chegou junto com o MoF acordado e o Natal. Comprar a linha de intervenção não é ticket."
    },
    en={
        "fundamental": "Monday 21/12/2026 edition, on the Monday 21/12/2026 ECB/Frankfurter reference rate: USD/JPY closed at 161.62, up +0.07% (+12 pips) from 161.50. The week kissed the MoF line: Monday 161.87 (spot 161.99), Tuesday 162.04 (spot 162.10-162.26 on hot US PPI, the first 162 since July's joint operation), Wednesday 162.01, Thursday 161.19 (the plunge, largest daily fall since Nov 20, on never-confirmed intervention talk), Friday 161.50 (the BoJ hiked +25bp to 1.50% in a 7-2 vote, and the yen shrugged). The Dec 14-15 G20 (Doral Declaration) renewed the 2021 language with no currency deal — Washington has no incentive to co-intervene. And the golden cross printed: SMA50 (159.32) over SMA200 (159.27). BULL map, untradeable tape. The floor stays at 2.5-sigma20 (136 pips) with MoF rhetoric active. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close above the SMA200 (159.27) with the SMA50 (159.32) above it by 5 pips — BULL alignment, golden cross printed. The 10/20-day high is 162.04 (Tuesday), 42 pips above. The 10-day low is 160.66 (Dec 8); the 20-day low is 159.07 (Nov 24). The 9-month range is still 163.91/153.27.",
        "support": "161.19 (Thursday's plunge close, 43 pips below).",
        "resistance": "162.04 (the 10/20-day high, 42 pips above) and 162.26 (the week's spot peak).",
        "priceAction": "Tuesday kissed 162.04, Thursday plunged to 161.19, Friday ignored the BoJ hike. Golden cross under the MoF. No ticket.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No tradeable trigger: the breakout buy over 162.04 would buy INTO the MoF line (the 162-163 danger zone, Katayama promising action) with a 136-pip floor on Christmas week; the pullback anchor (SMA200 159.27) sits 235 pips below, unreachable. Bull map, tape that can't be traded. No trigger.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "The pair's first bull map in months arrived with the MoF awake and Christmas on. Buying the intervention line is not a ticket."
    })

AUD = pair("0.6483", "BAIXA", "bear",
    pt={
        "fundamental": "Edição de segunda 21/12/2026, sobre a taxa de referência BCE/Frankfurter de segunda 21/12/2026: o AUD/USD fechou em 0,6483, subindo +0,22% (+14 pips) a partir de 0,6468. A semana do ticket: segunda 0,6485 rompeu sob 0,6534 (a perna), terça 0,6452 confirmou abaixo da segunda já pós-dado da China (indústria 4,6%, varejo 0,5%, investimento -8,9% — erro geral) — SHORT DISPARADO a 0,6442; quarta afundou à mínima de 9 meses 0,6401 (a 51 pips do alvo 0,6350); quinta 0,6440 e sexta 0,6468 repicaram no emprego australiano misto (+17,9 mil, abaixo dos +25 mil, desemprego 4,8%, full-time -41,8 mil). O ticket segue ABERTO a -0,25R não realizado (stop 0,6605 / alvo 0,6350, expira no fechamento de 30/12). Ata do RBA terça 00:30 GMT. O piso de 1,5σ20 é de 59 pips. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sob a SMA200 (0,6992) com a SMA50 (0,6772) abaixo dela — alinhamento de baixa pleno. A mínima de 10/20 pregões e de 9 meses é 0,6401 (quarta), 82 pips abaixo. A máxima de 10 pregões é 0,6591 (09/12), colada na Fib 78,6% em 0,6584. A de 20 pregões é 0,6668 (27/11).",
        "support": "0.6401 (a mínima de 9 meses de quarta, 82 pips abaixo).",
        "resistance": "0.6500 (o redondo, 17 pips acima) e 0,6534 (a antiga linha do rompimento).",
        "priceAction": "O short disparou na terça, beijou 51 pips do alvo na quarta e devolveu 82 pips em três pregões. Ticket aberto respira; sem short novo.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Nenhum gatilho NOVO: nenhuma retração impressa (o preço está 100+ pips sob a prateleira 0,6584-0,6591) e a mesa não dobra short num repique de 82 pips na semana do Natal com o ticket original correndo. O short de 0,6442 segue — reavaliar entradas novas depois do Natal.",
        "stop": "N/A (sem operação nova; o short aberto mantém stop 0,6605).",
        "target": "N/A (sem operação nova; o short aberto mira 0,6350).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "Baixa alinhada e ticket aberto devolvendo parte do ganho. Dobrar a aposta contra o repique, na semana do Natal, não é ticket — é ansiedade."
    },
    en={
        "fundamental": "Monday 21/12/2026 edition, on the Monday 21/12/2026 ECB/Frankfurter reference rate: AUD/USD closed at 0.6483, up +0.22% (+14 pips) from 0.6468. The ticket week: Monday 0.6485 broke under 0.6534 (the leg), Tuesday 0.6452 confirmed under Monday post-China-data (industry 4.6%, retail 0.5%, investment -8.9% — a broad miss) — SHORT FIRED at 0.6442; Wednesday sank to the 9-month low 0.6401 (51 pips off the 0.6350 target); Thursday 0.6440 and Friday 0.6468 bounced on mixed AU jobs (+17.9k vs +25k eyed, unemployment 4.8%, full-time -41.8k). The ticket stays OPEN at -0.25R unrealized (stop 0.6605 / target 0.6350, expires at the 30/12 close). RBA minutes Tuesday 00:30 GMT. The 1.5-sigma20 floor is 59 pips. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close under the SMA200 (0.6992) with the SMA50 (0.6772) below it — full bear alignment. The 10/20-day and 9-month low is 0.6401 (Wednesday), 82 pips below. The 10-day high is 0.6591 (Dec 9), pinned to the 78.6% Fib at 0.6584. The 20-day high is 0.6668 (Nov 27).",
        "support": "0.6401 (Wednesday's 9-month low, 82 pips below).",
        "resistance": "0.6500 (the round, 17 pips above) and 0.6534 (the old breakdown line).",
        "priceAction": "The short fired Tuesday, kissed 51 pips off target Wednesday and handed back 82 pips in three sessions. The open ticket breathes; no fresh short.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No NEW trigger: no pullback printed (price sits 100+ pips under the 0.6584-0.6591 shelf) and the desk doesn't double-short an 82-pip bounce on Christmas week with the original ticket running. The 0.6442 short rides on — reassess fresh entries after Christmas.",
        "stop": "N/A (no new trade; the open short keeps stop 0.6605).",
        "target": "N/A (no new trade; the open short targets 0.6350).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "Aligned bear trend with the open ticket giving some back. Doubling into the bounce on Christmas week is not a ticket — it's anxiety."
    })

GBP = pair("1.2786", "BAIXA", "bear",
    pt={
        "fundamental": "Edição de segunda 21/12/2026, sobre a taxa de referência BCE/Frankfurter de segunda 21/12/2026: o GBP/USD fechou em 1,2786, caindo -0,09% (-11 pips) a partir de 1,2797. A semana da libra foi o CPI manso e o susto do BoE: segunda 1,2873, terça 1,2825, quarta 1,2760 (mínima de 9 meses, no dia do CPI de novembro em 3,6% — estável, abaixo dos 3,7% esperados, núcleo 2,8%); quinta 1,2774 com o BoE MANTENDO 4,00% num 5-4 chocante (voto de minerva de Bailey contra a alta a 4,25% precificada a ~85%; próxima decisão 4/2); sexta 1,2797. Surpresa dovish, e o preço assentou em 1,2760-1,2797 em vez de despencar. PIB final do RU na terça. O piso de 1,5σ20 é de 61 pips. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sob a SMA200 (1,3352) com a SMA50 (1,3171) abaixo dela — alinhamento de baixa pleno. A mínima de 10/20 pregões e de 9 meses é 1,2760 (quarta), 25 pips abaixo. A máxima de 10 pregões é 1,3047 (09/12, dia do FOMC). A de 20 pregões é 1,3121 (27/11).",
        "support": "1,2760 (a mínima de 9 meses de quarta, 25 pips abaixo).",
        "resistance": "1,2797 (o fechamento de sexta, 11 pips acima) e 1,2873 (o fechamento da segunda).",
        "priceAction": "CPI manso, BoE dovish, e a libra assentou em vez de cair: três pregões em 1,2760-1,2797. Base sem gatilho.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Nenhum gatilho impresso: a base de três pregões sobre 1,2760 não rompeu. Um short novo pede dois fechamentos sob 1,2760 — a confirmação cairia na véspera de Natal. Sem gatilho — reavaliar depois do Natal.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "A surpresa dovish do BoE era para afundar a libra; ela assentou. Vender a base firme na semana do Natal não é ticket."
    },
    en={
        "fundamental": "Monday 21/12/2026 edition, on the Monday 21/12/2026 ECB/Frankfurter reference rate: GBP/USD closed at 1.2786, down -0.09% (-11 pips) from 1.2797. Sterling's week was the tame CPI and the BoE shock: Monday 1.2873, Tuesday 1.2825, Wednesday 1.2760 (9-month low, on November CPI at 3.6% — unchanged, under the 3.7% eyed, core 2.8%); Thursday 1.2774 as the BoE HELD 4.00% in a shocking 5-4 (Bailey's swing vote against the ~85%-priced hike to 4.25%; next decision Feb 4); Friday 1.2797. Dovish surprise, and price based at 1.2760-1.2797 instead of waterfalling. UK final GDP Tuesday. The 1.5-sigma20 floor is 61 pips. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close under the SMA200 (1.3352) with the SMA50 (1.3171) below it — full bear alignment. The 10/20-day and 9-month low is 1.2760 (Wednesday), 25 pips below. The 10-day high is 1.3047 (Dec 9, FOMC day). The 20-day high is 1.3121 (Nov 27).",
        "support": "1.2760 (Wednesday's 9-month low, 25 pips below).",
        "resistance": "1.2797 (Friday's close, 11 pips above) and 1.2873 (Monday's close).",
        "priceAction": "Tame CPI, dovish BoE, and sterling based instead of falling: three sessions at 1.2760-1.2797. A base with no trigger.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No trigger printed: the three-session base over 1.2760 never broke. A fresh short needs two closes under 1.2760 — the confirmation would land on Christmas Eve. No trigger — reassess after Christmas.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "The BoE's dovish shock was supposed to sink sterling; it based instead. Shorting a firm base on Christmas week is not a ticket."
    })

EURJPY = pair("173.05", "BAIXA", "bear",
    pt={
        "fundamental": "Edição de segunda 21/12/2026, sobre a taxa de referência BCE/Frankfurter de segunda 21/12/2026: o EUR/JPY fechou em 173,05, subindo +0,10% (+18 pips) a partir de 172,87. O cruzado derreteu a semana inteira ATRAVÉS da alta do próprio BCE: segunda 174,07, terça 173,92, quarta 173,42, quinta 172,65 (mínima de 9 meses, no dia do +25 pb para 2,75%), sexta 172,87 (BoJ a 1,50%, morno). O euro nem contra o iene — que o BoJ acabou de encarecer — conseguiu repicar: baixa relativa escancarada. O piso segue em 2,5σ20 (157 pips) com a retórica do MoF ativa e sem intervenção confirmada. Os dois BCs do cruzado já decidiram; resta o Natal. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sob a SMA200 (181,75) com a SMA50 (175,54) abaixo dela — alinhamento de baixa pleno. A mínima de 10/20 pregões e de 9 meses é 172,65 (quinta), 40 pips abaixo. A máxima de 10/20 pregões é 175,37 (09/12, dia do FOMC), 233 pips acima.",
        "support": "172.65 (a mínima de 9 meses de quinta, 40 pips abaixo).",
        "resistance": "173.42 (o fechamento de quarta, 37 pips acima) e 174,07 (o fechamento da segunda).",
        "priceAction": "Cinco pregões de queda através da alta do BCE; sexta e segunda somaram 40 pips de respiro. Fundo sem gatilho.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "Nenhum rompimento por perto: segunda fechou 40 pips sobre 172,65, e o piso de 157 pips não cabe em nenhum short daqui na semana do Natal. Sem gatilho — reavaliar depois do Natal.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "O cruzado caiu na semana dos dois BCs dele e agora basifica no Natal. Não há gatilho mecânico à vista."
    },
    en={
        "fundamental": "Monday 21/12/2026 edition, on the Monday 21/12/2026 ECB/Frankfurter reference rate: EUR/JPY closed at 173.05, up +0.10% (+18 pips) from 172.87. The cross melted all week THROUGH its own ECB's hike: Monday 174.07, Tuesday 173.92, Wednesday 173.42, Thursday 172.65 (9-month low, on the +25bp day to 2.75%), Friday 172.87 (BoJ to 1.50%, muted). The euro couldn't bounce even against the yen — which the BoJ just made dearer: glaring relative weakness. The floor stays at 2.5-sigma20 (157 pips) with MoF rhetoric active and no confirmed intervention. Both of the cross's central banks have decided; only Christmas is left. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close under the SMA200 (181.75) with the SMA50 (175.54) below it — full bear alignment. The 10/20-day and 9-month low is 172.65 (Thursday), 40 pips below. The 10/20-day high is 175.37 (Dec 9, FOMC day), 233 pips above.",
        "support": "172.65 (Thursday's 9-month low, 40 pips below).",
        "resistance": "173.42 (Wednesday's close, 37 pips above) and 174.07 (Monday's close).",
        "priceAction": "Five falling sessions through the ECB hike; Friday and Monday added 40 pips of breathing room. A bottom with no trigger.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "No breakdown is near: Monday closed 40 pips over 172.65, and the 157-pip floor fits no short from here on Christmas week. No trigger — reassess after Christmas.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "The cross fell through both of its central banks' week and now bases into Christmas. There is no mechanical trigger in sight."
    })

GBPJPY = pair("206.64", "BAIXA", "bear",
    pt={
        "fundamental": "Edição de segunda 21/12/2026, sobre a taxa de referência BCE/Frankfurter de segunda 21/12/2026: o GBP/JPY fechou em 206,64, estável -0,01% (-2 pips) a partir de 206,66. A semana do susto duplo: segunda 208,38, terça 207,82, quarta 206,73, quinta 205,91 (mínima de 9 meses — a primeira abaixo dos 207,91 de setembro — no dia em que o BoE MANTEVE 4,00% no 5-4), sexta 206,66 (+75 pips num estalo, com o BoJ morno a 1,50% e o rali de risco: S&P +3,3% na semana). Dovish no BoE, morno no BoJ: semana de -172 pips de segunda a sexta. O piso segue em 2,5σ20: 217 pips. Indicadores calculados da série diária BCE/Frankfurter (" + BASIS_PT + ").",
        "trend": "Fechamento sob a SMA200 (212,65) e sob a SMA50 (209,81), com a SMA50 sob a SMA200 — alinhamento de baixa pleno. A mínima de 10/20 pregões e de 9 meses é 205,91 (quinta), 73 pips abaixo. A máxima de 10/20 pregões é 210,31 (09/12, dia do FOMC), 367 pips acima.",
        "support": "205.91 (a mínima de 9 meses de quinta, 73 pips abaixo).",
        "resistance": "206.73 (o fechamento de quarta, 9 pips acima) e 207,82 (o fechamento de terça).",
        "priceAction": "Quinta furou a mínima de 9 meses no susto do BoE; sexta estalou +75. Segunda zerou. Fundo reparado, sem gatilho.",
        "recommendation": "AGUARDAR OUTRO GATILHO",
        "trigger": "O rompimento de quinta foi meio reparado na sexta (+75 pips). Um short novo pede dois fechamentos sob 205,91 — com piso de 217 pips na semana do Natal, a geometria não fecha. Sem gatilho — reavaliar depois do Natal.",
        "stop": "N/A (sem operação).",
        "target": "N/A (sem operação).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "O cruzado mais volátil da semana (susto BoE + estalo pós-BoJ) dormiu zerado no Natal. Short novo pede prova nova com tape de verdade."
    },
    en={
        "fundamental": "Monday 21/12/2026 edition, on the Monday 21/12/2026 ECB/Frankfurter reference rate: GBP/JPY closed at 206.64, flat -0.01% (-2 pips) from 206.66. The double-scare week: Monday 208.38, Tuesday 207.82, Wednesday 206.73, Thursday 205.91 (9-month low — the first under September's 207.91 — on the day the BoE HELD 4.00% in the 5-4), Friday 206.66 (+75 pips in a snap, with the BoJ a muted 1.50% and the risk rally: S&P +3.3% on the week). Dovish at the BoE, muted at the BoJ: a -172-pip week Monday to Friday. The floor stays at 2.5-sigma20: 217 pips. Indicators computed from the ECB/Frankfurter daily series (" + BASIS + ").",
        "trend": "Close under the SMA200 (212.65) and under the SMA50 (209.81), with the SMA50 under the SMA200 — full bear alignment. The 10/20-day and 9-month low is 205.91 (Thursday), 73 pips below. The 10/20-day high is 210.31 (Dec 9, FOMC day), 367 pips above.",
        "support": "205.91 (Thursday's 9-month low, 73 pips below).",
        "resistance": "206.73 (Wednesday's close, 9 pips above) and 207.82 (Tuesday's close).",
        "priceAction": "Thursday broke the 9-month low on the BoE shock; Friday snapped +75. Monday printed flat. Repaired bottom, no trigger.",
        "recommendation": "WAIT FOR ANOTHER TRIGGER",
        "trigger": "Thursday's breakdown was half-repaired Friday (+75 pips). A fresh short needs two closes under 205.91 — with a 217-pip floor on Christmas week, the geometry doesn't close. No trigger — reassess after Christmas.",
        "stop": "N/A (no trade).",
        "target": "N/A (no trade).",
        "rr": "N/A",
        "rrValue": 0,
        "justification": "The week's wildest cross (BoE shock + post-BoJ snap) slept flat into Christmas. A fresh short needs fresh proof on real tape."
    })

DATA = {
    "EUR/USD": EUR, "USD/JPY": USDJPY, "AUD/USD": AUD,
    "GBP/USD": GBP, "EUR/JPY": EURJPY, "GBP/JPY": GBPJPY,
}
DRIVERS = {
    "EUR/USD": {
        "en": ["1.0707 pinned 4 sessions on the low", "ECB hikes to 2.75, euro unmoved", "No chase into Christmas Eve"],
        "pt": ["1,0707 pinado 4 pregões na mínima", "BCE sobe a 2,75, euro parado", "Sem perseguição na véspera de Natal"],
    },
    "USD/JPY": {
        "en": ["161.62, golden cross printed", "162 kissed, MoF awake, no action", "Bull map, untradeable tape"],
        "pt": ["161,62, cruzamento dourado", "162 beijado, MoF acordado, sem ação", "Mapa de alta, tape inoperável"],
    },
    "AUD/USD": {
        "en": ["0.6483, short fired Tue at 0.6442", "51 pips off target, now minus 0.25R", "Open ticket rides, no double"],
        "pt": ["0,6483, short disparou 3ª a 0,6442", "51 pips do alvo, agora menos 0,25R", "Ticket aberto segue, sem dobra"],
    },
    "GBP/USD": {
        "en": ["1.2786 bases after BoE shock hold", "CPI 3.6 tame, 5-4 vote dovish", "Firm base, no Christmas short"],
        "pt": ["1,2786 assenta após susto do BoE", "CPI 3,6 manso, 5-4 dovish", "Base firme, sem short no Natal"],
    },
    "EUR/JPY": {
        "en": ["173.05 fell through ECB hike week", "Both CBs done, floor 157", "Bases into Christmas, no trigger"],
        "pt": ["173,05 caiu na semana do BCE", "Dois BCs resolvidos, piso 157", "Assenta no Natal, sem gatilho"],
    },
    "GBP/JPY": {
        "en": ["206.64 flat after BoE-break snap", "New 9-month low 205.91 Thu", "Floor 217, wildest cross waits"],
        "pt": ["206,64 zerado após estalo pós-BoE", "Nova mínima de 9 meses 205,91 5ª", "Piso 217, cruzado espera"],
    },
}

NEWS_ITEM_JS = r'''                {
                    date: "21/12/2026",
                    category: "macro",
                    impact: "high",
                    pairs: ["EUR/USD", "USD/JPY", "AUD/USD", "GBP/USD", "EUR/JPY", "GBP/JPY"],
                    pt: {
                        headline: "Edição de segunda pós-super semana: BoE mantém no susto 5-4, BCE e BoJ sobem como esperado — short de AUD/USD dispara e segue aberto; Natal trava setups novos",
                        summary: "Edição de segunda 21/12/2026, sobre o fixing BCE/Frankfurter de segunda (611 pregões). EUR/USD 1,0707 (+0,03%) passou quatro pregões pinado na mínima de 9 meses 1,0704 — nem a alta do BCE a 2,75% (sem guidance, de Cos em 8/2) tirou o euro do fundo. USD/JPY 161,62 (+0,07%) beijou 162,04 na terça (spot 162,26), mergulhou a 161,19 na quinta em conversa de intervenção nunca confirmada e ignorou a alta do BoJ a 1,50% (7-2); cruzamento dourado com o MoF acordado — mapa de alta, tape inoperável. AUD/USD 0,6483 (+0,22%): o short DISPAROU na terça a 0,6442 (rompimento de segunda + confirmação pós-China: indústria 4,6%, varejo 0,5%), bateu 0,6401 na quarta a 51 pips do alvo e devolveu 82 pips até segunda — ABERTO a -0,25R, stop 0,6605, alvo 0,6350, expira 30/12. GBP/USD 1,2786 (−0,09%) assentou em 1,2760-1,2797 após o CPI manso (3,6%) e a manutenção chocante do BoE a 4,00% no 5-4. EUR/JPY 173,05 (+0,10%) derreteu através da alta do BCE até a mínima 172,65; GBP/JPY 206,64 (−0,01%) furou a mínima de 9 meses (205,91) no susto do BoE e estalou +75 na sexta. Semana: S&P +3,3%, DXY ~106,4 (8ª alta semanal), ouro ~3.660. Pela frente: ata do RBA + PIB do RU terça, PCE + PIB dos EUA quarta 13:30 GMT, véspera de Natal quinta, Natal sexta — sem ticket novo.",
                        take: "A super semana pagou um ticket e cinco esperas — e o ticket está trabalhando. No tape morto do Natal, a mesa protege o short aberto e não abre nada."
                    },
                    en: {
                        headline: "Monday post-super-week edition: BoE holds in a 5-4 shock, ECB and BoJ hike as eyed — the AUD/USD short fires and rides open; Christmas gates fresh setups",
                        summary: "Monday 21/12/2026 edition, on Monday's ECB/Frankfurter fixing (611 sessions). EUR/USD 1.0707 (+0.03%) spent four sessions pinned on the 9-month low 1.0704 — not even the ECB hike to 2.75% (no guidance, de Cos Feb 8) lifted the euro off the bottom. USD/JPY 161.62 (+0.07%) kissed 162.04 Tuesday (spot 162.26), plunged to 161.19 Thursday on never-confirmed intervention talk and ignored the BoJ hike to 1.50% (7-2); golden cross with the MoF awake — bull map, untradeable tape. AUD/USD 0.6483 (+0.22%): the short FIRED Tuesday at 0.6442 (Monday's breakdown + post-China confirmation: industry 4.6%, retail 0.5%), hit 0.6401 Wednesday 51 pips off target and handed back 82 pips into Monday — OPEN at -0.25R, stop 0.6605, target 0.6350, expires 30/12. GBP/USD 1.2786 (−0.09%) based at 1.2760-1.2797 after tame CPI (3.6%) and the shocking BoE hold at 4.00% in a 5-4. EUR/JPY 173.05 (+0.10%) melted through the ECB hike to the 172.65 low; GBP/JPY 206.64 (−0.01%) broke the 9-month low (205.91) on the BoE shock and snapped +75 Friday. The week: S&P +3.3%, DXY ~106.4 (8th weekly gain), gold ~3,660. Ahead: RBA minutes + UK GDP Tuesday, US PCE + GDP Wednesday 13:30 GMT, Christmas Eve Thursday, Christmas Friday — no fresh ticket.",
                        take: "The super week paid one ticket and five waits — and the ticket is working. On Christmas dead tape, the desk protects the open short and opens nothing."
                    }
                },
'''

NEWS_CARD = r'''                <!-- News 21/12/2026: Monday post-super-week edition; BoE hold shock, ECB+BoJ hikes; AUD short fires and rides; Christmas gates -->
                <article class="news-card">
                    <div class="news-card-top">
                        <span class="news-cat"><span class="lang-en">Macro Data</span><span class="lang-pt" style="display:none;">Dados Macro</span></span>
                        <span class="impact-badge high"><span class="lang-en">High Impact</span><span class="lang-pt" style="display:none;">Impacto Alto</span></span>
                        <span class="news-date">21/12/2026</span>
                    </div>
                    <h2 class="news-title">
                        <span class="lang-en">Monday post-super-week edition: BoE holds in a 5-4 shock, ECB and BoJ hike as eyed — the AUD/USD short fires and rides open; Christmas gates fresh setups</span>
                        <span class="lang-pt" style="display:none;">Edição de segunda pós-super semana: BoE mantém no susto 5-4, BCE e BoJ sobem como esperado — short de AUD/USD dispara e segue aberto; Natal trava setups novos</span>
                    </h2>
                    <p class="news-summary">
                        <span class="lang-en">Monday 21/12/2026 edition, on Monday's ECB/Frankfurter fixing (611 sessions). EUR/USD 1.0707 (+0.03%) spent four sessions pinned on the 9-month low 1.0704 — not even the ECB hike to 2.75% (no guidance, de Cos Feb 8) lifted the euro off the bottom. USD/JPY 161.62 (+0.07%) kissed 162.04 Tuesday (spot 162.26), plunged to 161.19 Thursday on never-confirmed intervention talk and ignored the BoJ hike to 1.50% (7-2); golden cross with the MoF awake — bull map, untradeable tape. AUD/USD 0.6483 (+0.22%): the short FIRED Tuesday at 0.6442 (Monday's breakdown + post-China confirmation: industry 4.6%, retail 0.5%), hit 0.6401 Wednesday 51 pips off target and handed back 82 pips into Monday — OPEN at -0.25R, stop 0.6605, target 0.6350, expires 30/12. GBP/USD 1.2786 (−0.09%) based at 1.2760-1.2797 after tame CPI (3.6%) and the shocking BoE hold at 4.00% in a 5-4. EUR/JPY 173.05 (+0.10%) melted through the ECB hike to the 172.65 low; GBP/JPY 206.64 (−0.01%) broke the 9-month low (205.91) on the BoE shock and snapped +75 Friday. The week: S&P +3.3%, DXY ~106.4 (8th weekly gain), gold ~3,660. Ahead: RBA minutes + UK GDP Tuesday, US PCE + GDP Wednesday 13:30 GMT, Christmas Eve Thursday, Christmas Friday — no fresh ticket.</span>
                        <span class="lang-pt" style="display:none;">Edição de segunda 21/12/2026, sobre o fixing BCE/Frankfurter de segunda (611 pregões). EUR/USD 1,0707 (+0,03%) passou quatro pregões pinado na mínima de 9 meses 1,0704 — nem a alta do BCE a 2,75% (sem guidance, de Cos em 8/2) tirou o euro do fundo. USD/JPY 161,62 (+0,07%) beijou 162,04 na terça (spot 162,26), mergulhou a 161,19 na quinta em conversa de intervenção nunca confirmada e ignorou a alta do BoJ a 1,50% (7-2); cruzamento dourado com o MoF acordado — mapa de alta, tape inoperável. AUD/USD 0,6483 (+0,22%): o short DISPAROU na terça a 0,6442 (rompimento de segunda + confirmação pós-China: indústria 4,6%, varejo 0,5%), bateu 0,6401 na quarta a 51 pips do alvo e devolveu 82 pips até segunda — ABERTO a -0,25R, stop 0,6605, alvo 0,6350, expira 30/12. GBP/USD 1,2786 (−0,09%) assentou em 1,2760-1,2797 após o CPI manso (3,6%) e a manutenção chocante do BoE a 4,00% no 5-4. EUR/JPY 173,05 (+0,10%) derreteu através da alta do BCE até a mínima 172,65; GBP/JPY 206,64 (−0,01%) furou a mínima de 9 meses (205,91) no susto do BoE e estalou +75 na sexta. Semana: S&P +3,3%, DXY ~106,4 (8ª alta semanal), ouro ~3.660. Pela frente: ata do RBA + PIB do RU terça, PCE + PIB dos EUA quarta 13:30 GMT, véspera de Natal quinta, Natal sexta — sem ticket novo.</span>
                    </p>
                    <div class="news-take">
                        <span class="take-tag"><span class="lang-en">Desk take</span><span class="lang-pt" style="display:none;">Leitura da mesa</span></span>
                        <span class="lang-en">The super week paid one ticket and five waits — and the ticket is working. On Christmas dead tape, the desk protects the open short and opens nothing.</span>
                        <span class="lang-pt" style="display:none;">A super semana pagou um ticket e cinco esperas — e o ticket está trabalhando. No tape morto do Natal, a mesa protege o short aberto e não abre nada.</span>
                    </div>
                    <div class="news-pairs">
                        <span class="np-label"><span class="lang-en">Watch</span><span class="lang-pt" style="display:none;">Acompanhar</span></span>
                        <a href="eur-usd.html" class="pair-link-chip">EUR/USD</a><a href="usd-jpy.html" class="pair-link-chip">USD/JPY</a><a href="aud-usd.html" class="pair-link-chip">AUD/USD</a><a href="gbp-usd.html" class="pair-link-chip">GBP/USD</a><a href="eur-jpy.html" class="pair-link-chip">EUR/JPY</a><a href="gbp-jpy.html" class="pair-link-chip">GBP/JPY</a>
                    </div>
                </article>

'''

NEW_CAL = '''                <div class="cal-cell">
                    <span class="cal-date">22/12</span>
                    <span class="cal-event"><span class="lang-en">RBA minutes 00:30 GMT · UK final GDP · US confidence</span><span class="lang-pt" style="display:none;">Ata do RBA 00:30 GMT · PIB final RU · confiança EUA</span></span>
                    <div class="cal-meta"><span class="cal-impact med" aria-hidden="true"></span><span class="cal-cur">AUD</span></div>
                </div>
                <div class="cal-cell">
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
                </div>'''

def main():
    print("STAMP", TS)
    with open(INDEX, encoding="utf-8") as f:
        idx = f.read()
    if idx.count(OLD_TS) != 4:
        raise SystemExit("expected 4 old timestamps, found %d" % idx.count(OLD_TS))
    idx = idx.replace(OLD_TS, TS)
    idx = idx.replace(
        'nextEvent: "China Tue · UK CPI Wed · BoE + ECB Thu · BoJ Fri"',
        'nextEvent: "RBA minutes Tue · PCE + GDP Wed · Christmas Fri"')
    idx = idx.replace(
        'nextEvent: "China 3ª · CPI RU 4ª · BoE + BCE 5ª · BoJ 6ª"',
        'nextEvent: "Ata do RBA 3ª · PCE + PIB 4ª · Natal 6ª"')

    start = idx.find("        const forexData = {")
    end = idx.find("        /* ==========================================\n           B. Market metadata")
    if start < 0 or end < 0:
        raise SystemExit("forexData markers missing")
    idx = idx[:start] + "        const forexData = " + json.dumps(DATA, ensure_ascii=False, indent=4) + ";\n\n" + idx[end:]

    d0 = idx.find("        const dailyChanges = {")
    d1 = idx.find("        const macroDrivers = {")
    changes = {
        "EUR/USD": "+0.03%", "USD/JPY": "+0.07%", "AUD/USD": "+0.22%",
        "GBP/USD": "-0.09%", "EUR/JPY": "+0.10%", "GBP/JPY": "-0.01%",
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
    assert len(ledger["watching"]) == 1 and ledger["watching"][0]["pair"] == "AUD/USD"
    assert ledger["open"] == []
    ticket = ledger["watching"][0]
    assert ticket["reportDate"] == "12/12/2026" and ticket["direction"] == "short"
    # Resolution: Mon 14/12 close 0.64851 broke under 0.6534, Tue 15/12 close
    # 0.64421 confirmed under Monday's (post-China-data) -> triggered.
    # Wed 16/12 0.64008 / Thu 17/12 0.64404 / Fri 18/12 0.64683 / Mon 21/12
    # 0.64826: neither 0.6605 nor 0.6350 close-crossed -> stays open.
    ticket["entry"] = 0.64421
    ticket["entryDate"] = "15/12/2026"
    ticket["note"] = ("triggered at the 15/12 close: the 14/12 close 0.64851 broke under 0.6534 "
                      "and the 15/12 close 0.64421 confirmed under Monday's post-China-data "
                      "(industry 4.6%, retail 0.5% miss) — close-based stop 0.6605 / target 0.6350, "
                      "10-session expiry at the 30/12 close; Wednesday sank to 0.64008 (51 pips off "
                      "target), then Thu 0.64404 / Fri 0.64683 / Mon 0.64826 bounced on mixed AU jobs "
                      "(+17.9k, full-time -41.8k) — neither level close-crossed, still open")
    ledger["open"] = [ticket]
    ledger["watching"] = []
    ledger["meta"]["lastUpdated"] = "21/12/2026"
    with open(LEDGER, "w", encoding="utf-8", newline="\n") as f:
        json.dump(ledger, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("ledger: AUD/USD watching -> open at 0.64421 (15/12); no new watching tickets")

    with open(NEWS, encoding="utf-8") as f:
        news = f.read()
    news = news.replace(
        "Market Wire · Fed Hikes to 4.25%, DXY 21-Month High, Super Week Gates Five",
        "Market Wire · BoE Holds, ECB and BoJ Hike, AUD Short Fires")
    news = news.replace(
        "Telégrafo da Mesa · Fed Sobe a 4,25%, DXY na Máxima de 21 Meses, Super Semana Trava Cinco",
        "Telégrafo da Mesa · BoE Mantém, BCE e BoJ Sobem, Short de AUD Dispara")
    if news.count(OLD_TS) != 2:
        raise SystemExit("expected 2 news timestamps, found %d" % news.count(OLD_TS))
    news = news.replace(OLD_TS, TS)
    news = news.replace(
        "6 pairs · Fed 4.00-4.25% · CPI 3.7% · BoE + ECB Thu · BoJ Fri",
        "6 pairs · BoE 4.00% hold · ECB 2.75% · BoJ 1.50% · Christmas week")
    news = news.replace(
        "6 pares · Fed 4,00-4,25% · CPI 3,7% · BoE + BCE 5ª · BoJ 6ª",
        "6 pares · BoE mantém 4,00% · BCE 2,75% · BoJ 1,50% · semana de Natal")
    start = news.find('                <div class="cal-cell">')
    end = news.find("            </div>\n        </section>", start)
    if start < 0 or end < 0:
        raise SystemExit("calendar block missing")
    news = news[:start] + NEW_CAL + "\n" + news[end:]
    marker = "                <!-- News 12/12/2026:"
    if marker not in news:
        raise SystemExit("news marker missing")
    news = news.replace(marker, NEWS_CARD + marker, 1)
    with open(NEWS, "w", encoding="utf-8", newline="\n") as f:
        f.write(news)
    print("news.html patched")

    with open(SITEMAP, encoding="utf-8") as f:
        sm = f.read()
    n = sm.count("2026-12-12")
    if n != 9:
        raise SystemExit("expected 9 sitemap dates, found %d" % n)
    sm = sm.replace("2026-12-12", "2026-12-21")
    with open(SITEMAP, "w", encoding="utf-8", newline="\n") as f:
        f.write(sm)
    print("sitemap patched")

    with open(VERIFY, encoding="utf-8") as f:
        v = f.read()
    v = v.replace('TODAY_TS = "12/12/2026 18:15 UTC"', 'TODAY_TS = "%s"' % TS)
    v = v.replace(
        'TODAY_DATE = "12/12/2026"  # report edition: 12/12/2026, on the 11/12/2026 basis session',
        'TODAY_DATE = "21/12/2026"  # report edition: 21/12/2026, on the 21/12/2026 basis session')
    v = v.replace(
        'TICKER = [("EUR/USD","-0.32%"),("USD/JPY","+0.00%"),("AUD/USD","-0.78%"),\n'
        '          ("GBP/USD","-0.43%"),("EUR/JPY","-0.32%"),("GBP/JPY","-0.43%")]',
        'TICKER = [("EUR/USD","+0.03%"),("USD/JPY","+0.07%"),("AUD/USD","+0.22%"),\n'
        '          ("GBP/USD","-0.09%"),("EUR/JPY","+0.10%"),("GBP/JPY","-0.01%")]')
    with open(VERIFY, "w", encoding="utf-8", newline="\n") as f:
        f.write(v)
    print("verify constants patched")

if __name__ == "__main__":
    main()
