"""
Definição das etapas de montagem.
Fonte de verdade para toda a lógica de checklist e validação.
"""

ETAPAS = [
    {
        "numero": 1,
        "nome": "Estrutura",
        "objetivo": "Preparar a base física da máquina para a remontagem interna.",
        "instrucao": (
            "Posicione a carcaça deitada, fixe as 4 rodas na base e depois coloque a máquina em pé. "
            "Essa etapa garante estabilidade para receber o tambor e os demais componentes internos."
        ),
        "itens": [
            "Carcaça posicionada corretamente (deitada)",
            "Rodas fixadas (4 unidades)",
            "Máquina posicionada em pé após instalação das rodas",
            "Estrutura firme e sem folga aparente",
            "Máquina estável para continuar a remontagem",
        ],
        "observacao": (
            "A máquina deve ficar em base estável. O manual orienta que a máquina seja mantida em local "
            "liso, limpo, seco, estável e com boa ventilação antes da operação."
        ),
        "erro_comum": "Avançar com a carcaça instável ou com roda mal fixada pode dificultar o alinhamento das próximas peças.",
        "critica": False,
        "alerta": None,
    },
    {
        "numero": 2,
        "nome": "Posicionamento Inicial",
        "objetivo": "Inserir o tambor e posicionar placas, chicote e cabos antes de qualquer fixação definitiva.",
        "instrucao": (
            "Insira o tambor na carcaça, mantendo-o sem fixação. Posicione as placas no local, também sem fixar. "
            "Em seguida, posicione o chicote único e passe os cabos pelos caminhos definidos na carcaça."
        ),
        "itens": [
            "Tambor inserido na carcaça",
            "Tambor mantido sem fixação, livre para ajuste",
            "Placas posicionadas no local, ainda sem fixação",
            "Chicote posicionado conforme caminho de montagem",
            "Cabos passados pelos caminhos da carcaça",
            "Cabos alcançam os pontos de conexão necessários",
            "Nenhum cabo ficará inacessível após as próximas fixações",
        ],
        "observacao": (
            "Esta etapa segue a ordem real dos técnicos. O tambor fica solto de propósito para permitir ajuste, "
            "passagem de cabos e acesso às conexões seguintes. Não fixe o tambor agora."
        ),
        "erro_comum": (
            "Erro frequente: fixar o tambor ou as placas cedo demais. Isso pode bloquear acesso a cabos, "
            "sensores ou conexões internas."
        ),
        "critica": True,
        "alerta": "ordem_obrigatoria",
    },
    {
        "numero": 3,
        "nome": "Organização de Cabos",
        "objetivo": "Organizar o chicote e os cabos antes das conexões e fixações definitivas.",
        "instrucao": (
            "Organize os cabos no caminho feito pelos técnicos, sem alterar a rota do chicote. Aplique as "
            "abraçadeiras nos pontos necessários, mantendo folga suficiente para conexão e evitando contato "
            "com áreas críticas."
        ),
        "itens": [
            "Cabos organizados antes da fixação",
            "Cabos sem tensão ou estiramento",
            "Cabos sem interferência com partes móveis",
            "Abraçadeiras aplicadas nos pontos necessários",
            "Cabos afastados de áreas críticas, como ventoinha, dissipador, fonte e tubulações",
            "Cabos não cruzam pontos de fixação das placas ou do tambor",
            "Chicote mantém caminho padrão da remontagem",
        ],
        "observacao": (
            "O chicote já fica agrupado por abraçadeiras para facilitar a remontagem. A função aqui não é "
            "refazer o chicote, e sim posicioná-lo corretamente dentro da máquina."
        ),
        "erro_comum": "Apertar abraçadeira demais pode esmagar cabo. Deixar cabo solto demais pode causar contato com ventoinha ou partes quentes.",
        "critica": False,
        "alerta": None,
    },
    {
        "numero": 4,
        "nome": "Conexões no Tambor",
        "objetivo": "Realizar as conexões elétricas do tambor antes de continuar a montagem dos demais componentes.",
        "instrucao": (
            "Conecte os cabos na parte superior e nas laterais do tambor conforme as referências visuais. "
            "Fixe os terminais tipo anel com parafuso e porca, sem deixar fio exposto ou terminal frouxo."
        ),
        "itens": [
            "Cabos conectados na parte superior do tambor",
            "Cabos conectados nas laterais do tambor",
            "Terminais tipo anel fixados corretamente",
            "Porcas apertadas",
            "Terminais não giram após aperto",
            "Sem fios soltos ou expostos",
            "Cabos continuam com folga suficiente após a conexão",
        ],
        "observacao": (
            "As conexões do tambor são críticas para funcionamento do gerador. O manual identifica o gerador "
            "de oxi-hidrogênio como componente interno principal da máquina."
        ),
        "erro_comum": "Terminal tipo anel aparentemente encaixado, mas sem aperto real. Sempre confirme se o terminal não gira.",
        "critica": True,
        "alerta": "critica",
    },
    {
        "numero": 5,
        "nome": "Dissipador / Ventilador",
        "objetivo": "Instalar o dissipador e garantir ventilação livre para evitar superaquecimento.",
        "instrucao": (
            "Conecte os cabos do dissipador na placa antes da fixação. Depois posicione o dissipador/ventilador, "
            "fixe os parafusos e confira manualmente se a ventoinha gira livremente."
        ),
        "checklist": [
            "Cabos do dissipador conectados na placa antes da fixação",
            "Dissipador posicionado corretamente",
            "Parafusos fixados",
            "Cabos afastados da hélice da ventoinha",
        ],
        "verificacao": {
            "pergunta": "A ventoinha gira livremente, sem resistência, ruído ou interferência de cabos?",
            "acoes_se_nao": [
                "Ajustar fixação do dissipador",
                "Verificar interferência de cabos próximos à ventoinha",
                "Reposicionar cabos ou abraçadeiras que estejam no caminho da hélice",
            ],
            "revalidacao": "Após a correção, a ventoinha gira livremente agora?",
        },
        "observacao": (
            "O manual aponta que falha na ventilação pode causar superaquecimento e parada da máquina. "
            "Essa etapa não deve ser avançada se a ventoinha estiver travando."
        ),
        "erro_comum": "Fixar o dissipador antes de conectar os cabos. Depois da fixação, o acesso fica limitado.",
        "critica": True,
        "alerta": "nao_avancar",
    },
    {
        "numero": 6,
        "nome": "Sistema do Reagente",
        "objetivo": "Montar o sistema do reagente e garantir mangueiras e válvula sem vazamento aparente.",
        "instrucao": (
            "Fixe o recipiente do reagente, instale a válvula solenoide, conecte a bobina da válvula, instale "
            "a conexão em L e direcione a mangueira conforme o padrão da máquina."
        ),
        "itens": [
            "Recipiente do reagente fixado",
            "Válvula solenoide instalada",
            "Bobina da válvula conectada",
            "Conexão em L instalada",
            "Mangueira conectada",
            "Mangueira direcionada corretamente",
            "Mangueira sem dobra, estrangulamento ou tensão",
            "Sem vazamentos aparentes nos pontos de conexão",
        ],
        "observacao": (
            "O manual identifica a válvula solenoide do agente de limpeza e o tanque de adição do HHO agent "
            "como partes do sistema. Mantenha o caminho da mangueira livre e firme."
        ),
        "erro_comum": "Mangueira encaixada, mas frouxa. Confirme fixação e direção antes de seguir.",
        "critica": False,
        "alerta": None,
    },
    {
        "numero": 7,
        "nome": "Sensores",
        "objetivo": "Instalar sensores e conexões associadas mantendo leitura e segurança do sistema.",
        "instrucao": (
            "Fixe o sensor de vibração, instale o conector externo e o conjunto tubular. Depois instale o "
            "sensor de vácuo, conecte a mangueira ao sensor e conecte os cabos dos sensores."
        ),
        "itens": [
            "Sensor de vibração fixado",
            "Conector externo instalado",
            "Conjunto tubular fixado",
            "Sensor de vácuo instalado",
            "Mangueira conectada ao sensor de vácuo",
            "Mangueira sem dobra ou obstrução",
            "Cabos dos sensores conectados",
            "Sensores firmes, sem folga aparente",
        ],
        "observacao": (
            "O manual orienta verificar se o sensor de vácuo está funcional antes da operação. Sensor ou "
            "mangueira mal conectados podem impedir funcionamento correto da máquina."
        ),
        "erro_comum": "Conectar o cabo do sensor e esquecer a mangueira, ou deixar a mangueira dobrada.",
        "critica": True,
        "alerta": "critica",
    },
    {
        "numero": 8,
        "nome": "Conexões Gerais",
        "objetivo": "Conferir todas as conexões elétricas antes da fixação das placas.",
        "instrucao": (
            "Percorra os conectores conforme o padrão das imagens. Confirme que nenhum conector está solto, "
            "invertido ou fora de posição. Organize os cabos após a conexão, mantendo a ordem definida pelos técnicos."
        ),
        "itens": [
            "Conectores encaixados conforme padrão",
            "Nenhum conector solto",
            "Nenhum conector invertido",
            "Nenhum cabo tracionado após conexão",
            "Cabos organizados após conexão",
            "Conexões permanecem acessíveis para conferência antes da fixação das placas",
        ],
        "observacao": (
            "Esta etapa é uma trava antes da fixação das placas. Depois que as placas forem fixadas, "
            "o acesso a alguns cabos fica limitado."
        ),
        "erro_comum": "Conector aparentemente encaixado, mas sem travamento completo. Faça conferência visual e toque leve.",
        "critica": True,
        "alerta": "nao_avancar",
    },
    {
        "numero": 9,
        "nome": "Fixação das Placas",
        "objetivo": "Fixar as placas sem esmagar cabos e mantendo os conectores seguros.",
        "instrucao": (
            "Fixe as placas na estrutura apenas após conferir as conexões gerais. Antes de apertar cada "
            "parafuso, confirme que nenhum cabo ficou preso entre a placa e a carcaça."
        ),
        "itens": [
            "Placas posicionadas corretamente",
            "Cabos não pressionados pelas placas",
            "Nenhum cabo preso sob a placa",
            "Parafusos fixados",
            "Placas firmes",
            "Cabos direcionados para seus pontos de conexão",
        ],
        "observacao": "Após fixar as placas, o acesso aos cabos fica mais limitado. Faça a conferência antes do aperto final.",
        "erro_comum": "Prender cabo atrás da placa. Isso pode gerar falha intermitente difícil de encontrar no teste.",
        "critica": True,
        "alerta": "critica",
    },
    {
        "numero": 10,
        "nome": "Fonte",
        "objetivo": "Instalar e conectar a fonte de alimentação de forma firme e protegida.",
        "instrucao": (
            "Posicione e fixe a fonte. Instale o borne de conexão, conecte os cabos na parte traseira e "
            "instale as tampas de proteção."
        ),
        "itens": [
            "Fonte posicionada",
            "Fonte fixada",
            "Borne de conexão instalado",
            "Cabos conectados na parte traseira da fonte",
            "Cabos firmes nos bornes",
            "Tampa de proteção instalada",
            "Nenhum terminal energizável exposto",
        ],
        "observacao": (
            "O manual informa que a alimentação elétrica deve estar correta e com aterramento adequado. "
            "Na remontagem, a prioridade é garantir conexão firme e proteção instalada."
        ),
        "erro_comum": "Deixar tampa de proteção para depois. A proteção deve ser instalada antes de liberar a máquina para teste.",
        "critica": True,
        "alerta": "critica",
    },
    {
        "numero": 11,
        "nome": "Alimentação do Tambor",
        "objetivo": "Conectar a alimentação do tambor com polaridade correta.",
        "instrucao": (
            "Conecte os cabos de alimentação no tambor e depois na fonte, mantendo a polaridade correta. "
            "Antes de avançar, confirme positivo no positivo e negativo no negativo."
        ),
        "checklist": [
            "Cabos de alimentação conectados no tambor",
            "Cabos de alimentação conectados na fonte",
            "Cabos firmes nos pontos de conexão",
            "Cabos não estão tensionados após conexão",
        ],
        "verificacao": {
            "pergunta": "A polaridade está correta? (positivo no positivo e negativo no negativo)",
            "acoes_se_nao": [
                "Corrigir a ligação antes de qualquer outra ação",
                "Conferir novamente a marcação dos cabos no tambor",
                "Conferir novamente a marcação dos cabos na fonte",
            ],
            "revalidacao": "Após a correção, a polaridade está correta agora?",
        },
        "observacao": "Não avance sem confirmar a polaridade. Ligação invertida pode danificar a máquina.",
        "erro_comum": "Inverter positivo e negativo por seguir apenas a posição física do cabo. Sempre confira a marcação.",
        "critica": True,
        "alerta": "nao_avancar",
    },
    {
        "numero": 12,
        "nome": "Finalização",
        "objetivo": "Concluir a montagem estrutural e elétrica principal.",
        "instrucao": (
            "Fixe o tambor na carcaça somente após todas as conexões anteriores. Depois conecte e fixe o "
            "disjuntor e conecte o cabo de alimentação principal."
        ),
        "itens": [
            "Tambor fixado na carcaça",
            "Tambor firme, sem movimentação indevida",
            "Disjuntor conectado",
            "Disjuntor fixado",
            "Cabo de alimentação principal conectado",
            "Cabo de alimentação sem tensão ou esmagamento",
        ],
        "observacao": "A fixação final do tambor é feita apenas neste ponto porque antes ele precisa ficar livre para ajuste e conexão.",
        "erro_comum": "Fixar o tambor antes de confirmar todas as conexões. Se isso ocorrer, pode ser necessário soltar novamente.",
        "critica": True,
        "alerta": "ordem_obrigatoria",
    },
    {
        "numero": 13,
        "nome": "Verificação Final",
        "objetivo": "Fazer inspeção visual completa antes do teste básico.",
        "instrucao": (
            "Realize uma inspeção visual completa da parte interna. Verifique cabos, fixações, mangueiras, "
            "sensores, fonte, tambor e organização geral. Insira a solução no sistema conforme procedimento "
            "interno da empresa."
        ),
        "itens": [
            "Solução inserida no sistema",
            "Verificação visual geral realizada",
            "Nenhum cabo solto identificado",
            "Nenhuma peça sem fixação identificada",
            "Nenhuma mangueira solta identificada",
            "Nenhum vazamento aparente identificado",
            "Organização interna adequada",
            "Nenhum cabo próximo da ventoinha ou áreas críticas",
            "Tampas e proteções instaladas",
        ],
        "observacao": (
            "O manual diferencia adição de água e eletrólito. Não confundir os pontos de abastecimento. "
            "A solução deve seguir o procedimento correto definido pela empresa."
        ),
        "erro_comum": "Inserir solução sem revisar visualmente a máquina. A inspeção deve vir junto da finalização.",
        "critica": False,
        "alerta": None,
    },
    {
        "numero": 14,
        "nome": "Teste Básico",
        "objetivo": "Verificar se a máquina responde corretamente antes de liberar para o teste do testador.",
        "instrucao": (
            "Com a montagem finalizada, faça uma checagem básica de funcionamento. Ligue a máquina conforme "
            "procedimento seguro, observe o painel e confira se não há vazamentos, ruídos anormais ou alertas inesperados."
        ),
        "checklist": [
            "Máquina liga normalmente",
            "Painel acende/responde corretamente",
            "Ventoinha funcionando",
            "Sem vazamentos aparentes",
            "Sem ruídos anormais",
            "Sem cheiro, aquecimento ou comportamento fora do normal",
            "Nível de água/solução conferido conforme procedimento interno",
        ],
        "verificacao": {
            "pergunta": "A máquina passou no teste básico sem anormalidades?",
            "acoes_se_nao": [
                "Desligar a máquina com segurança",
                "Registrar a anormalidade observada",
                "Revisar conexões elétricas, mangueiras, sensores e ventoinha",
                "Acionar técnico responsável antes de liberar para teste",
            ],
            "revalidacao": "Após a correção, a máquina passou no teste básico agora?",
        },
        "observacao": (
            "O manual recomenda verificar conexões, nível, ventilação e funcionamento geral antes da operação. "
            "Esta etapa não substitui o teste do testador; ela apenas evita liberar uma montagem claramente incorreta."
        ),
        "erro_comum": "Enviar para teste sem ligar e observar o básico. Isso aumenta retrabalho e dificulta descobrir onde ocorreu o erro.",
        "critica": True,
        "alerta": "nao_avancar",
    },
]

TOTAL_ETAPAS = len(ETAPAS)


def get_etapa_by_numero(numero: int) -> dict | None:
    for e in ETAPAS:
        if e["numero"] == numero:
            return e
    return None


def get_nome_etapa(numero: int) -> str:
    e = get_etapa_by_numero(numero)
    return e["nome"] if e else f"Etapa {numero}"
