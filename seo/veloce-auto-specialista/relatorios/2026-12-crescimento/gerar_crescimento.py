#!/usr/bin/env python3
"""Relatório de crescimento da Veloce desde o início do projeto (06/10 a 22/12/2026).

Dados em dados/*.tsv, tirados em 23/12/2026:
  Search Console (desde 18/10, primeiro dia com dados) e GA4 (desde 01/10).
  python3 gerar_crescimento.py  -> relatorio-crescimento.html
  node pdf.js                   -> Relatorio-Crescimento-Veloce-Out-Dez-2026.pdf
"""
import collections, datetime as dt, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "2026-11"))
import gerar as base
e, fmt = base.e, base.fmt
SAIDA = os.path.join(AQUI, "relatorio-crescimento.html")
TOTAL_PAGS = 7
URL = "https://veloceautospecialista.com.br"

def br(x, casas=1):
    return f"{x:.{casas}f}".replace(".", ",")

def tsv(nome):
    with open(os.path.join(AQUI, "dados", nome), encoding="utf-8") as f:
        return [l.rstrip("\n").split("\t") for l in f if l.strip()][1:]

# ---------------------------------------------------------------- Search Console
DIAS = [(r[0], int(r[1]), int(r[2]), float(r[4])) for r in tsv("dias.tsv")]          # 18/10 a 22/12
MES = collections.OrderedDict()
SEM = collections.OrderedDict()
for d, c, i, p in DIAS:
    a = MES.setdefault(d[:7], [0, 0, 0.0, 0]); a[0] += c; a[1] += i; a[2] += p * i; a[3] += 1
    t = dt.date.fromisoformat(d); k = t - dt.timedelta(days=t.weekday())
    b = SEM.setdefault(k, [0, 0, 0.0, 0]); b[0] += c; b[1] += i; b[2] += p * i; b[3] += 1
SEMANAS = [(k, v[0], v[1], v[2] / v[1]) for k, v in SEM.items() if v[3] == 7]           # só semanas completas
S1, SU = SEMANAS[0], SEMANAS[-1]
TOT_CLI = sum(d[1] for d in DIAS); TOT_IMP = sum(d[2] for d in DIAS)
PAG = [(r[0].replace(URL, "") or "/", int(r[1]), int(r[2]), float(r[4])) for r in tsv("pag.tsv")]
DEV = {r[0]: int(r[1]) for r in tsv("dev.tsv")}

def consultas(nome):
    return {r[0]: (int(r[1]), int(r[2]), float(r[4])) for r in tsv(nome)}
QA, QB = consultas("q_ini.tsv"), consultas("q_fim.tsv")   # 18/10–15/11 x 23/11–22/12
TOP3_A = sum(1 for v in QA.values() if v[1] >= 10 and v[2] <= 3)
TOP3_B = sum(1 for v in QB.values() if v[1] >= 10 and v[2] <= 3)
TOP10_A = sum(1 for v in QA.values() if v[1] >= 10 and v[2] <= 10)
TOP10_B = sum(1 for v in QB.values() if v[1] >= 10 and v[2] <= 10)
SUBIRAM = ["remap carro", "stage 1", "quanto custa um remap", "stage 2 o que é", "stage 2 carro",
           "quanto custa um remap stage 1", "remap estraga o motor", "o que é stage 2 no carro"]
TOP3 = ["cambio s tronic audi é bom", "veloce", "veloce auto specialista", "cambio s tronic",
        "quanto custa passar o carro no dinamometro", "quão confiável é o mercedes gle?", "cambio s tronic audi"]

# ---------------------------------------------------------------- GA4
GA_MES = {r[0]: (int(r[1]), int(r[2])) for r in tsv("ga_mes.tsv")}
GA_CANAL = collections.defaultdict(dict)
for m, canal, u, s in tsv("ga_canal.tsv"):
    GA_CANAL[m][canal] = int(u)
CONV_MES = {r[0]: (int(r[1]), int(r[2])) for r in tsv("conv_mes.tsv")}
CONV_CANAL = [(r[0], int(r[1]), int(r[2])) for r in tsv("conv_canal.tsv")]
CONV_TOT = tuple(int(x) for x in tsv("conv_tot.tsv")[0])
CONV_PAG = [(r[0], int(r[1])) for r in tsv("conv_pag.tsv")]
GA_TOT = tuple(int(x) for x in tsv("ga_tot.tsv")[0])

CANAIS = {"Organic Search": "Google (orgânico)", "Paid Search": "Anúncios do Google", "Unassigned": "Sem origem medida",
          "Direct": "Direto", "AI Assistant": "Assistentes de IA", "Organic Social": "Redes sociais",
          "Cross-network": "Anúncios (rede)", "Referral": "Outros sites"}

NOMES = {"/": "Página inicial", "/pvads/": "Página dos anúncios", "/contato/": "Contato", "/servicos/": "Serviços",
         "/remap/": "Remap", "/oficina-volvo/": "Oficina Volvo", "/oficina-mercedes-benz/": "Oficina Mercedes-Benz",
         "/oficina-audi/": "Oficina Audi"}
def nome(u):
    if u in NOMES: return NOMES[u]
    s = u.strip("/").split("/")[-1].replace("-problemas-comuns", "").replace("-", " ")
    return ("Guia: " if "problemas-comuns" in u else "Artigo: ") + s.replace("bmw", "BMW").replace("mini", "MINI").title().replace("Bmw", "BMW").replace("Mini", "MINI") if u.startswith("/blog/") else u

MESES = [("202610", "Out", "2026-10", "18 a 31/10"), ("202611", "Nov", "2026-11", "01 a 30/11"), ("202612", "Dez", "2026-12", "01 a 22/12")]
PUBLICADAS = {"Out": 25, "Nov": 21, "Dez": 19}

# ---------------------------------------------------------------- gráficos
def grafico_semanas():
    W, H, left, right = 680, 270, 46, 12
    t1, b1, t2, b2 = 18, 128, 160, 232
    n = len(SEMANAS); slot = (W - left - right) / n; bw = slot * 0.6
    mi = 30000; mc = 160
    o = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Aparições e cliques do Google por semana">']
    for v in (0, 15000, 30000):
        y = b1 - (b1 - t1) * v / mi
        o.append(f'<line x1="{left}" x2="{W-right}" y1="{y:.1f}" y2="{y:.1f}" class="grid"/><text x="{left-6}" y="{y+3.5:.1f}" class="tick" text-anchor="end">{fmt(v)}</text>')
    for v in (0, 80, 160):
        y = b2 - (b2 - t2) * v / mc
        o.append(f'<line x1="{left}" x2="{W-right}" y1="{y:.1f}" y2="{y:.1f}" class="grid"/><text x="{left-6}" y="{y+3.5:.1f}" class="tick" text-anchor="end">{v}</text>')
    o.append(f'<text x="{left}" y="{t1-6}" class="lab" style="font-size:10px">Aparições no Google por semana (impressões)</text>')
    o.append(f'<text x="{left}" y="{t2-6}" class="lab" style="font-size:10px">Cliques do Google por semana (visitas)</text>')
    for i, (k, c, imp, p) in enumerate(SEMANAS):
        x = left + slot * i + (slot - bw) / 2
        h1 = (b1 - t1) * imp / mi; h2 = (b2 - t2) * c / mc
        ult = i >= n - 2
        o.append(f'<rect x="{x:.1f}" y="{b1-h1:.1f}" width="{bw:.1f}" height="{h1:.1f}" rx="2" fill="{"var(--acc)" if ult else "var(--muted2)"}" opacity="{1 if ult else .6}"/>')
        o.append(f'<rect x="{x:.1f}" y="{b2-h2:.1f}" width="{bw:.1f}" height="{h2:.1f}" rx="2" fill="{"var(--acc)" if ult else "var(--ink2)"}"/>')
        o.append(f'<text x="{x+bw/2:.1f}" y="{b2-h2-4:.1f}" text-anchor="middle" class="val-s" style="font-size:9px">{c}</text>')
        o.append(f'<text x="{x+bw/2:.1f}" y="{b2+14}" text-anchor="middle" class="tick">{k.day:02d}/{k.month:02d}</text>')
    o.append(f'<text x="{W-right}" y="{H-2}" text-anchor="end" class="tick">semana que começa em (segunda-feira)</text>')
    o.append("</svg>")
    return "".join(o)

def grafico_posicao():
    W, H, left, right, top, bot = 680, 150, 46, 12, 14, 124
    n = len(SEMANAS); x = lambda i: left + (W - left - right) * (i + .5) / n
    y = lambda p: top + (bot - top) * (p - 6) / 3   # 6 no topo, 9 embaixo
    o = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Posição média por semana">']
    for p in (6, 7, 8, 9):
        o.append(f'<line x1="{left}" x2="{W-right}" y1="{y(p):.1f}" y2="{y(p):.1f}" class="grid"/><text x="{left-6}" y="{y(p)+3.5:.1f}" class="tick" text-anchor="end">{p}º</text>')
    pts = " ".join(f"{x(i):.1f},{y(s[3]):.1f}" for i, s in enumerate(SEMANAS))
    o.append(f'<polyline points="{pts}" fill="none" stroke="var(--acc)" stroke-width="3" stroke-linejoin="round"/>')
    for i, s in enumerate(SEMANAS):
        o.append(f'<circle cx="{x(i):.1f}" cy="{y(s[3]):.1f}" r="4" fill="var(--paper)" stroke="var(--acc)" stroke-width="2"/>')
        o.append(f'<text x="{x(i):.1f}" y="{y(s[3])-8:.1f}" text-anchor="middle" class="val-s" style="font-size:9px">{br(s[3])}</text>')
        o.append(f'<text x="{x(i):.1f}" y="{H-6}" text-anchor="middle" class="tick">{s[0].day:02d}/{s[0].month:02d}</text>')
    o.append("</svg>")
    return "".join(o)

def barras(lista, total=None):
    total = total or max(v for _, v in lista)
    return "".join(f"<div class='dv'><span>{e(n)}</span><div class='bar'><i style='width:{100*v/total:.0f}%'></i></div><b>{v}</b></div>" for n, v in lista)

# ---------------------------------------------------------------- tabelas
def tabela_meses():
    linhas = []
    for gm, rot, sm, per in MESES:
        c, i, pp, nd = MES[sm]
        u = GA_MES.get(gm, (0, 0))[0]; ug = GA_CANAL[gm].get("Organic Search", 0)
        cv = CONV_MES.get(gm, (0, 0))[0]
        linhas.append(f"<tr><td class='kwc'>{rot}<br><span class='muted' style='font-weight:400;font-size:7.6pt'>{per}</span></td>"
                      f"<td class='num'>{fmt(i)}</td><td class='num strong'>{c}</td><td class='num'>{br(c/nd)}</td>"
                      f"<td class='num'>{br(pp/i)}</td><td class='num'>{u}</td><td class='num'>{ug}</td>"
                      f"<td class='num strong'>{cv}</td><td class='num'>{PUBLICADAS[rot]}</td></tr>")
    return "".join(linhas)

def tabela_paginas():
    return "".join(f"<tr><td class='kwc'>{e(nome(u))}</td><td class='num strong'>{c}</td><td class='num'>{fmt(i)}</td><td class='num'>{br(p)}</td></tr>"
                   for u, c, i, p in PAG[:12])

def tabela_subiram():
    o = []
    for q in SUBIRAM:
        a, b = QA[q], QB[q]
        o.append(f"<tr><td class='kwc'>{e(q)}</td><td class='num muted'>{br(a[2])}º</td><td class='num strong up-t'>{br(b[2])}º</td><td class='num'>{fmt(b[1])}</td></tr>")
    return "".join(o)

def tabela_top3():
    return "".join(f"<tr><td class='kwc'>{e(q)}</td><td class='num strong'>{br(QB[q][2])}º</td><td class='num'>{QB[q][1]}</td></tr>" for q in TOP3)

def tabela_conv_pag():
    return "".join(f"<tr><td class='kwc'>{e(nome(u))}</td><td class='num strong'>{n}</td></tr>" for u, n in CONV_PAG[:9])

ENTREGAS = [
    ("06/10", "Base do site", "Auditoria técnica e 13 páginas de serviço e de marca (BMW, Mercedes, Audi, Volvo, Land Rover, Porsche, Jaguar, MINI, Lamborghini, remap, dinamômetro, pré-compra, revisão, importados na Zona Norte), com WhatsApp, FAQ e dados estruturados."),
    ("Out", "Blog e revisões", "Blog com os primeiros artigos de remap, dinamômetro e pré-compra; páginas de revisão por marca e remap de câmbio. 25 páginas novas no mês."),
    ("Nov", "Medição e guias de modelo", "WhatsApp medido como conversão no Analytics e Consent Mode (20/11). Câmbio automático, S tronic, PDK, guias de BMW X1, 320i, Volvo XC60/XC40, Mercedes C180, Audi Q3, downpipe, stage 3 e pop and bang. Página inicial mais rápida no celular (68 → 88). 21 páginas novas."),
    ("02/12", "Mais modelos e serviços", "Entre 02 e 05/12: guias de Classe A/GLA, X3, Q5, Macan/Cayenne, Evoque/Velar, GLC e XC90; diagnóstico automotivo e luz da injeção; botão de WhatsApp fixo no topo no celular; mapa do site corrigido."),
    ("08/12", "Títulos, conversão e 2ª leva", "Entre 08 e 18/12: títulos novos para atrair mais cliques; WhatsApp no começo de 30 artigos; guias de MINI, A4/A5, S60, X5, GLE, Range Rover Sport, F-Pace, Q7 e CLA; artigo de revisão antes de viajar. 19 páginas novas em dezembro."),
    ("22/12", "Site estável sem o Elementor Pro", "Cabeçalho, rodapé, menu do celular e animações da página inicial refeitos sem depender do plugin que o antivírus da hospedagem removia."),
]
def timeline():
    return "".join(f"<li><span class='dt'>{d}</span><div><b>{e(t)}</b><p>{e(x)}</p></div></li>" for d, t, x in ENTREGAS)

PROXIMOS = [
    ("Ganhar autoridade (links de outros sites)", "Cadastros em listas de empresas e links de parceiros e fornecedores. Hoje quase nenhum site aponta para a Veloce, e isso segura as buscas mais disputadas, como “remap” (posição 7–9).", "dono + agência"),
    ("Resultados reais do dinamômetro", "2 ou 3 carros com potência antes e depois, para criar uma seção “resultados na Veloce” nas páginas de remap. Dado original convence o Google e o cliente.", "dono"),
    ("Páginas de remap por modelo", "Começando por “remap BMW 320i e 330i” (cerca de 120 buscas por mês, pouca concorrência), depois Audi A3/S3 e MINI.", "agência"),
    ("Medir o botão de WhatsApp nos guias", "Comparar contatos por leitor do blog antes e depois de 15/12, quando o botão entrou no começo dos 30 artigos.", "agência"),
    ("Avaliações no Google", "Pedir avaliação aos clientes atendidos. Ajuda no Google Maps e na confiança de quem chega pelos guias.", "dono"),
]
def proximos():
    return "".join(f"<li><div><b>{e(t)}</b><span class='owner'>{e(w)}</span><p>{e(x)}</p></div></li>" for t, x, w in PROXIMOS)

EXTRA_CSS = """
.dv{display:grid;grid-template-columns:38mm 1fr 9mm;align-items:center;gap:3mm;font-size:9pt;margin-bottom:2mm}
.dv .bar{height:7px;background:var(--soft);border-radius:4px;overflow:hidden}
.dv .bar i{display:block;height:100%;background:var(--acc)}
.dv b{text-align:right;font-variant-numeric:tabular-nums}
.cmp{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;margin-top:4mm}
.cmp div{background:var(--soft);border-radius:3px;padding:3.5mm 4mm}
.cmp b{font-family:var(--display);font-size:15pt;display:block;line-height:1.1}
.cmp span{font-size:8.5pt;color:var(--muted)}
.big{font-family:var(--display);font-size:30pt;font-weight:700;color:var(--acc);line-height:1}
.steps{list-style:none;counter-reset:s;margin:5mm 0 0;padding:0;display:grid;gap:3mm}
"""
def head():
    return '<div class="head"><span class="brand">Veloce <i>Auto</i> Specialista</span><span>Relatório de crescimento · out–dez 2026</span></div>'
def foot(n, fonte):
    return f'<div class="foot"><span>{fonte}</span><span>{n} / {TOTAL_PAGS}</span></div>'

def main():
    capa = base.b64("oficina-veloce-carros-premium-zona-norte-sp.webp")
    x_cli = SU[1] / S1[1]; x_imp = SU[2] / S1[2]
    cli_dia_out = MES["2026-10"][0] / MES["2026-10"][3]; cli_dia_dez = MES["2026-12"][0] / MES["2026-12"][3]
    org_dez = GA_CANAL["202612"].get("Organic Search", 0); org_nov = GA_CANAL["202611"].get("Organic Search", 0)
    conv_org = next((u for c, u, _ in CONV_CANAL if c == "Organic Search"), 0)
    conv_ads = next((u for c, u, _ in CONV_CANAL if c == "Paid Search"), 0)
    canais_dez = sorted(((CANAIS.get(c, c), u) for c, u in GA_CANAL["202612"].items()), key=lambda x: -x[1])
    conv_canais = [(CANAIS.get(c, c), u) for c, u, _ in CONV_CANAL]
    mob = DEV.get("MOBILE", 0); desk = DEV.get("DESKTOP", 0)
    doc = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<title>Relatório de crescimento · Veloce Auto Specialista</title>
<link href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@500;600;700&family=Mulish:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{base.CSS}{EXTRA_CSS}</style></head><body>

<section class="page cover">
  <div class="photo" style="background-image:url('{capa}')"></div>
  <div class="brandbar"><div class="wordmark">VELOCE <span>AUTO</span><small>SPECIALISTA</small></div><div class="tag">Relatório de crescimento</div></div>
  <div class="stripe"></div>
  <div class="title">
    <div class="eyebrow">Desde o início do projeto</div>
    <h1>Como a Veloce<br>cresceu <em>no Google</em></h1>
    <p class="sub">De outubro a dezembro de 2026: quantas vezes a Veloce apareceu nas buscas, quantas pessoas chegaram ao site, quantas chamaram no WhatsApp e tudo o que foi feito.</p>
  </div>
  <div class="meta">
    <div><b>Período</b><span>06/10 a 22/12/2026</span></div>
    <div><b>Site</b><span>veloceautospecialista.com.br</span></div>
    <div><b>Preparado para</b><span>Veloce Auto Specialista</span></div>
  </div>
</section>

<section class="page">{head()}<div class="in">
  <div class="eyebrow">Resumo</div>
  <h2>De {S1[1]} para {SU[1]} visitas do Google por semana</h2>
  <div class="rule"></div>
  <p class="lead">Na primeira semana medida (a partir de {S1[0].day:02d}/{S1[0].month:02d}) o site recebeu {S1[1]} visitas do Google. Na última semana completa (a partir de {SU[0].day:02d}/{SU[0].month:02d}), foram {SU[1]}: {br(x_cli)} vezes mais. No mesmo período as aparições nas buscas cresceram {br(x_imp)} vezes e o site subiu da posição média {br(S1[3])} para {br(SU[3])}.</p>
  <div class="kpis">
    <div class="kpi dark"><div class="n">{TOT_CLI}</div><div class="l">visitas vindas do Google desde 18/10</div><div class="d" style="color:var(--acc)">{br(cli_dia_out)} → {br(cli_dia_dez)} por dia</div></div>
    <div class="kpi"><div class="n">{br(TOT_IMP/1000)} mil</div><div class="l">vezes em que o site apareceu numa busca</div><div class="d up-t">{br(x_imp)}x por semana</div></div>
    <div class="kpi"><div class="n">{br(S1[3])} → {br(SU[3])}</div><div class="l">posição média nos resultados do Google</div><div class="d up-t">quanto menor, melhor</div></div>
    <div class="kpi"><div class="n">{CONV_TOT[0]}</div><div class="l">pessoas chamaram no WhatsApp pelo site</div><div class="d muted">{CONV_TOT[1]} cliques no botão</div></div>
  </div>
  {grafico_semanas()}
  <div class="cmp">
    <div><b>{fmt(S1[2])} → {fmt(SU[2])}</b><span>aparições no Google por semana</span></div>
    <div><b>{len(QA)} → {fmt(len(QB))}</b><span>buscas diferentes em que o site aparece (4 semanas)</span></div>
    <div><b>65</b><span>páginas novas publicadas desde outubro, sendo 41 artigos e guias</span></div>
  </div>
</div>{foot(2, "Dados: Google Search Console (18/10 a 20/12/2026, semanas completas) · GA4 · WordPress")}</section>

<section class="page">{head()}<div class="in">
  <div class="eyebrow">Mês a mês</div>
  <h2>Cada mês, um degrau acima</h2>
  <div class="rule"></div>
  <table><thead><tr><th>Mês</th><th class="num">Aparições</th><th class="num">Cliques do Google</th><th class="num">Cliques/dia</th><th class="num">Posição</th><th class="num">Pessoas no site</th><th class="num">Pelo Google</th><th class="num">Contatos WhatsApp</th><th class="num">Páginas novas</th></tr></thead>
  <tbody>{tabela_meses()}</tbody></table>
  <p class="muted" style="font-size:8.3pt;margin-top:2mm">Outubro tem só 14 dias de Search Console (o site entrou no Search Console em 18/10) e dezembro vai até o dia 22. Por isso a coluna “cliques por dia” é a melhor comparação: de {br(cli_dia_out)} em outubro para {br(cli_dia_dez)} em dezembro. Em outubro o Analytics ainda não registrava a origem de quem recusava os cookies (corrigido em 20/11), por isso “pelo Google” aparece baixo naquele mês.</p>
  <h3 style="margin-top:6mm">Posição média no Google, semana a semana</h3>
  {grafico_posicao()}
  <div class="callout"><p><b>O salto de dezembro:</b> os guias de problemas por modelo (C180, XC40, GLC, X1, Evoque, MINI e outros), publicados entre o fim de novembro e o começo de dezembro, começaram a aparecer nas primeiras posições. A partir da semana de 07/12 as visitas mais que dobraram.</p></div>
</div>{foot(3, "Dados: Google Search Console e Google Analytics 4 (01/10 a 22/12/2026) · WordPress")}</section>

<section class="page">{head()}<div class="in">
  <div class="eyebrow">Visitas e contatos</div>
  <h2>{CONV_TOT[0]} pessoas chamaram a Veloce no WhatsApp</h2>
  <div class="rule"></div>
  <p class="lead" style="margin-bottom:4mm">Entre 01/10 e 22/12, {GA_TOT[0]} pessoas visitaram o site e {CONV_TOT[0]} clicaram para chamar no WhatsApp ({CONV_TOT[1]} cliques). Foram {CONV_MES['202610'][0]} em outubro, {CONV_MES['202611'][0]} em novembro e {CONV_MES['202612'][0]} só até 22 de dezembro.</p>
  <div class="two">
    <div style="min-width:0">
      <h3>De onde vieram as visitas em dezembro</h3>
      {barras(canais_dez)}
      <p class="muted" style="font-size:8.6pt;margin-top:2mm">O Google orgânico (o trabalho de SEO) é a maior fonte do site: {org_dez} pessoas em dezembro, contra {org_nov} em novembro. É tráfego que não paga por clique.</p>
      <h3 style="margin-top:5mm">Quem chamou no WhatsApp, por origem</h3>
      {barras(conv_canais)}
      <p class="muted" style="font-size:8.6pt;margin-top:2mm">Total desde outubro: {conv_org} vieram do Google orgânico e {conv_ads} dos anúncios. “Sem origem medida” são, na maioria, visitas de antes de 20/11, quando o Analytics ainda não registrava a origem de quem recusava os cookies.</p>
    </div>
    <div style="min-width:0">
      <h3>Páginas onde as pessoas clicaram no WhatsApp</h3>
      <table><thead><tr><th>Página</th><th class="num">Cliques</th></tr></thead><tbody>{tabela_conv_pag()}</tbody></table>
      <div class="cmp" style="grid-template-columns:1fr 1fr">
        <div><b>{round(100*mob/(mob+desk))}%</b><span>das visitas do Google vêm do celular (últimas 4 semanas)</span></div>
        <div><b>{CONV_MES['202612'][0]}</b><span>contatos em dezembro até o dia 22, quase o total de novembro inteiro</span></div>
      </div>
    </div>
  </div>
</div>{foot(4, "Dados: Google Analytics 4, 01/10 a 22/12/2026 (evento de clique no WhatsApp)")}</section>

<section class="page">{head()}<div class="in">
  <div class="eyebrow">Buscas e posições</div>
  <h2>Onde a Veloce aparece no Google</h2>
  <div class="rule"></div>
  <div class="two">
    <div style="min-width:0">
      <h3>Páginas que mais trouxeram visitas (últimos 30 dias)</h3>
      <table><thead><tr><th>Página</th><th class="num">Visitas</th><th class="num">Impr.</th><th class="num">Posição</th></tr></thead><tbody>{tabela_paginas()}</tbody></table>
      <p class="muted" style="font-size:8.3pt;margin-top:2mm">Os guias de problemas por modelo são hoje a principal porta de entrada do site.</p>
    </div>
    <div style="min-width:0">
      <h3>Buscas que subiram</h3>
      <p class="muted" style="font-size:8.3pt">Posição média de 18/10 a 15/11 comparada com 23/11 a 22/12.</p>
      <table><thead><tr><th>Busca</th><th class="num">Antes</th><th class="num">Agora</th><th class="num">Impr.</th></tr></thead><tbody>{tabela_subiram()}</tbody></table>
      <div class="cmp" style="grid-template-columns:1fr 1fr">
        <div><b>{TOP3_A} → {TOP3_B}</b><span>buscas no top 3 do Google</span></div>
        <div><b>{TOP10_A} → {TOP10_B}</b><span>buscas na 1ª página</span></div>
      </div>
      <p class="muted" style="font-size:7.8pt;margin-top:1.5mm">Contando buscas com 10 ou mais aparições em cada período.</p>
      <h3 style="margin-top:4mm">Exemplos no top 3</h3>
      <table><thead><tr><th>Busca</th><th class="num">Posição</th><th class="num">Impr.</th></tr></thead><tbody>{tabela_top3()}</tbody></table>
    </div>
  </div>
</div>{foot(5, "Dados: Google Search Console, 18/10 a 22/12/2026")}</section>

<section class="page">{head()}<div class="in">
  <div class="eyebrow">O que foi feito</div>
  <h2>As entregas do projeto</h2>
  <div class="rule"></div>
  <div class="facts">
    <div class="fact"><div class="n">65</div><div class="l">páginas novas no site: 25 em outubro, 21 em novembro e 19 em dezembro</div></div>
    <div class="fact"><div class="n">41</div><div class="l">artigos e guias no blog, com foco nos carros que a Veloce atende</div></div>
    <div class="fact"><div class="n">68 → 88</div><div class="l">nota de velocidade da página inicial no celular</div></div>
  </div>
  <ul class="tl">{timeline()}</ul>
</div>{foot(6, "Histórico do projeto")}</section>

<section class="page">{head()}<div class="in">
  <div class="eyebrow">Próximos passos</div>
  <h2>Para crescer ainda mais em 2027</h2>
  <div class="rule"></div>
  <ol class="steps">{proximos()}</ol>
  <h3 style="margin-top:8mm">Sobre os dados deste relatório</h3>
  <ul class="notes">
    <li><b>Search Console:</b> mostra as buscas no Google (aparições, cliques e posição). O site tem dados desde 18/10/2026.</li>
    <li><b>Google Analytics 4:</b> mostra visitas ao site e cliques no WhatsApp. Só conta quem aceita os cookies ou chega depois do Consent Mode (20/11), por isso registra menos visitas que os cliques do Search Console.</li>
    <li><b>Contatos:</b> são pessoas que clicaram no botão de WhatsApp do site. Nem toda conversa vira serviço, e há clientes que ligam ou chegam sem clicar, que não aparecem aqui.</li>
    <li>Números tirados em 23/12/2026. A semana de 21/12 ainda estava em andamento e ficou fora das comparações semanais.</li>
  </ul>
</div>{foot(7, "SEO Veloce Auto Specialista")}</section>

</body></html>"""
    with open(SAIDA, "w", encoding="utf-8") as f:
        f.write(doc)
    print("ok", S1, SU, TOT_CLI, TOT_IMP, CONV_TOT, TOP3_A, TOP3_B, TOP10_A, TOP10_B)

if __name__ == "__main__":
    main()
