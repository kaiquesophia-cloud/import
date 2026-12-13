"""Páginas de serviço e regional da Veloce (ver regras em paginas_dados.py)."""

MARCAS_LINKS = ('<a href="/oficina-bmw/">BMW</a>', '<a href="/oficina-mini/">MINI</a>',
                '<a href="/oficina-audi/">Audi</a>', '<a href="/oficina-mercedes-benz/">Mercedes-Benz</a>',
                '<a href="/oficina-porsche/">Porsche</a>', '<a href="/oficina-land-rover/">Land Rover</a>',
                '<a href="/oficina-jaguar/">Jaguar</a>', '<a href="/oficina-volvo/">Volvo</a>',
                '<a href="/oficina-lamborghini/">Lamborghini</a>')

ATENDIMENTO = {"h2": "Como funciona o atendimento", "steps": [
    ("Contato pelo WhatsApp.", "Você manda o modelo, o ano e o que precisa."),
    ("Avaliação na oficina.", "Leitura completa das centrais eletrônicas e inspeção física do carro."),
    ("Orçamento detalhado.", "Peça por peça, mão de obra separada. Você aprova item por item."),
    ("Execução com peças genuínas.", "Se aparecer algo fora do orçamento, avisamos antes de fazer."),
    ("Entrega com relatório técnico.", "O que foi feito, o que foi trocado e o que observar daqui em diante."),
]}

SERVICOS = [
    # ------------------------------------------------------------------ REMAP
    {
        "slug": "remap",
        "title": "Remap Automotivo em SP com Dinamômetro Próprio | Veloce",
        "description": "Remap automotivo em São Paulo com dinamômetro próprio: stage 1 e stage 2 para carros premium, ganho medido antes e depois. Peça seu orçamento.",
        "h1": "Remap automotivo em São Paulo, feito na nossa oficina",
        "lead": "Mais potência, mais torque e respostas mais rápidas, com responsabilidade técnica. O remap da Veloce é "
                "feito aqui mesmo, na oficina, por quem trabalha só com carros premium, com leitura completa da ECU e "
                "dinamômetro próprio: o ganho é medido, não estimado.",
        "botao": "Pedir orçamento de remap no WhatsApp",
        "whatsapp_msg": "Olá, quero um orçamento de remap. Modelo/ano/motor: ",
        "breadcrumb": "Remap automotivo",
        "servico": "Remap automotivo (reprogramação de ECU)",
        "servico_tipo": "Reprogramação de central de motor (remap) stage 1 e stage 2",
        "secoes": [
            {"h2": "O que é remap?", "p": [
                "Remap é a reprogramação do software da central do motor (ECU). A fábrica calibra o motor com margens "
                "amplas para atender a todos os mercados, combustíveis e climas. No remap, ajustamos parâmetros como "
                "pressão do turbo, ponto de ignição, injeção e limitadores de torque para extrair o desempenho que o "
                "motor já tem, dentro dos limites seguros dos componentes.",
                "Nos motores turbo modernos, como os das BMW, Audi, Mercedes, Porsche e MINI, o ganho costuma ser "
                "expressivo, porque a pressão do turbo é controlada pela própria central. Em motores aspirados, o "
                "ganho existe, mas é menor.",
            ]},
            {"h2": "Stage 1 x Stage 2: qual a diferença?", "table": [
                ["", "Stage 1", "Stage 2"],
                ["O que muda", "Só o software da ECU", "Software + peças de apoio (como downpipe, admissão e intercooler)"],
                ["Para quem é", "Uso diário, carro original", "Quem quer mais desempenho e aceita modificar o carro"],
                ["Ganho", "Moderado, com o carro mantendo a confiabilidade original", "Maior, dependendo das peças instaladas"],
                ["Cuidados", "Manutenção em dia e combustível de qualidade", "Embreagem/câmbio, arrefecimento e freios dimensionados para o ganho"],
             ], "p_depois": ["O ganho exato depende do motor, do câmbio e do estado do carro. Por isso avaliamos cada "
                             "carro antes de recomendar um stage, e às vezes a recomendação é corrigir algo antes de "
                             "reprogramar."]},
            {"h2": "Como fazemos o remap com segurança", "cards": [
                ("Diagnóstico antes", "Leitura completa da ECU e das demais centrais, checagem de falhas registradas, "
                 "velas, bobinas, vazamentos e arrefecimento. Motor com defeito não recebe remap."),
                ("Backup do original", "O software original é lido e guardado antes de qualquer alteração."),
                ("Feito na oficina", "A reprogramação é feita aqui, na Veloce, sem terceirizar o seu carro."),
                ("Conferência depois", "Nova leitura da ECU, teste de rodagem e checagem dos parâmetros após a "
                 "reprogramação, com relatório técnico na entrega."),
            ]},
            {"h2": "Dinamômetro próprio: o ganho medido, não prometido", "p": [
                "A Veloce tem dinamômetro na própria oficina. Isso muda o remap: em vez de confiar no número que vem "
                "num arquivo pronto, medimos a potência e o torque do seu carro no dinamômetro e acompanhamos o "
                "comportamento do motor durante a medição.",
                "O dinamômetro também ajuda no diagnóstico: um motor que não entrega o que deveria aparece na curva "
                "de potência antes de virar defeito. Por isso ele faz parte do nosso processo de remap, e não é "
                "um acessório.",
                'Também fazemos medição avulsa, sem remap: veja a página do <a href="/dinamometro/">dinamômetro</a>.',
             ], "fotos": [
                ("https://veloceautospecialista.com.br/wp-content/uploads/2026/10/porsche-911-dinamometro-veloce.webp", "Porsche 911 Carrera Cabriolet no dinamômetro da Veloce", 1200, 1600),
                ("https://veloceautospecialista.com.br/wp-content/uploads/2026/10/golf-gti-dinamometro-veloce.webp", "Volkswagen Golf GTI no dinamômetro da Veloce", 1200, 1600),
             ]},
            {"h2": "Remap para carros premium", "p": [
                "Fazemos remap nas marcas que atendemos na oficina. Veja a página de cada marca para conhecer os "
                "serviços completos:"],
             "chips": list(MARCAS_LINKS),
             "p_depois": ["Os modelos mais procurados para remap são os de motor turbo a gasolina, como BMW 320i e "
                          "330i, Audi A3/S3 e Q3, Mercedes C200/C300 e GLA, MINI Cooper S/JCW e Porsche Macan."]},
            {"h2": "Remap de câmbio", "p": [
                "Depois do remap de motor, o câmbio pode passar a limitar o torque ou a trocar marchas na hora errada. "
                'Também reprogramamos a central do câmbio: veja o <a href="/remap/cambio/">remap de câmbio</a>.',
            ]},
            {"h2": "Quanto custa um remap?", "p": [
                "O preço do remap depende do motor, do stage escolhido, de o câmbio precisar de ajuste junto e das "
                "peças de apoio necessárias no stage 2. Por isso não trabalhamos com tabela fixa: avaliamos o seu carro "
                "e passamos um orçamento fechado antes de qualquer serviço.",
                "Desconfie de remap muito barato: arquivo genérico baixado da internet, sem diagnóstico antes e sem "
                "conferência depois, é o que dá fama ruim ao remap. Mande o modelo, o ano e o motor pelo WhatsApp e "
                "receba o orçamento para o seu carro.",
            ]},
            {"h2": "Leia também", "cards": [
                ("O que é remap?", 'Como a reprogramação funciona e quando vale a pena. <a href="/blog/o-que-e-remap/">Ler o artigo</a>.'),
                ("Stage 1 x stage 2", 'A diferença entre os níveis e qual escolher. <a href="/blog/remap-stage-1-e-stage-2/">Ler o artigo</a>.'),
                ("Quanto custa um remap?", 'Do que o preço depende. <a href="/blog/quanto-custa-um-remap/">Ler o artigo</a>.'),
                ("Remap estraga o motor?", 'O que é mito e o que é risco. <a href="/blog/remap-estraga-o-motor/">Ler o artigo</a>.'),
                ("Remap perde a garantia?", 'O que acontece com a garantia de fábrica. <a href="/blog/remap-perde-garantia/">Ler o artigo</a>.'),
            ]},
            ATENDIMENTO,
        ],
        "faq_h2": "Perguntas frequentes sobre remap",
        "faq": [
            ("Remap estraga o motor?",
             "Um remap bem feito, em motor saudável e dentro dos limites dos componentes, não estraga o motor. O que "
             "causa problema é arquivo agressivo, motor com defeito prévio ou manutenção atrasada. Por isso fazemos "
             "diagnóstico antes e conferência depois de cada reprogramação."),
            ("Remap perde a garantia de fábrica?",
             "A montadora pode recusar a garantia de componentes ligados ao motor e ao câmbio se encontrar software "
             "alterado. Se o seu carro ainda está na garantia, converse com a gente antes para avaliar o melhor momento."),
            ("Dá para voltar ao original?",
             "Sim. Guardamos o software original antes da reprogramação, e ele pode ser regravado na central."),
            ("Quanto tempo leva?",
             "Depende do carro, do stage e do resultado do diagnóstico feito antes. Combine a data pelo WhatsApp que "
             "informamos o prazo para o seu carro."),
            ("Vocês têm dinamômetro?",
             "Sim. A Veloce tem dinamômetro próprio na oficina, na Av. Casa Verde, e ele faz parte do nosso processo "
             "de remap e de diagnóstico de desempenho."),
            ("O consumo aumenta?",
             "No uso normal, o consumo costuma ficar parecido com o original, e em estrada pode até melhorar. Quem usa "
             "a potência extra o tempo todo vai gastar mais combustível, como em qualquer carro."),
        ],
        "cta_h2": "Peça o orçamento do remap para o seu carro",
        "cta_p": "Mande o modelo, o ano e o motor. Um especialista responde pelo WhatsApp com a avaliação para o seu carro.",
    },
    # ------------------------------------------------------------------ DINAMÔMETRO
    {
        "slug": "dinamometro",
        "title": "Dinamômetro para Carros em São Paulo | Veloce",
        "description": "Dinamômetro para carros em São Paulo: meça a potência e o torque reais do seu carro, antes e depois de remap ou preparação. Zona Norte, agende.",
        "h1": "Dinamômetro para carros em São Paulo",
        "lead": "Quantos cavalos o seu carro entrega de verdade? No dinamômetro da Veloce, na Zona Norte de São Paulo, "
                "você mede a potência e o torque reais do carro, com ou sem remap, e acompanha a medição.",
        "botao": "Agendar medição no WhatsApp",
        "whatsapp_msg": "Olá, quero agendar uma medição no dinamômetro. Carro (modelo/ano/motor): ",
        "breadcrumb": "Dinamômetro",
        "servico": "Medição de potência e torque em dinamômetro",
        "servico_tipo": "Medição de potência e torque de veículos em dinamômetro de rolo",
        "secoes": [
            {"h2": "O que é o dinamômetro e o que ele mede", "p": [
                "O dinamômetro automotivo é o equipamento que mede a potência (cv) e o torque (kgfm) do carro. O carro "
                "fica preso com cintas sobre os rolos, e o motorista acelera em uma marcha fixa até o limite de "
                "rotação. O equipamento registra a força que chega às rodas em cada rotação e monta a curva de "
                "potência e de torque do motor.",
                "Mais do que um número, a curva mostra como o motor entrega a força: onde o turbo enche, onde o torque "
                "cai, se há falhas em alguma faixa de rotação. É por isso que o dinamômetro é usado tanto para medir "
                "ganhos quanto para diagnosticar problemas.",
            ], "fotos": [
                ("https://veloceautospecialista.com.br/wp-content/uploads/2026/10/porsche-911-dinamometro-veloce.webp", "Porsche 911 Carrera Cabriolet no dinamômetro da Veloce", 1200, 1600),
                ("https://veloceautospecialista.com.br/wp-content/uploads/2026/10/golf-gti-dinamometro-veloce.webp", "Volkswagen Golf GTI no dinamômetro da Veloce", 1200, 1600),
            ]},
            {"h2": "Quando vale passar o carro no dinamômetro", "cards": [
                ("Antes e depois do remap", 'É a forma honesta de saber o ganho real de um <a href="/remap/">remap</a>, '
                 "e não o número prometido por um arquivo pronto."),
                ("Carro perdeu força", "Se o carro parece mais \"fraco\" que antes, a medição mostra se a potência "
                 "caiu e em que faixa de rotação, o que orienta o diagnóstico."),
                ("Depois de modificações", 'Escapamento, <a href="/blog/o-que-e-downpipe/">downpipe</a>, admissão, intercooler ou turbo novos: o dinamômetro confirma se '
                 'a mudança trouxe ganho ou só barulho.'),
                ("Comprar um carro preparado", 'Antes de pagar por um carro "com remap" ou preparado, meça o que ele '
                 'entrega. Combine com a <a href="/inspecao-pre-compra/">inspeção pré-compra</a>.'),
            ]},
            {"h2": "Potência na roda x potência no motor", "p": [
                "O dinamômetro de rolo mede a força que chega às rodas. Entre o motor e as rodas existem câmbio, "
                "diferencial, eixos e pneus, e cada um consome uma parte da potência. Por isso o número medido na roda "
                "é sempre menor que o informado pela fábrica, que é medido direto no motor.",
                "O mais importante não é comparar com o catálogo, e sim comparar o seu carro com ele mesmo: antes e "
                "depois de um remap, de uma peça nova ou de um reparo, no mesmo equipamento e nas mesmas condições.",
            ]},
            {"h2": "Como é feita a medição", "steps": [
                ("Agendamento pelo WhatsApp.", "Você informa modelo, ano, motor e se o carro tem alguma modificação."),
                ("Checagem antes de medir.", "Leitura das centrais, níveis, pneus e vazamentos. Carro com defeito não vai para os rolos."),
                ("Fixação nos rolos.", "O carro é preso com cintas e posicionado no dinamômetro com ventilação."),
                ("Puxadas de medição.", "Algumas acelerações completas em marcha fixa para confirmar o resultado."),
                ("Resultado.", "Você acompanha a medição e recebe a potência, o torque e a curva do seu carro."),
            ]},
            {"h2": "Para quais carros", "p": [
                "Medimos os carros premium e importados que atendemos na oficina:"],
             "chips": list(MARCAS_LINKS),
             "p_depois": ["Tem um carro de outra marca ou com tração integral? Mande o modelo pelo WhatsApp para "
                          "confirmarmos se a medição é possível."]},
        ],
        "faq_h2": "Perguntas frequentes sobre dinamômetro",
        "faq": [
            ("Quanto custa passar o carro no dinamômetro?",
             "Depende do carro e do tipo de medição. Mande o modelo, o ano e o motor pelo WhatsApp que passamos o "
             "valor antes de agendar."),
            ("Passar no dinamômetro faz mal ao carro?",
             "Não, desde que o carro esteja em bom estado. A medição exige o motor em carga máxima por alguns "
             "segundos, como numa aceleração forte na estrada. Por isso checamos o carro antes de colocá-lo nos rolos."),
            ("Por que a potência medida é menor que a da fábrica?",
             "Porque o dinamômetro de rolo mede a força nas rodas, depois das perdas no câmbio, diferencial e pneus. "
             "A fábrica informa a potência medida direto no motor."),
            ("Posso medir sem fazer remap?",
             "Sim. A medição no dinamômetro pode ser feita de forma avulsa, para conhecer o desempenho do carro ou "
             "investigar perda de potência."),
            ("Onde fica o dinamômetro?",
             "Na própria oficina da Veloce, na Av. Casa Verde, 3010, Casa Verde, Zona Norte de São Paulo."),
        ],
        "cta_h2": "Agende a medição do seu carro",
        "cta_p": "Mande o modelo, o ano e o motor. Respondemos pelo WhatsApp com o valor e a data.",
    },
    # ------------------------------------------------------------------ INSPEÇÃO PRÉ-COMPRA
    {
        "slug": "inspecao-pre-compra",
        "title": "Inspeção Pré-Compra de Carros Importados em SP | Veloce",
        "description": "Inspeção pré-compra de carros importados e premium em São Paulo: motor, câmbio, eletrônica e histórico de falhas. Relatório técnico antes do negócio.",
        "h1": "Inspeção pré-compra de carros importados em São Paulo",
        "lead": "Antes de fechar negócio num carro premium usado, saiba o que você está comprando. Avaliamos motor, "
                "câmbio, eletrônica, suspensão e o histórico de falhas registrado nas centrais, e entregamos um "
                "relatório técnico para você decidir com segurança.",
        "botao": "Agendar inspeção pré-compra no WhatsApp",
        "whatsapp_msg": "Olá, quero agendar uma inspeção pré-compra. Carro (modelo/ano): ",
        "breadcrumb": "Inspeção pré-compra",
        "servico": "Inspeção pré-compra de veículos importados e premium",
        "servico_tipo": "Avaliação mecânica e eletrônica de veículo usado antes da compra",
        "secoes": [
            {"h2": "Por que fazer a inspeção antes de comprar", "p": [
                "Um BMW, um Audi ou um Range Rover usado pode ser uma ótima compra ou uma dor de cabeça cara. A "
                "diferença costuma estar em detalhes que não aparecem no test drive: falhas gravadas nas centrais, "
                "vazamentos no início, câmbio com desgaste, suspensão a ar cansada, manutenção atrasada.",
                "A inspeção pré-compra da Veloce é feita por quem trabalha só com carros premium. O valor de uma "
                "inspeção é pequeno perto de um reparo de câmbio ou de motor descoberto depois da compra, e o relatório "
                "também serve para negociar o preço quando há reparos a fazer.",
            ]},
            {"h2": "O que verificamos", "check": [
                "Leitura de todas as centrais eletrônicas e histórico de falhas",
                "Coerência da quilometragem entre módulos",
                "Motor: vazamentos, ruídos, partida a frio, arrefecimento",
                "Câmbio automático: trocas e trancos",
                "Suspensão, buchas, amortecedores e suspensão a ar",
                "Freios: discos, pastilhas e sensores",
                "Pneus: desgaste irregular e data de fabricação",
                "Sistemas de conforto, multimídia e assistências",
                "Sinais de reparos de funilaria visíveis na inspeção",
                "Teste de rodagem com acompanhamento técnico",
            ], "p_depois": ["A inspeção pré-compra avalia a parte mecânica e eletrônica do carro. Ela não substitui a "
                            "vistoria cautelar (laudo documental e estrutural feito por empresa credenciada), que "
                            "nós não fazemos. Para uma compra segura, o ideal é ter as duas. "
                            '<a href="/blog/vistoria-cautelar-ou-inspecao-pre-compra/">Entenda a diferença</a>.']},
            {"h2": "O que você recebe", "cards": [
                ("Relatório técnico", "Tudo o que foi verificado, com o estado de cada item e as falhas encontradas."),
                ("Prioridades", "O que precisa ser feito já, o que pode esperar e o que é só desgaste normal."),
                ("Estimativa de reparos", "Quando há reparos, uma estimativa para você negociar o preço com o vendedor."),
                ("Opinião de especialista", "Uma conversa franca sobre o carro, para você decidir com segurança."),
            ]},
            {"h2": "O que a inspeção costuma revelar", "p": [
                "Alguns achados comuns em importados usados, que mudam o preço ou a decisão de compra:"], "cards": [
                ("Falhas apagadas às pressas", "Centrais sem nenhuma falha registrada num carro com anos de uso podem "
                 "indicar que o histórico foi apagado pouco antes da venda. Isso merece atenção."),
                ("Quilometragem incoerente", "Diferenças entre a quilometragem do painel e a gravada em outros módulos "
                 "são um sinal de alerta importante."),
                ("Câmbio no limite", "Trancos leves no test drive podem esconder um câmbio desgastado e um reparo caro "
                 "pela frente."),
                ("Manutenção atrasada", "Fluidos vencidos, velas e filtros fora do prazo: não impedem a compra, mas "
                 "entram na negociação do preço."),
            ]},
            {"h2": "Marcas que avaliamos", "p": ["Fazemos inspeção pré-compra em todas as marcas premium que atendemos:"],
             "chips": list(MARCAS_LINKS)},
            {"h2": "Como agendar", "steps": [
                ("Mande o anúncio pelo WhatsApp.", "Modelo, ano e, se tiver, o link do anúncio."),
                ("Combine a data.", "Combine com o vendedor de levar o carro até a oficina, na Casa Verde."),
                ("Inspeção.", "Leitura das centrais, inspeção física e teste de rodagem."),
                ("Relatório e conversa.", "Você recebe o relatório e tira as dúvidas com o especialista."),
            ]},
        ],
        "faq_h2": "Perguntas frequentes sobre inspeção pré-compra",
        "faq": [
            ("Qual a diferença entre inspeção pré-compra e vistoria cautelar?",
             "A vistoria cautelar é um laudo feito por empresa credenciada que verifica documentação, numeração e "
             "estrutura do veículo. A inspeção pré-compra avalia o estado mecânico e eletrônico: motor, câmbio, "
             "suspensão, centrais e histórico de falhas. A Veloce faz a inspeção pré-compra, não a cautelar."),
            ("Quanto custa a inspeção pré-compra?",
             "Depende do modelo. Mande o carro que você vai avaliar pelo WhatsApp que passamos o valor antes de agendar."),
            ("Quanto tempo leva?",
             "Depende do modelo. Combine o horário pelo WhatsApp que informamos o tempo estimado para o carro que você vai avaliar."),
            ("O vendedor precisa levar o carro até a oficina?",
             "Sim. A leitura completa das centrais e a inspeção por baixo do carro são feitas na oficina, na Av. Casa "
             "Verde, 3010."),
            ("Vale a pena para carro de concessionária?",
             "Vale. Carro de loja também pode ter falhas registradas, manutenção atrasada ou reparos que não aparecem "
             "no anúncio. O relatório protege a sua compra."),
        ],
        "cta_h2": "Vai comprar um importado? Agende a inspeção",
        "cta_p": "Mande o modelo, o ano e o link do anúncio. Um especialista responde pelo WhatsApp.",
    },
    # ------------------------------------------------------------------ MANUTENÇÃO PREVENTIVA
    {
        "slug": "manutencao-preventiva",
        "title": "Revisão de Carros Importados em São Paulo | Veloce",
        "description": "Revisão e manutenção preventiva de carros importados em SP: plano da montadora, óleo com a especificação correta e peças genuínas. Relatório técnico.",
        "h1": "Revisão e manutenção preventiva de carros importados",
        "lead": "Revisão no padrão da montadora, sem preço de concessionária e com transparência total. Seguimos o plano "
                "de manutenção do seu carro, usamos peças genuínas e entregamos um relatório técnico de cada revisão.",
        "botao": "Agendar revisão no WhatsApp",
        "whatsapp_msg": "Olá, quero agendar uma revisão. Modelo/ano/km: ",
        "breadcrumb": "Manutenção preventiva",
        "servico": "Revisão e manutenção preventiva de carros importados",
        "servico_tipo": "Revisão periódica conforme plano de manutenção da montadora",
        "secoes": [
            {"h2": "Por que a revisão do importado é diferente", "p": [
                "Carros premium têm planos de manutenção próprios, com intervalos controlados pela eletrônica (como o "
                "CBS da BMW e o Service A/B da Mercedes) e óleos com especificações aprovadas por cada montadora. Usar o "
                "óleo errado ou pular itens do plano não aparece no dia seguinte, mas aparece no desgaste do motor, do "
                "turbo e do câmbio.",
                "Na Veloce, a revisão segue o que a montadora pede para o seu motor, com peças genuínas, e você recebe "
                "um relatório com o que foi feito e o que vem na próxima revisão.",
            ]},
            {"h2": "O que entra na revisão", "check": [
                "Óleo do motor com a especificação aprovada pela montadora",
                "Filtros de óleo, ar, cabine e combustível conforme o plano",
                "Velas de ignição no intervalo correto",
                "Fluido de freio (troca por tempo, não só por km)",
                "Fluido de arrefecimento e checagem do sistema",
                "Inspeção de freios, suspensão, direção e pneus",
                "Leitura das centrais eletrônicas e falhas registradas",
                "Atualização dos intervalos de revisão no painel",
                "Checagem de vazamentos por baixo do carro",
                "Teste de rodagem e relatório técnico",
            ]},
            {"h2": "Itens que a concessionária nem sempre lembra", "cards": [
                ("Óleo do câmbio", "Muitos câmbios automáticos são vendidos como \"lubrificados para a vida toda\", "
                 "mas a troca do fluido no tempo certo evita trancos e reparos caros."),
                ("Fluido de freio", "Absorve umidade com o tempo e perde eficiência. A troca é por tempo, mesmo com "
                 "pouca quilometragem."),
                ("Diferenciais e tração", "Carros com tração integral têm óleos de diferencial e caixa de "
                 "transferência que também vencem."),
                ("Carro que roda pouco", "Fluidos envelhecem mesmo parados. Para quem roda pouco, o prazo da revisão "
                 "conta mais que a quilometragem."),
            ]},
            {"h2": "Sinais de que a revisão está atrasada", "cards": [
                ("Aviso no painel", "O carro avisa quando a revisão vence. Ignorar o aviso por meses acelera o "
                 "desgaste de óleo, velas e filtros."),
                ("Motor menos suave", "Marcha lenta irregular e respostas mais lentas costumam ser velas e bobinas "
                 "no fim da vida útil."),
                ("Freio mais \"borrachudo\"", "Pedal mais longo ou esponjoso pode ser fluido de freio vencido, que "
                 "absorveu umidade."),
                ("Consumo maior", "Filtro de ar sujo, velas gastas e pneus com pressão errada aumentam o consumo aos poucos."),
            ]},
            {"h2": "Revisão por marca", "p": [
                "Cada marca tem particularidades no plano de manutenção. Veja a página da sua:"],
             "chips": list(MARCAS_LINKS)},
            ATENDIMENTO,
        ],
        "faq_h2": "Perguntas frequentes sobre revisão de importados",
        "faq": [
            ("Fazer a revisão fora da concessionária faz perder a garantia?",
             "Se o seu carro ainda está na garantia de fábrica, consulte as condições do manual de garantia. Nós "
             "orientamos o que pode ser feito aqui sem colocar a garantia em risco. Fora da garantia, a revisão segue o "
             "mesmo plano da montadora, com peças genuínas e registro do serviço."),
            ("De quanto em quanto tempo fazer a revisão?",
             "Siga o que o painel ou o manual indicam para o seu modelo. Em geral, uma vez por ano ou na quilometragem "
             "indicada, o que vier primeiro. Para uso severo (trânsito pesado de São Paulo), o intervalo do óleo "
             "costuma ser menor."),
            ("Quanto custa a revisão de um carro importado?",
             "Depende do modelo, do motor e de quais itens do plano estão vencendo. Mande o modelo, o ano e a "
             "quilometragem pelo WhatsApp que respondemos com o orçamento."),
            ("Vocês usam peças originais?",
             "Sim. Usamos somente peças genuínas, e você sabe a procedência de cada peça antes de aprovar o orçamento."),
            ("A revisão fica registrada?",
             "Sim. Você recebe o relatório técnico do serviço, e os intervalos de revisão do painel são atualizados."),
        ],
        "cta_h2": "Agende a revisão do seu importado",
        "cta_p": "Mande o modelo, o ano e a quilometragem. Um especialista responde pelo WhatsApp.",
    },
    # ------------------------------------------------------------------ ZONA NORTE
    {
        "slug": "oficina-importados-zona-norte",
        "title": "Oficina de Carros Importados na Zona Norte de SP | Veloce",
        "description": "Oficina de carros importados e premium na Zona Norte de São Paulo, na Av. Casa Verde: BMW, Audi, Mercedes, Porsche, Land Rover, Volvo e mais.",
        "h1": "Oficina de carros importados na Zona Norte de São Paulo",
        "lead": "A Veloce Auto Specialista fica na Av. Casa Verde, 3010, pertinho de Santana, Limão, Freguesia do Ó e da "
                "Marginal Tietê. Uma oficina dedicada só a carros premium e importados, com diagnóstico completo, peças "
                "genuínas e relatório técnico em cada entrega.",
        "botao": "Falar com a oficina no WhatsApp",
        "whatsapp_msg": "Olá, quero um orçamento. Carro (modelo/ano): ",
        "breadcrumb": "Oficina de importados na Zona Norte",
        "servico": "Oficina mecânica de carros importados e premium",
        "servico_tipo": "Manutenção, diagnóstico e reparo de veículos importados",
        "secoes": [
            {"h2": "Mecânica de importados perto de você", "p": [
                "Quem tem carro importado na Zona Norte muitas vezes atravessa a cidade até a concessionária ou acaba "
                "numa oficina genérica que \"mexe em tudo\". A Veloce nasceu justamente para oferecer o meio-termo que "
                "faltava: nível técnico de montadora, atendimento próximo e transparência total, aqui na Casa Verde.",
                "Atendemos clientes de toda a Zona Norte (Santana, Casa Verde, Limão, Freguesia do Ó, Vila Maria, "
                "Tucuruvi, Mandaqui, Parada Inglesa, Jardim São Paulo) e de toda São Paulo.",
            ]},
            {"h2": "Marcas que atendemos", "p": ["Trabalhamos só com marcas premium. Veja a página de cada uma:"],
             "chips": list(MARCAS_LINKS)},
            {"h2": "Serviços", "cards": [
                ("Diagnóstico eletrônico", "Scanner profissional e leitura completa das centrais para achar a causa "
                 "real de qualquer defeito."),
                ("Revisão e manutenção preventiva", 'Plano da montadora, óleo com a especificação correta e peças '
                 'genuínas. <a href="/manutencao-preventiva/">Ver revisão</a>.'),
                ("Manutenção corretiva", "Motor, câmbio, arrefecimento, suspensão, freios e elétrica, com garantia "
                 "técnica do serviço."),
                ("Remap", 'Reprogramação de motor feita na própria oficina, com leitura da ECU e dinamômetro próprio. '
                 '<a href="/remap/">Ver remap</a>.'),
                ("Inspeção pré-compra", 'Avaliação completa antes de comprar um importado usado. '
                 '<a href="/inspecao-pre-compra/">Ver inspeção</a>.'),
                ("Dinamômetro próprio", 'Medição de potência e torque no nosso dinamômetro, com ou sem remap. '
                 '<a href="/dinamometro/">Ver dinamômetro</a>.'),
                ("Performance e personalização", "Escapamentos, rodas, freios e acertos técnicos com critério."),
            ]},
            {"h2": "Por que escolher a Veloce", "cards": [
                ("Só carros premium", "Equipe e equipamentos dedicados a importados, e não uma oficina que faz de tudo."),
                ("Peças genuínas", "Você sabe a procedência de cada peça antes de aprovar o orçamento."),
                ("Orçamento aprovado item a item", "Nada é feito sem o seu \"pode\". Se surgir algo novo, avisamos antes."),
                ("Relatório técnico", "Cada entrega sai com o registro do que foi feito e do que acompanhar."),
            ]},
            {"h2": "Oficina especializada x concessionária x oficina comum", "table": [
                ["", "Concessionária", "Oficina comum", "Veloce"],
                ["Foco", "Uma marca", "Todos os carros", "Só carros premium e importados"],
                ["Peças", "Genuínas", "Varia", "Genuínas"],
                ["Diagnóstico", "Scanner da marca", "Muitas vezes genérico", "Scanner profissional e leitura completa das centrais"],
                ["Orçamento", "Pacote fechado", "Varia", "Item por item, com aprovação do cliente"],
                ["Entrega", "Ordem de serviço", "Varia", "Relatório técnico do que foi feito"],
                ["Atendimento", "Consultor", "Varia", "Contato direto com quem cuida do seu carro"],
            ]},
            {"h2": "Como chegar", "p": [
                "Estamos na <strong>Av. Casa Verde, 3010</strong>, no bairro Casa Verde. Para quem vem pela Marginal "
                "Tietê, o acesso é rápido, e de Santana, do Limão e da Freguesia do Ó são poucos minutos até a oficina. "
                "O mapa abaixo mostra o caminho.",
                "Horário: segunda a sexta, das 8h às 18h, e sábado, das 8h às 12h.",
            ]},
        ],
        "faq_h2": "Perguntas frequentes",
        "faq": [
            ("Onde fica a Veloce Auto Specialista?",
             "Na Av. Casa Verde, 3010, bairro Casa Verde, Zona Norte de São Paulo, CEP 02520-300."),
            ("Qual o horário de funcionamento?",
             "De segunda a sexta, das 8h às 18h, e aos sábados, das 8h às 12h."),
            ("Vocês atendem carros nacionais?",
             "Nosso foco são carros premium e importados: BMW, MINI, Audi, Mercedes-Benz, Porsche, Land Rover, Jaguar, "
             "Volvo e Lamborghini."),
            ("Atendem clientes de outras regiões de São Paulo?",
             "Sim. Muitos clientes vêm de outras zonas da cidade pela especialização em carros premium."),
            ("Como faço um orçamento?",
             "Pelo WhatsApp: mande o modelo, o ano e o que está acontecendo. Para um orçamento exato, fazemos o "
             "diagnóstico na oficina e você aprova item por item."),
        ],
        "cta_h2": "Fale com a oficina",
        "cta_p": "Mande o modelo, o ano e o que precisa. Respondemos pelo WhatsApp.",
    },
]

# ------------------------------------------------------------------ TROCA DE ÓLEO DO CÂMBIO AUTOMÁTICO
# Confirmado com o dono em 05/11/2026: fazem a troca. NÃO fazem conserto de câmbio nem adaptação pelo scanner,
# e o preço não é publicado. Não escrever que usam máquina de troca sem o dono confirmar.
SERVICOS.append({
    "slug": "troca-de-oleo-cambio-automatico",
    "title": "Troca de Óleo do Câmbio Automático em SP | Veloce",
    "description": "Troca de óleo do câmbio automático em São Paulo para BMW, Audi, Mercedes, Volvo, Land Rover e Porsche: óleo da especificação da montadora e peças genuínas.",
    "h1": "Troca de óleo do câmbio automático em São Paulo",
    "lead": "O câmbio automático do seu carro premium também tem óleo com prazo. Na Veloce, na Zona Norte de São Paulo, "
            "a troca é feita com o óleo da especificação da montadora, peças genuínas e leitura da central do câmbio "
            "antes e depois do serviço.",
    "botao": "Pedir orçamento da troca no WhatsApp",
    "whatsapp_msg": "Olá, quero um orçamento de troca de óleo do câmbio automático. Carro (modelo/ano/km): ",
    "breadcrumb": "Troca de óleo do câmbio automático",
    "servico": "Troca de óleo do câmbio automático",
    "servico_tipo": "Troca de óleo de câmbio automático e de dupla embreagem em carros importados",
    "secoes": [
        {"h2": "Óleo de câmbio \"vitalício\" não existe", "p": [
            "Muitos câmbios automáticos saem de fábrica com a informação de que o óleo dura a vida toda. Na prática, o "
            "óleo perde as propriedades com o calor, o tempo e o trânsito pesado de São Paulo, e o câmbio começa a dar "
            "sinais: trocas mais duras, trancos e demora para engatar.",
            "Trocar o óleo no tempo certo é a manutenção mais barata que um câmbio automático pode receber. Ela não "
            "conserta peça quebrada, mas evita que o desgaste chegue lá.",
        ]},
        {"h2": "Quando trocar o óleo do câmbio automático", "cards": [
            ("Pelo plano da montadora", "Alguns fabricantes indicam a troca por quilometragem; outros não indicam "
             "nenhuma. Avaliamos o seu modelo e o seu uso."),
            ("Uso severo", "Trânsito de São Paulo, anda e para, subidas e carro carregado esquentam o óleo e encurtam "
             "a vida útil dele."),
            ("Carro usado sem histórico", "Se você não sabe se o óleo do câmbio já foi trocado, vale avaliar logo "
             "depois da compra."),
            ("Primeiros sinais", "Trocas mais duras ou demora para engatar o D e o R pedem avaliação antes de o "
             "problema crescer."),
        ]},
        {"h2": "Sinais de que o câmbio pede atenção", "check": [
            "Trancos nas trocas de marcha, principalmente em baixa velocidade",
            "Demora para engatar ao colocar em D ou R",
            "Rotação sobe e o carro demora a responder",
            "Trocas mais duras com o câmbio frio",
            "Aviso de falha do câmbio no painel",
            "Manchas de óleo embaixo do carro",
        ], "p_depois": [
            "Esses sinais nem sempre se resolvem só com a troca do óleo. Por isso a leitura da central do câmbio vem "
            "antes: você sabe o que esperar antes de aprovar o serviço."]},
        {"h2": "Como é feita a troca na Veloce", "steps": [
            ("Leitura da central do câmbio.", "Scanner profissional para ver falhas registradas antes de qualquer serviço."),
            ("Orçamento detalhado.", "Óleo, filtro e juntas que o seu câmbio usa, com a procedência de cada peça."),
            ("Troca com o óleo da especificação da montadora.", "Cada câmbio tem o seu óleo: usar o errado causa "
             "trancos e desgaste."),
            ("Nível conferido do jeito que o fabricante manda.", "Em muitos câmbios o nível só é certo com o óleo na "
             "temperatura indicada pela montadora."),
            ("Teste de rodagem e relatório.", "Conferimos as trocas de marcha rodando e você recebe o registro do serviço."),
        ]},
        {"h2": "Câmbios que atendemos", "table": [
            ["Tipo de câmbio", "Onde aparece"],
            ["Automático convencional (conversor de torque)", "BMW, Mercedes-Benz (7G e 9G), Land Rover, Jaguar, Volvo e Audi tiptronic"],
            ["Dupla embreagem", "Audi S tronic, Porsche PDK, Mercedes de tração dianteira e MINI"],
        ]},
        {"h2": "Troca de óleo do câmbio por marca", "p": [
            "Cada marca usa câmbios e óleos próprios. Veja a página da sua:"],
         "chips": list(MARCAS_LINKS)},
        {"h2": "Quanto custa a troca de óleo do câmbio automático", "p": [
            "O valor depende do câmbio do seu carro: a quantidade de óleo varia muito de um câmbio para outro, alguns "
            "têm filtro e juntas que são trocados junto, e o óleo de cada montadora tem preço diferente.",
            "Por isso o orçamento é feito para o seu modelo. Mande o modelo, o ano e a quilometragem pelo WhatsApp que "
            "respondemos com o valor, peça por peça.",
        ]},
        {"h2": "Serviços relacionados", "cards": [
            ("Revisão completa", 'O óleo do câmbio entra no plano de manutenção junto com os outros itens. '
             '<a href="/manutencao-preventiva/">Ver revisão de importados</a>.'),
            ("Remap de câmbio", 'Reprogramação da central do câmbio para trocas mais rápidas. '
             '<a href="/remap/cambio/">Ver remap de câmbio</a>.'),
            ("Inspeção pré-compra", 'Vai comprar um usado? Avaliamos o câmbio antes do negócio. '
             '<a href="/inspecao-pre-compra/">Ver inspeção pré-compra</a>.'),
        ]},
        {"h2": "Para saber mais sobre câmbio automático", "cards": [
            ("Quando trocar o óleo do câmbio automático?", 'Intervalos, uso severo e os sinais de que passou da hora. '
             '<a href="/blog/quando-trocar-oleo-cambio-automatico/">Ler o artigo</a>.'),
            ("Qual o óleo certo para câmbio automático?", 'Por que cada câmbio tem o seu óleo e o risco de usar o errado. '
             '<a href="/blog/oleo-de-cambio-automatico/">Ler o artigo</a>.'),
            ("Câmbio automático dando tranco: o que pode ser?", 'As causas mais comuns e o que fazer primeiro. '
             '<a href="/blog/cambio-automatico-dando-tranco/">Ler o artigo</a>.'),
        ]},
        ATENDIMENTO,
    ],
    "faq_h2": "Perguntas frequentes sobre troca de óleo do câmbio",
    "faq": [
        ("Óleo de câmbio automático precisa ser trocado?",
         "Sim. Mesmo quando o manual fala em óleo de longa duração, o óleo perde as propriedades com o tempo e o calor. "
         "No uso severo de São Paulo, a troca no tempo certo evita trancos e desgaste."),
        ("De quanto em quanto tempo trocar o óleo do câmbio automático?",
         "Depende do câmbio e do uso. Seguimos o que a montadora indica para o seu modelo e avaliamos o uso do carro: "
         "trânsito pesado costuma pedir um intervalo menor."),
        ("Quanto custa a troca de óleo do câmbio automático?",
         "Depende do modelo, da quantidade de óleo e de o câmbio ter filtro e juntas. Mande o modelo, o ano e a "
         "quilometragem pelo WhatsApp que respondemos com o orçamento."),
        ("A troca de óleo resolve o tranco no câmbio?",
         "Em muitos casos melhora, mas nem todo tranco é do óleo. Por isso lemos a central do câmbio antes e dizemos "
         "o que esperar antes de você aprovar o serviço."),
        ("Vocês trocam o óleo do câmbio de dupla embreagem (S tronic, PDK)?",
         "Sim. Os câmbios de dupla embreagem têm óleo e filtro com intervalo próprio, e a troca segue a especificação "
         "da montadora."),
        ("Qual óleo vocês usam?",
         "O óleo da especificação indicada pela montadora para o seu câmbio, com peças genuínas. Você sabe a "
         "procedência de tudo antes de aprovar."),
    ],
    "cta_h2": "Agende a troca de óleo do câmbio",
    "cta_p": "Mande o modelo, o ano e a quilometragem. Um especialista responde pelo WhatsApp com o orçamento.",
})

# ------------------------------------------------------------------ DIAGNÓSTICO AUTOMOTIVO (preparado em 05/12/2026)
# Planilha de clientes de novembro: diagnóstico foi o serviço mais fechado (15 de 53). "diagnóstico automotivo" 390/mês
# (SD 11). Sem preço. Câmbio: só leitura da central (sem ajuste/adaptação pelo scanner, sem conserto de câmbio).
SERVICOS.append({
    "slug": "diagnostico-automotivo",
    "title": "Diagnóstico Automotivo de Importados em SP | Veloce",
    "description": "Diagnóstico automotivo de carros importados em São Paulo: leitura de todas as centrais, injeção, eletrônica e luz no painel. Relatório antes do orçamento.",
    "h1": "Diagnóstico automotivo de importados em São Paulo",
    "lead": "Luz de injeção acesa, aviso no painel ou um defeito que ninguém encontra? Na Veloce, na Zona Norte de São "
            "Paulo, o diagnóstico começa pela leitura de todas as centrais do carro e termina com um relatório: você "
            "sabe a causa antes de aprovar qualquer serviço.",
    "botao": "Agendar diagnóstico no WhatsApp",
    "whatsapp_msg": "Olá, quero agendar um diagnóstico. Carro (modelo/ano) e o que está acontecendo: ",
    "breadcrumb": "Diagnóstico automotivo",
    "servico": "Diagnóstico automotivo",
    "servico_tipo": "Diagnóstico eletrônico e mecânico de carros importados e premium",
    "secoes": [
        {"h2": "Por que o diagnóstico vem antes de tudo", "p": [
            "Os carros premium têm dezenas de centrais eletrônicas conversando entre si. Um mesmo sintoma, como uma "
            "luz no painel ou um motor falhando, pode ter várias causas. Trocar peça no chute sai caro e muitas vezes "
            "não resolve.",
            "O diagnóstico separa o sintoma da causa: lê as falhas registradas, confere os sensores em funcionamento e "
            "testa o carro rodando. Só depois disso vem o orçamento, peça por peça.",
        ]},
        {"h2": "O que o diagnóstico da Veloce verifica", "cards": [
            ("Injeção eletrônica", 'Luz de injeção, falhas de ignição, perda de força e consumo alto. Veja <a href="/blog/luz-da-injecao-acesa/">o que pode ser a luz da injeção</a>.'),
            ("Todas as centrais", "Motor, câmbio, freios, airbag, conforto, assistências e multimídia, com o histórico de falhas de cada uma."),
            ("Elétrica e bateria", "Bateria, alternador e consumo com o carro desligado. Bateria fraca gera avisos em vários sistemas ao mesmo tempo."),
            ("Arrefecimento", "Temperatura, vazamentos, termostato e bomba d'água, antes que o motor sofra."),
            ("Freios e suspensão", "Avisos de freio, sensores, suspensão a ar e ruídos."),
            ("Ar-condicionado e conforto", "Climatização, vidros, travas e módulos de conforto."),
        ]},
        {"h2": "Sinais de que o seu carro precisa de diagnóstico", "check": [
            "Luz da injeção ou do motor acesa no painel",
            "Vários avisos aparecendo ao mesmo tempo",
            "Motor falhando, tremendo ou perdendo força",
            "Consumo de combustível maior que o normal",
            "Carro que já passou por outra oficina e o defeito voltou",
            "Antes de comprar um importado usado",
        ]},
        {"h2": "Como funciona o diagnóstico", "steps": [
            ("Conversa sobre o problema.", "Quando acontece, desde quando e o que já foi feito no carro."),
            ("Leitura completa das centrais.", "Scanner profissional com acesso às centrais do seu modelo e ao histórico de falhas."),
            ("Testes e conferência.", "Sensores em funcionamento, medições e teste de rodagem quando necessário."),
            ("Relatório e orçamento.", "Você recebe a causa encontrada e o orçamento detalhado antes de aprovar qualquer serviço."),
        ]},
        {"h2": "Diagnóstico por marca", "p": ["Cada marca tem as suas centrais e os seus pontos conhecidos. Veja a página da sua:"],
         "chips": list(MARCAS_LINKS)},
        {"h2": "Quanto custa o diagnóstico automotivo", "p": [
            "Depende do carro e do tipo de problema: uma leitura de falhas é rápida, um defeito intermitente pede mais "
            "testes. Mande o modelo, o ano e o que está acontecendo pelo WhatsApp que explicamos como vai ser o diagnóstico "
            "do seu carro antes de você trazer.",
        ]},
        {"h2": "Serviços relacionados", "cards": [
            ("Revisão e manutenção", 'Depois do diagnóstico, o plano de manutenção certo para o seu carro. <a href="/manutencao-preventiva/">Ver revisão de importados</a>.'),
            ("Inspeção pré-compra", 'O diagnóstico completo antes de comprar um importado usado. <a href="/inspecao-pre-compra/">Ver inspeção pré-compra</a>.'),
            ("Troca de óleo do câmbio", 'Quando a leitura do câmbio pede a troca do óleo. <a href="/troca-de-oleo-cambio-automatico/">Ver troca de óleo do câmbio</a>.'),
        ]},
        ATENDIMENTO,
    ],
    "faq_h2": "Perguntas frequentes sobre diagnóstico automotivo",
    "faq": [
        ("O que é diagnóstico automotivo?", "É a investigação da causa de um defeito: leitura das centrais eletrônicas, testes dos sensores e do carro rodando, antes de qualquer troca de peça."),
        ("O scanner resolve o problema sozinho?", "Não. O scanner mostra as falhas registradas, mas é a interpretação técnica e os testes que encontram a causa real."),
        ("A luz da injeção acesa é grave?", 'Depende. Luz fixa pede diagnóstico em breve; luz piscando indica falha de ignição e pede parar o carro. Veja <a href="/blog/luz-da-injecao-acesa/">o que pode ser</a>.'),
        ("Vocês fazem diagnóstico de todas as marcas?", "O foco é em importados e premium: BMW, Mercedes-Benz, Audi, Porsche, Volvo, Land Rover, MINI e outras. Mande o modelo pelo WhatsApp."),
        ("Quanto tempo leva o diagnóstico?", "Depende do problema. Uma leitura de falhas é rápida; defeitos intermitentes podem pedir mais testes. Combinamos o prazo antes."),
        ("Onde fica a oficina?", "Na Av. Casa Verde, 3010, na Zona Norte de São Paulo, perto da Marginal Tietê e de Santana."),
    ],
    "cta_h2": "Agende o diagnóstico do seu carro",
    "cta_p": "Mande o modelo, o ano e o que está acontecendo. Um especialista responde pelo WhatsApp.",
})
