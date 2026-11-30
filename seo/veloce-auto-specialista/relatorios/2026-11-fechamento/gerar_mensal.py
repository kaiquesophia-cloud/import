#!/usr/bin/env python3
"""Relatório mensal de SEO da Veloce, fechamento de novembro/2026, no padrão do relatório de 13/11.

Dados: Search Console (dados/*.csv, 01/11 a 28/11; diário de 18/10 a 29/11), GA4 (20/11 a 29/11, depois do Consent
Mode) e Ubersuggest (rank tracking, celular, 04/11 x 25/11).
  python3 gerar_mensal.py   -> relatorio-mensal.html e Relatorio-SEO-Veloce-Novembro-2026-Fechamento.pdf
"""
import csv, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "2026-11"))
import gerar as base
e, fmt = base.e, base.fmt
SAIDA = os.path.join(AQUI, "relatorio-mensal.html")
PDF = os.path.join(AQUI, "Relatorio-SEO-Veloce-Novembro-2026-Fechamento.pdf")
TOTAL_PAGS = 7
URL = "https://veloceautospecialista.com.br"

def br(x, casas=1):
    return f"{x:.{casas}f}".replace(".", ",")

def ler(nome):
    with open(os.path.join(AQUI, "dados", nome), encoding="utf-8") as f:
        return [r for r in csv.reader(f)][1:]

# ------------------------------------------------------------ Search Console
DIAS = [(r[0], int(float(r[1])), int(float(r[2]))) for r in ler("dias.csv")]           # 18/10 a 29/11
PAG = [(r[0].replace(URL, ""), int(float(r[1])), int(float(r[2])), float(r[4])) for r in ler("pag.csv")]
CONS = [(r[0], int(float(r[1])), int(float(r[2])), float(r[4])) for r in ler("q.csv")]
DEV = {r[0]: int(float(r[1])) for r in ler("dev.csv")}
PERIODO = ("01/11/2026", "28/11/2026")
TOT = {"cliques": 83, "impressoes": 21794, "posicao": 8.2}          # 01/11 a 28/11
OUT = {"cliques": 25, "impressoes": 5934, "dias": 14}                # 18/10 a 31/10 (primeiros dias com dados)
cli_dia_out, cli_dia_nov = OUT["cliques"] / OUT["dias"], TOT["cliques"] / 28
imp_dia_out, imp_dia_nov = OUT["impressoes"] / OUT["dias"], TOT["impressoes"] / 28
var_cli = (cli_dia_nov / cli_dia_out - 1) * 100
var_imp = (imp_dia_nov / imp_dia_out - 1) * 100
sem1 = [d for d in DIAS if d[0] in [f"2026-11-0{i}" for i in range(1, 8)]]
semU = [d for d in DIAS if "2026-11-22" <= d[0] <= "2026-11-28"]
MARCA = ("veloce",)
cli_marca = sum(c for q, c, *_ in CONS if any(m in q for m in MARCA) and "pneus" not in q)
cli_ident = sum(c for _, c, *_ in CONS)
REMAP = ("/blog/remap-stage-1-e-stage-2/", "/blog/o-que-e-remap/", "/blog/quanto-custa-um-remap/")
imp_remap = sum(p[2] for p in PAG if p[0] in REMAP)
cli_remap = sum(p[1] for p in PAG if p[0] in REMAP)
NOVOS = ("/blog/mercedes-c180-problemas-comuns/", "/blog/volvo-xc40-problemas-comuns/", "/blog/o-que-e-intercooler/")

# ------------------------------------------------------------ GA4 (20/11 a 29/11, medição corrigida)
GA_SESSOES = [("Google (orgânico)", 34, 24), ("Anúncios do Google", 18, 8), ("Assistentes de IA", 3, 2),
              ("Direto", 3, 1), ("Redes sociais", 2, 2), ("Outros", 1, 1)]
GA_CONV = [("Anúncios do Google", "Oficina Volvo", 3), ("Google (orgânico)", "Dinamômetro", 1),
           ("Google (orgânico)", "Oficina Lamborghini", 1), ("Google (orgânico)", "Remap", 1),
           ("Assistente de IA", "Página inicial", 1), ("Redes sociais", "Página inicial", 1)]

# ------------------------------------------------------------ Ubersuggest (celular, Brasil): 04/11 x 25/11
# (busca, buscas/mês, posição 04/11, posição 25/11, página)
POS = [
    ("oficina lamborghini", 40, 5, 3, "/oficina-lamborghini/"),
    ("quanto custa um remap", 390, None, 7, "/blog/quanto-custa-um-remap/"),
    ("remap sp", 20, None, 15, "/remap/"),
    ("oficina jaguar", 140, 21, 17, "/oficina-jaguar/"),
    ("oficina zona norte", 140, 25, 24, "/ (home)"),
    ("remap perde garantia", 90, 46, 24, "/blog/remap-estraga-o-motor/"),
    ("revisão bmw 320i", 50, None, 42, "/oficina-bmw/revisao/"),
    ("remap carro", 1000, 9, 76, "/remap/"),
    ("remap automotivo", 1000, 18, 87, "/remap/"),
    ("revisão bmw", 210, None, 86, "/oficina-bmw/revisao/"),
]

def grafico_dias():
    W, H, left, right = 680, 250, 40, 12
    t1, b1, t2, b2 = 16, 120, 150, 214
    n = len(DIAS); slot = (W - left - right) / n; bw = slot * 0.62
    mi, mc = 1400, 10
    o = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Impressões e cliques por dia, 18/10 a 29/11">']
    for v in (0, 700, 1400):
        y = b1 - (b1 - t1) * v / mi
        o.append(f'<line x1="{left}" x2="{W-right}" y1="{y:.1f}" y2="{y:.1f}" class="grid"/><text x="{left-6}" y="{y+3.5:.1f}" class="tick" text-anchor="end">{fmt(v)}</text>')
    for v in (0, 5, 10):
        y = b2 - (b2 - t2) * v / mc
        o.append(f'<line x1="{left}" x2="{W-right}" y1="{y:.1f}" y2="{y:.1f}" class="grid"/><text x="{left-6}" y="{y+3.5:.1f}" class="tick" text-anchor="end">{v}</text>')
    o.append(f'<text x="{left}" y="{t1-5}" class="lab" style="font-size:10px">Impressões por dia</text>')
    o.append(f'<text x="{left}" y="{t2-5}" class="lab" style="font-size:10px">Cliques (visitas) por dia</text>')
    xs = None
    for i, (dia, c, imp) in enumerate(DIAS):
        x = left + slot * i + (slot - bw) / 2
        if dia == "2026-11-01": xs = left + slot * i
        h1 = (b1 - t1) * min(imp, mi) / mi; h2 = (b2 - t2) * min(c, mc) / mc
        o.append(f'<rect x="{x:.1f}" y="{b1-h1:.1f}" width="{bw:.1f}" height="{h1:.1f}" rx="1.5" fill="var(--muted2)" opacity=".55"/>')
        if c:
            o.append(f'<rect x="{x:.1f}" y="{b2-h2:.1f}" width="{bw:.1f}" height="{h2:.1f}" rx="1.5" fill="var(--acc)"/>')
        d = dia[8:10] + "/" + dia[5:7]
        if i % 4 == 0 or i == n - 1:
            o.append(f'<text x="{x+bw/2:.1f}" y="{b2+14}" text-anchor="middle" class="tick">{d}</text>')
    o.append(f'<line x1="{xs:.1f}" x2="{xs:.1f}" y1="{t1-2}" y2="{b2+4}" stroke="var(--ink)" stroke-dasharray="3 3" stroke-width="1"/>')
    o.append(f'<text x="{xs+5:.1f}" y="{t1+8}" class="tick" style="fill:var(--ink)">novembro</text>')
    o.append("</svg>")
    return "".join(o)

NOMES = {"/": "Página inicial", "/blog/remap-stage-1-e-stage-2/": "Artigo: stage 1 e stage 2",
         "/blog/mercedes-c180-problemas-comuns/": "Artigo: Mercedes C180", "/remap/": "Remap",
         "/oficina-mercedes-benz/": "Oficina Mercedes-Benz", "/blog/volvo-xc40-problemas-comuns/": "Artigo: Volvo XC40",
         "/dinamometro/": "Dinamômetro", "/oficina-audi/": "Oficina Audi", "/blog/o-que-e-remap/": "Artigo: o que é remap",
         "/oficina-lamborghini/": "Oficina Lamborghini", "/oficina-porsche/": "Oficina Porsche",
         "/blog/quanto-custa-um-remap/": "Artigo: quanto custa um remap", "/contato/": "Contato",
         "/inspecao-pre-compra/": "Inspeção pré-compra", "/oficina-audi/revisao/": "Revisão Audi", "/oficina-bmw/": "Oficina BMW",
         "/oficina-importados-zona-norte/": "Oficina de importados (ZN)", "/oficina-jaguar/": "Oficina Jaguar",
         "/oficina-land-rover/": "Oficina Land Rover", "/servicos/": "Serviços", "/sobre/": "Sobre"}

def tabela_paginas():
    linhas = [p for p in PAG if p[1] > 0][:14]
    return "".join(f"<tr><td class='kwc'>{e(NOMES.get(u, u))}</td><td class='num strong'>{c}</td>"
                   f"<td class='num'>{fmt(i)}</td><td class='num'>{br(p)}</td></tr>" for u, c, i, p in linhas)

def tabela_consultas():
    return "".join(f"<tr><td class='kwc'>{e(q)}</td><td class='num strong'>{c}</td><td class='num'>{fmt(i)}</td><td class='num'>{br(p)}</td></tr>"
                   for q, c, i, p in [x for x in CONS if x[1] > 0][:11])

def tabela_sem_clique():
    s = sorted([x for x in CONS if x[1] == 0], key=lambda x: -x[2])[:8]
    return "".join(f"<tr><td class='kwc'>{e(q)}</td><td class='num'>{fmt(i)}</td><td class='num'>{br(p)}</td></tr>" for q, _, i, p in s)

def barras(lista, total):
    return "".join(f"<div class='dv'><span>{e(n)}</span><div class='bar'><i style='width:{100*v/total:.0f}%'></i></div><b>{v}</b></div>" for n, v in lista)

def tabela_conv():
    return "".join(f"<tr><td class='kwc'>{e(c)}</td><td>{e(p)}</td><td class='num strong'>{n}</td></tr>" for c, p, n in GA_CONV)

def grafico_posicoes():
    linhas = sorted(POS, key=lambda r: r[3])
    W, rowh, left, right, top = 680, 26, 220, 20, 34
    H = top + rowh * len(linhas) + 16
    x = lambda p: left + (W - left - right) * (p - 1) / 99
    o = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Posição no Google em 04/11 e 25/11">']
    for p in (1, 10, 25, 50, 75, 100):
        o.append(f'<line x1="{x(p):.1f}" x2="{x(p):.1f}" y1="{top-6}" y2="{H-10}" class="grid"/><text x="{x(p):.1f}" y="{top-12}" text-anchor="middle" class="tick">{p}º</text>')
    o.append(f'<rect x="{x(1):.1f}" y="{top-6}" width="{x(10)-x(1):.1f}" height="{H-top-4}" class="pg1"/>')
    for i, (k, v, a, n, _) in enumerate(linhas):
        y = top + rowh * i + rowh / 2
        o.append(f'<text x="{left-12}" y="{y+4:.1f}" text-anchor="end" class="kw">{e(k)}</text>')
        if a:
            cor = "var(--ok)" if n < a else ("var(--bad)" if n > a else "var(--muted2)")
            o.append(f'<line x1="{x(a):.1f}" x2="{x(n):.1f}" y1="{y:.1f}" y2="{y:.1f}" stroke="{cor}" stroke-width="3" stroke-linecap="round"/>')
            o.append(f'<circle cx="{x(a):.1f}" cy="{y:.1f}" r="4.5" fill="var(--paper)" stroke="var(--muted2)" stroke-width="2"/>')
        o.append(f'<circle cx="{x(n):.1f}" cy="{y:.1f}" r="5.5" fill="var(--acc)"/>')
        tx = x(max(n, a or n)) + 10
        if tx > W - 30: tx = x(min(n, a or n)) - 30
        o.append(f'<text x="{tx:.1f}" y="{y+4:.1f}" class="val-s">{n}º</text>')
    o.append("</svg>")
    return "".join(o)

ENTREGAS = [
    ("17/11", "Medição e /servicos/", "Contato pelo WhatsApp marcado como conversão no Analytics; /servicos/ virou vitrine de todos os serviços; chamada para o WhatsApp no meio dos artigos."),
    ("17–18/11", "Câmbio automático e Audi", "Troca de óleo do câmbio + 3 artigos de câmbio, guia do S tronic e do Audi Q3; páginas Porsche e Audi reforçadas com a linha atual."),
    ("20/11", "Medição corrigida e celular", "Aviso de cookies ligado ao Google (Consent Mode): fim das visitas sem origem. Aviso de cookies compacto no celular. Página inicial mais leve (nota 68 → 88)."),
    ("20/11", "BMW e Volvo", "Guias do BMW X1, BMW 320i e Volvo XC60, com links nas páginas das marcas."),
    ("22/11", "Remap e novos guias", "Títulos novos nos 5 artigos de remap, reforço de stage e de remap, guias de intercooler e Mercedes C180."),
    ("24–26/11", "Foco nos carros recentes", "Artigos de modelo só com gerações recentes, guia do Volvo XC40 e caixa “ver o serviço” no início de 12 artigos."),
    ("29/11", "Preparação e câmbio", "Guias do câmbio PDK, dupla embreagem, downpipe, stage 3 e pop and bang; revisão BMW reforçada; oficina Porsche com link para o PDK."),
]
def timeline():
    return "".join(f"<li><span class='dt'>{d}</span><div><b>{e(t)}</b><p>{e(x)}</p></div></li>" for d, t, x in ENTREGAS)

EXTRA_CSS = """
.dv{display:grid;grid-template-columns:34mm 1fr 8mm;align-items:center;gap:3mm;font-size:9pt;margin-bottom:2mm}
.dv .bar{height:7px;background:var(--soft);border-radius:4px;overflow:hidden}
.dv .bar i{display:block;height:100%;background:var(--acc)}
.dv b{text-align:right;font-variant-numeric:tabular-nums}
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-top:4mm}
.cmp div{background:var(--soft);border-radius:3px;padding:3.5mm 4mm}
.cmp b{font-family:var(--display);font-size:15pt;display:block;line-height:1.1}
.cmp span{font-size:8.5pt;color:var(--muted)}
.big{font-family:var(--display);font-size:30pt;font-weight:700;color:var(--acc);line-height:1}
"""
def head(n):
    return '<div class="head"><span class="brand">Veloce <i>Auto</i> Specialista</span><span>Relatório de SEO · Novembro 2026</span></div>'
def foot(n, fonte):
    return f'<div class="foot"><span>{fonte}</span><span>{n} / {TOTAL_PAGS}</span></div>'
GSC = f"Dados: Google Search Console, {PERIODO[0]} a {PERIODO[1]}"

def main():
    capa = base.b64("oficina-veloce-carros-premium-zona-norte-sp.webp")
    imp_novos = sum(p[2] for p in PAG if p[0] in NOVOS); cli_novos = sum(p[1] for p in PAG if p[0] in NOVOS)
    cli_s1, cli_su = sum(d[1] for d in sem1), sum(d[1] for d in semU)
    imp_s1, imp_su = sum(d[2] for d in sem1), sum(d[2] for d in semU)
    tot_sess = sum(s for _, s, _ in GA_SESSOES)
    doc = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<title>Relatório SEO Veloce · Novembro 2026</title>
<link href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@500;600;700&family=Mulish:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{base.CSS}{EXTRA_CSS}</style></head><body>

<section class="page cover">
  <div class="photo" style="background-image:url('{capa}')"></div>
  <div class="brandbar"><div class="wordmark">VELOCE <span>AUTO</span><small>SPECIALISTA</small></div><div class="tag">Relatório mensal</div></div>
  <div class="stripe"></div>
  <div class="title">
    <div class="eyebrow">Performance no Google</div>
    <h1>Relatório de SEO<br><em>Novembro 2026</em></h1>
    <p class="sub">O primeiro mês completo de dados: quantas pessoas chegaram ao site pelo Google, quantas chamaram no WhatsApp e tudo o que foi feito no site em novembro.</p>
  </div>
  <div class="meta">
    <div><b>Período</b><span>{PERIODO[0][:5]} a {PERIODO[1]}</span></div>
    <div><b>Site</b><span>veloceautospecialista.com.br</span></div>
    <div><b>Preparado para</b><span>Veloce Auto Specialista</span></div>
  </div>
</section>

<section class="page">{head(2)}<div class="in">
  <div class="eyebrow">Resumo do mês</div>
  <h2>{TOT['cliques']} visitas vindas do Google em novembro</h2>
  <div class="rule"></div>
  <p class="lead">Em novembro a Veloce apareceu {fmt(TOT['impressoes'])} vezes no Google e recebeu {TOT['cliques']} visitas. Por dia, as visitas cresceram {var_cli:.0f}% e as aparições {var_imp:.0f}% em relação ao fim de outubro, e a última semana do mês foi a melhor desde o início do projeto.</p>
  <div class="kpis">
    <div class="kpi dark"><div class="n">{TOT['cliques']}</div><div class="l">visitas vindas do Google (cliques)</div><div class="d" style="color:var(--acc)">+{var_cli:.0f}% por dia</div></div>
    <div class="kpi"><div class="n">{br(TOT['impressoes']/1000)} mil</div><div class="l">vezes em que o site apareceu numa busca (impressões)</div><div class="d up-t">+{var_imp:.0f}% por dia</div></div>
    <div class="kpi"><div class="n">{br(TOT['posicao'])}</div><div class="l">posição média nos resultados</div><div class="d muted">8,7 no fim de outubro</div></div>
    <div class="kpi"><div class="n">21</div><div class="l">páginas novas publicadas em novembro</div><div class="d muted">artigos, revisões e serviços</div></div>
  </div>
  {grafico_dias()}
  <div class="cmp">
    <div><b>{cli_s1} → {cli_su}</b><span>visitas na 1ª semana de novembro → na última semana (22 a 28/11)</span></div>
    <div><b>{fmt(imp_s1)} → {fmt(imp_su)}</b><span>aparições no Google na 1ª semana → na última semana</span></div>
  </div>
  <div class="callout"><p><b>Importante saber:</b> boa parte das 21 páginas novas entrou no ar na segunda metade do mês. Elas ainda estão sendo descobertas pelo Google, e o efeito completo aparece nas próximas semanas.</p></div>
</div>{foot(2, GSC)}</section>

<section class="page">{head(3)}<div class="in">
  <div class="eyebrow">De onde vêm as visitas</div>
  <h2>As páginas e as buscas que trouxeram gente</h2>
  <div class="rule"></div>
  <div class="two">
    <div style="min-width:0">
      <h3>Páginas que mais receberam visitas</h3>
      <table><thead><tr><th>Página</th><th class="num">Visitas</th><th class="num">Impr.</th><th class="num">Posição</th></tr></thead>
      <tbody>{tabela_paginas()}</tbody></table>
    </div>
    <div style="min-width:0">
      <h3>O que as pessoas pesquisaram</h3>
      <p class="muted" style="font-size:8.6pt">Das {TOT['cliques']} visitas, o Google mostra a busca de {cli_ident}. As outras vêm de buscas raras, que o Google não revela por privacidade.</p>
      <table><thead><tr><th>Busca</th><th class="num">Visitas</th><th class="num">Impr.</th><th class="num">Posição</th></tr></thead>
      <tbody>{tabela_consultas()}</tbody></table>
      <div class="cmp">
        <div><b>{cli_novos}</b><span>visitas dos guias novos de C180, XC40 e intercooler, publicados entre 22 e 24/11</span></div>
        <div><b>{cli_marca}</b><span>visitas de quem buscou o nome da oficina</span></div>
      </div>
      <h3 style="margin-top:6mm">Celular ou computador</h3>
      {barras([("Celular", DEV.get("MOBILE", 0)), ("Computador", DEV.get("DESKTOP", 0))], TOT['cliques'])}
    </div>
  </div>
</div>{foot(3, GSC)}</section>

<section class="page">{head(4)}<div class="in">
  <div class="eyebrow">Contatos e oportunidades</div>
  <h2>Quem chegou, quem chamou no WhatsApp</h2>
  <div class="rule"></div>
  <p class="lead" style="margin-bottom:4mm">Desde 20/11 o Google Analytics mede direito a origem de cada visita. Antes, 8 em cada 10 visitas apareciam “sem origem”. Os números abaixo são de 20 a 29/11.</p>
  <div class="two">
    <div style="min-width:0">
      <h3>Visitas ao site por origem</h3>
      {barras([(n, s) for n, s, _ in GA_SESSOES], max(s for _, s, _ in GA_SESSOES))}
      <p class="muted" style="font-size:8.6pt;margin-top:2mm">{tot_sess} visitas no total. O Google orgânico (SEO) já é a maior fonte, à frente dos anúncios.</p>
      <h3 style="margin-top:6mm">Cliques no WhatsApp (conversões)</h3>
      <table><thead><tr><th>Origem</th><th>Página</th><th class="num">Cliques</th></tr></thead><tbody>{tabela_conv()}</tbody></table>
    </div>
    <div style="min-width:0">
      <div class="big">{fmt(imp_remap)}</div>
      <p class="muted" style="margin-top:1.5mm">vezes em que os 3 artigos de remap mais vistos apareceram no Google em novembro. Eles trouxeram {cli_remap} visitas.</p>
      <p>Em 22/11 os títulos e as descrições desses artigos foram reescritos para convencer mais gente a clicar, e os artigos ganharam uma caixa que leva direto à página de remap. O efeito será medido em dezembro.</p>
      <h3 style="margin-top:6mm">Buscas que mostram o site, mas ainda sem clique</h3>
      <table><thead><tr><th>Busca</th><th class="num">Impressões</th><th class="num">Posição</th></tr></thead><tbody>{tabela_sem_clique()}</tbody></table>
    </div>
  </div>
</div>{foot(4, "Dados: Google Analytics (20 a 29/11/2026) e Google Search Console")}</section>

<section class="page">{head(5)}<div class="in">
  <div class="eyebrow">Posições acompanhadas</div>
  <h2>Onde o site aparece nas buscas acompanhadas</h2>
  <div class="rule"></div>
  <p class="lead" style="margin-bottom:4mm">O círculo laranja é a posição em 25/11 e o círculo vazio, a posição em 04/11 (Ubersuggest, uma medição por semana no celular). Verde: subiu. Vermelho: caiu.</p>
  {grafico_posicoes()}
  <div class="legend"><span><i style="background:var(--acc)"></i>25/11/2026</span><span><i style="background:var(--paper);border:2px solid var(--muted2)"></i>04/11/2026</span><span><i style="background:var(--ok)"></i>subiu</span><span><i style="background:var(--bad)"></i>caiu</span><span><i style="background:var(--acc-soft)"></i>1ª página</span></div>
  <div class="two" style="margin-top:6mm">
    <div class="box"><h3 class="up-t">O que avançou</h3>
      <p style="font-size:9.3pt">“Quanto custa um remap” (390 buscas por mês) entrou em 7º, “oficina lamborghini” subiu para 3º, “remap perde garantia” foi de 46º para 24º e “remap sp” estreou em 15º. As páginas de revisão BMW começaram a aparecer.</p></div>
    <div class="box"><h3 class="down-t">O que estamos acompanhando</h3>
      <p style="font-size:9.3pt">Em “remap carro” e “remap automotivo” o Google trocou o artigo pela página de serviço de remap, que ainda está mais atrás. Várias buscas de marca saíram dos 100 primeiros nessa medição semanal. No Search Console, que mede todas as buscas reais, a posição média do site melhorou de 8,7 para 8,2.</p></div>
  </div>
</div>{foot(5, "Dados: Ubersuggest (Brasil, celular), leituras de 04/11 e 25/11/2026")}</section>

<section class="page">{head(6)}<div class="in">
  <div class="eyebrow">O que foi feito</div>
  <h2>As entregas de novembro</h2>
  <div class="rule"></div>
  <div class="facts">
    <div class="fact"><div class="n">21</div><div class="l">páginas novas: 17 artigos, 3 revisões de marca e a troca de óleo do câmbio</div></div>
    <div class="fact"><div class="n">68 → 88</div><div class="l">nota de velocidade da página inicial no celular</div></div>
    <div class="fact"><div class="n">0</div><div class="l">visitas “sem origem” no Analytics depois do conserto da medição (eram 8 em 10)</div></div>
  </div>
  <ul class="tl">{timeline()}</ul>
</div>{foot(6, "Histórico do projeto")}</section>

<section class="page">{head(7)}<div class="in">
  <div class="eyebrow">Próximos passos</div>
  <h2>O que vem em dezembro</h2>
  <div class="rule"></div>
  <p class="lead">Dois passos ficam com a Veloce e três com a nossa equipe.</p>
  <ol class="steps">
    <li><div><b>Pedir avaliação no Google a todo cliente</b><span class="owner">Veloce</span><p>A mensagem pronta já está com a equipe. É o que mais pesa para a oficina aparecer no mapa nas buscas de marca.</p></div></li>
    <li><div><b>Anotar de onde veio cada contato no WhatsApp</b><span class="owner">Veloce</span><p>As mensagens dos artigos começam com “li o artigo sobre…”. Contar quantos viraram serviço mostra o retorno real do SEO.</p></div></li>
    <li><div><b>Medir os títulos novos dos artigos de remap</b><span class="owner">Equipe de SEO</span><p>Comparar os cliques de dezembro com as {fmt(imp_remap)} aparições de novembro.</p></div></li>
    <li><div><b>Fortalecer a página de remap</b><span class="owner">Equipe de SEO</span><p>O Google passou a mostrar a página de serviço em “remap carro” e “remap automotivo” (1.000 buscas por mês cada). Reforçar essa página é o próximo passo de maior retorno.</p></div></li>
    <li><div><b>Novos guias pelo que os dados mostrarem</b><span class="owner">Equipe de SEO</span><p>Os guias de modelo e de preparação são os que mais crescem. Os próximos serão escolhidos pelos números de dezembro.</p></div></li>
  </ol>
  <div class="eyebrow" style="margin-top:9mm">Como ler este relatório</div>
  <ul class="notes">
    <li><b>Impressão</b> é cada vez que o site aparece numa página de resultados do Google, mesmo que a pessoa não clique.</li>
    <li><b>Clique</b> é cada vez que alguém clica no resultado e entra no site. É o número de visitas vindas do Google.</li>
    <li><b>Conversão</b> é o clique num botão de WhatsApp do site. Mostra quem abriu a conversa, não quem agendou.</li>
    <li><b>Posição média</b> é o lugar médio do site na lista de resultados. Até o 10º lugar é a primeira página.</li>
    <li>Visitas e posição média vêm do Google Search Console, a ferramenta oficial do Google. Contatos vêm do Google Analytics. As posições semanais vêm do Ubersuggest, que mede no celular, uma vez por semana.</li>
  </ul>
</div>{foot(7, "Veloce Auto Specialista · Relatório de SEO")}</section>

</body></html>"""
    with open(SAIDA, "w", encoding="utf-8") as f:
        f.write(doc)
    print(f"cli/dia {cli_dia_out:.2f}->{cli_dia_nov:.2f} ({var_cli:+.0f}%), imp/dia {imp_dia_out:.0f}->{imp_dia_nov:.0f} ({var_imp:+.0f}%), "
          f"semana {cli_s1}->{cli_su} / {imp_s1}->{imp_su}, novos {cli_novos}/{imp_novos}, remap {imp_remap}/{cli_remap}, marca {cli_marca}, ident {cli_ident}")

if __name__ == "__main__":
    main()
