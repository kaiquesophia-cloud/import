# Auditoria completa: veloceautospecialista.com.br (27/12/2026)

Fontes:
- varredura das 70 páginas publicadas (HTML ao vivo);
- inspeção de URL no Search Console (68 páginas);
- Search Console de 27/11 a 26/12;
- PageSpeed (Ubersuggest) em 27/12;
- concorrentes e palavras-chave (Ubersuggest, Brasil, português).

Cada oportunidade foi conferida contra o texto de todas as páginas do site antes de entrar na lista.

## 1. Resumo

| Área | Nota | Situação |
|---|---|---|
| Indexação | ✅ ótima | As 68 páginas públicas estão no Google ("Submitted and indexed"). |
| Base técnica de SEO | ✅ boa | Status 200 em tudo; 1 H1 por página; títulos ≤ 65 caracteres e sem duplicata; descrições sem duplicata; canonical certo; dados estruturados em 68 páginas (AutoRepair, BreadcrumbList, FAQPage, BlogPosting, Service). |
| Velocidade no celular | ⚠️ média | LCP de 2,3 s (bom), mas tempo até ficar interativo de 9,0 s e índice de velocidade de 6,2 s. São 416 KB de JavaScript sem uso. |
| Links internos | ⚠️ fraco | O menu não tem "Blog". A página /blog/ recebe só 2 links internos, e 18 guias recebem só 3 cada. |
| Medição | ✅ corrigida em 27/12 | O Consent Mode voltou pelo WPCode. As tags do Google carregam duas vezes (ver 2.4). |
| Autoridade | ❌ muito baixa | Autoridade 1 de 100 e quase nenhum link de fora. Os concorrentes de remap estão entre 10 e 25. |
| Buscas locais com intenção de compra | ❌ fraco | "oficina bmw", "oficina mercedes benz", "oficina land rover" e "oficina especializada" estão entre as posições 28 e 45. |
| Conteúdo informativo | ✅ forte | Guias de modelo no top 5–8, e o S tronic já no top 3. |

## 2. Problemas técnicos encontrados

1. **4 guias fora do mapa do site:** Range Rover Sport, Jaguar F-Pace, Audi Q7 e Mercedes CLA. Já estão indexados porque foram pedidos à mão, mas o mapa do site ainda tem 64 páginas. A correção é refazer o truque do Rank Math (200 → 199 → 200). **Quem faz: o dono.**
2. **Menu da /pvads/ (página dos anúncios) com 3 links quebrados:** "Serviços", "Sobre" e "Contato" apontam para /services, /about e /contact, que dão erro 404. Quem chega pelo anúncio e clica no menu cai numa página de erro. A correção é trocar por /servicos/, /sobre/ e /contato/. **Quem faz: a agência (com prévia).**
3. **Imagens sem texto alternativo:**
   - o logo do rodapé, que aparece em todas as páginas;
   - 8 fotos da Home (widgets SoftLite).

   Um script do rodapé coloca o texto depois que a página carrega, mas o HTML original sai vazio. É uma prioridade baixa.
4. **Tag do Google carregada duas vezes:** o GTM (GTM-5DKWX2V3) e o Site Kit (GT-TWZKSHBG) carregam o mesmo GA4 (G-XH4BRNEZ30), e o GTM também carrega o Ads (AW-16679980612). Pelos números, os eventos não estão duplicados, porque o Google descarta a repetição. Mesmo assim, são cerca de 600 KB de script a mais no celular. A correção é deixar só o GTM e desligar o "snippet" do Site Kit (Site Kit → Configurações → Analytics → "Inserir código"). **Antes, confirmar** que o GTM tem a tag de GA4 com o evento contact_link_click.
5. **Velocidade no celular:**
   - 416 KB de JavaScript sem uso (Elementor, UAE, Site Kit, GTM, avaliações TrustIndex e SoftLite);
   - 69 KB de CSS sem uso;
   - redirecionamento http → https de 0,6 s, o que é normal.

   As maiores economias vêm do item 4 e de carregar o widget de avaliações só quando a pessoa rolar até ele.
6. **Página-resto /elementor-383/:** é um aviso de "Contato (endereço antigo)" com redirecionamento por script, marcado como noindex. Não atrapalha, mas pode ir para a lixeira se ninguém usar o endereço antigo.
7. **Menu principal sem "Blog" ou "Guias":** os 41 artigos, que trazem a maior parte das visitas do Google, só são alcançados pelo rodapé ou por links internos. Colocar "Guias" no menu ajuda o Google e o leitor.

## 3. Concorrentes

O Ubersuggest acha como concorrentes orgânicos os sites de **remap e performance**. As oficinas premium de SP aparecem no Google Maps e quase não têm SEO no site.

| Site | Autoridade | Palavras no Google | O que faz bem |
|---|---|---|---|
| strikebrasil.com | 22 | 1.207 | Rede de remap: blog grande (stage, ECU, cv/hp, piggyback, calço hidráulico) e páginas por unidade |
| avusmotorsports.com.br | 11 | 279 | "o que é remap" em 4º, "down pipe" em 10º (12.100 buscas/mês), luz da injeção |
| torkone.com.br | 13 | 147 | Páginas de remap/piggyback **por modelo** (BMW X1 20i, 120i, Onix, HB20) |
| servitecdinamometro.com.br | 13 | 73 | Dinamômetro: potência na roda x motor, gráfico, preço |
| perfortech / madeforstreet / autoforce | 10–14 | 27–90 | Remap regional |
| **veloceautospecialista.com.br** | **1** | — | Guias de problema por modelo (ninguém mais tem) |

**Leitura:**
- Em conteúdo, a Veloce já disputa de igual para igual. Em várias buscas de stage e remap estamos entre o 6º e o 9º, perto deles.
- O que separa a Veloce do topo é a **autoridade**: a Strike tem 2.719 links e a Avus tem 358. A Veloce tem quase zero.

## 4. Oportunidades (já conferidas contra o site)

### 4.1 Melhorar o que já existe (maior retorno, menos esforço)

| Página que já temos | Busca | Situação | O que fazer |
|---|---|---|---|
| /blog/o-que-e-downpipe/ | down pipe / downpipe (12.100/mês) | 10º–12º, 550 impressões e 0 cliques | Reforçar o conteúdo (com e sem catalisador, uso fora de vias públicas), fotos reais e links vindos de stage 2/3 e do remap |
| /blog/luz-da-injecao-acesa/ | luz de injeção acesa (6.600–22.200/mês) | ~52º | Reescrever com foco em "o que fazer agora", tabela de cores (amarela/vermelha, piscando) e link para /diagnostico-automotivo/ |
| /blog/o-que-e-intercooler/ | intercooler (207 impr.) | 12º | Ampliar e ligar ao stage 2 |
| /blog/oleo-de-cambio-automatico/ | óleo de câmbio automático (300 impr.) | 11º–12º | Ampliar e ligar à página de serviço de troca |
| /blog/pop-and-bang/ | pops and bangs (690 impr.) | 8º, 0 cliques | Título e descrição mais chamativos (o problema é clique, não posição) |
| Remap: 4 páginas disputando "remap" (1.081 impr., 0 cliques, 9,5º) | remap / remap automotivo / remap carro | **Canibalização**: o Google alterna entre /remap/, o-que-e-remap, quanto-custa e estraga-o-motor | Definir o /remap/ como página principal de "remap", "remap automotivo" e "remap carro": textos-âncora "remap" apontando para /remap/ e o-que-e-remap focado em "o que é" |
| /dinamometro/ e /blog/o-que-e-dinamometro/ | dinamômetro carro | 9º, as 2 disputando | Mesma lógica: o serviço para "dinamômetro carro" e o artigo para "o que é" |
| Páginas de marca (BMW, Mercedes, Land Rover, Audi) | oficina bmw / mercedes / land rover / especializada | 28º–45º | Não falta página. Faltam **autoridade e sinais locais**: links, Google Meu Negócio, avaliações e endereço citado em outros sites |

### 4.2 Conteúdo novo (não existe no site hoje)

Conferido no texto das 70 páginas:

| Tema | Buscas/mês | Temos? | Por que vale |
|---|---|---|---|
| **O que é ECU / central de injeção** | "central eletrônica" 3.600, "ecu carro" 720, "o que é ecu" 320 | Não (a palavra aparece em 18 páginas, mas não há artigo) | Base técnica do remap; a Strike ranqueia em 3º com isso |
| **Diferença entre cv e hp** | "hp para cv" 1.600, "cv para hp" 480 | Não ("hp" não aparece no site) | Liga ao dinamômetro e ao remap; tem calculadora simples |
| **Remap ou chip/piggyback: qual a diferença** | "piggyback" 6.600, "chip de potência" 590 | Só uma menção no "o que é remap" | Quem pesquisa chip está a um passo do remap |
| **Remap por modelo** (BMW 320i/330i, Audi A3/S3, MINI) | "remap bmw 320i" 90 + "remap 320i" 30, "remap audi a3" 40 | Não | Intenção de compra e pouca concorrência; a TorkOne faz isso |
| **Carro alagado / calço hidráulico** | "calço hidráulico" 2.900; "carro alagado o que fazer" 30 | Não | Chuva de verão em SP (jan–mar); bom para o Google Meu Negócio |

Descartados depois de conferir:
- "revisão MINI/Porsche/Jaguar": volume próximo de zero;
- "potência na roda x motor": o artigo de dinamômetro já tem uma seção sobre isso;
- "remap de moto": fora do que a Veloce faz.

### 4.3 Autoridade e presença local (o que mais pesa agora)

1. Cadastros com link e com nome, endereço e telefone iguais em todos: Apontador, Guia Mais, Cylex, Solutudo, Bing Places e Apple Business Connect.
2. Links de parceiros: fornecedores de peças, o fabricante do dinamômetro e clubes de marca.
3. Google Meu Negócio: posts semanais (já existe uma pauta em `google-meu-negocio-posts-dezembro.md`), fotos e pedido de avaliação a cada serviço.
4. Resultados reais de dinamômetro (antes e depois) para as páginas de remap.

## 5. Plano em ordem de prioridade

| # | Ação | Quem | Esforço |
|---|---|---|---|
| 1 | Corrigir o menu da /pvads/ (3 links 404) | agência | 10 min |
| 2 | Refazer o truque do mapa do site (4 guias de fora) | dono | 2 min |
| 3 | Colocar "Guias" no menu principal | agência/dono | 10 min |
| 4 | Resolver a canibalização do remap e do dinamômetro (links internos e textos-âncora) | agência | 1 h |
| 5 | Reforçar os artigos de downpipe e luz da injeção | agência | 2 h |
| 6 | Cadastros e links de parceiros | dono + agência | contínuo |
| 7 | Artigos novos: ECU, cv x hp, remap x chip | agência | 1 dia |
| 8 | Página "Remap BMW 320i e 330i" | agência | 2 h |
| 9 | Tirar a tag duplicada do Site Kit (depois de conferir o GTM) | agência | 15 min |
| 10 | Carro alagado / calço hidráulico (antes das chuvas de janeiro) | agência | 1 h |
