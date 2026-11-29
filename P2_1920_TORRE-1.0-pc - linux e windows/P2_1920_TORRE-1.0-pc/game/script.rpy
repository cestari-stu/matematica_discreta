# ==============================================================================
# TORRE DE HANOI - SCRIPT COMPLETO (CORRIGIDO E TESTADO)
# Banco compacto por dicionario de niveis (Niveis 0 a 5)
# Resolucao Alvo: 1920x1080 (Full HD) | Sprites de Personagens: 600x600 px
# ==============================================================================

define config.rollback_enabled = False
define config.allow_skipping = False
define config.fast_skipping = False
define config.save = False


# ------------------------------------------------------------------------------
# AUDIOS (ARQUIVOS .OGG EM audio/)
# ------------------------------------------------------------------------------
define audio.acerto = "audio/Acerto.ogg"
define audio.derrota = "audio/Derrota.ogg"
define audio.erro = "audio/Erro.ogg"
define audio.entrada = "audio/Entrada.ogg"
define audio.pre_torre = "audio/Pré Torre.ogg"
define audio.fase_1 = "audio/Fase 1.ogg"
define audio.fase_2 = "audio/Fase 2.ogg"
define audio.fase_3 = "audio/Fase 3.ogg"
define audio.fase_4 = "audio/Fase 4.ogg"
define audio.fase_5 = "audio/Fase 5.ogg"
define audio.tela_inicial = "audio/Tela inicial.ogg"
define audio.vitoria = "audio/Vitoria.ogg"

# ------------------------------------------------------------------------------
# TRANSFORMACOES DE POSICIONAMENTO (1920x1080 - SPRITES 600x600)
# ------------------------------------------------------------------------------
transform pos_solo:
    xcenter 960
    yalign 1.0
    zoom 1.15

transform pos_esq:
    xcenter 400
    yalign 1.0
    zoom 1.12

transform pos_dir:
    xcenter 1520
    yalign 1.0
    zoom 1.12

transform pos_centro:
    xcenter 960
    yalign 1.0
    zoom 1.12

# Posicoes dedicadas para cercar Dante no trono (1920x1080 - sprites 600x600)
transform pos_trono_dante:
    xcenter 960
    yalign 1.0
    zoom 1.15

transform pos_trono_esq_frente:
    xcenter 380
    yalign 1.0
    zoom 1.08

transform pos_trono_dir_frente:
    xcenter 1540
    yalign 1.0
    zoom 1.08

transform pos_trono_fundo_esq:
    xcenter 670
    yalign 0.94
    zoom 1.00

transform pos_trono_fundo_dir:
    xcenter 1250
    yalign 0.94
    zoom 1.00

init python:
    import builtins
    import random

    # Atalho de debug/teste para saltar direto aos finais (False = jogo inteiro sem pular nada)
    MODO_TESTE_FINAIS = False

    def restaurar_funcao_traducao():
        if not callable(getattr(builtins, "_", None)):
            try:
                builtins._ = renpy.translations.translate_string
            except Exception:
                builtins._ = lambda s: s

    restaurar_funcao_traducao()

    def tocar_sfx_resposta(acertou):
        som = "audio/Acerto.ogg" if acertou else "audio/Erro.ogg"
        renpy.play(som, channel="sound")

    # Formato compacto por nivel:
    # chave = id da questao
    # valor = (titulo, enunciado, [opcoes], indice_correta_ou_None, resolucao)
    BANCO_POR_NIVEL = {
        0: {
            "F0-Q01": (
                "Prova Inicial — Questão 1 (Na cola)",
                "[[Cola de Lúcios: Resposta B] Quantas senhas de 2 algarismos distintos podem ser formadas usando apenas os dígitos 1, 2 e 3?",
                ["3", "6", "9", "12"],
                1,
                "3 × 2 = 6 senhas."
            ),
            "F0-Q02": (
                "Prova Inicial — Questão 2 (Na cola)",
                "[[Cola de Lúcios: Resposta C] De quantas maneiras diferentes 4 alunos podem formar uma fila indiana?",
                ["4", "16", "24", "12"],
                2,
                "4! = 24 maneiras."
            ),
            "F0-Q03": (
                "Prova Inicial — Questão 3 (Fora da cola)",
                "Determine o número de partições não-abelianas de um hipercubo n-dimensional em espaços de Banach não-separáveis quando n = 7.",
                ["42", "1024", "720", "0"],
                None,
                "Não havia resposta na cola. O jogo real começa agora."
            ),
        },
        1: {
            "F1-Q01": ("Lanche da cantina", "A cantina da Torre oferece 3 tipos de lanche e 2 tipos de bebida. Se Dante escolher exatamente um lanche e uma bebida, quantos pedidos diferentes poderá montar?", ["5", "8", "6", "9"], 2, "3 × 2 = 6 pedidos diferentes."),
            "F1-Q02": ("Uniformes esquecidos", "Dante encontra 4 camisetas diferentes e 3 calças diferentes no armário da escola. Quantos conjuntos, formados por uma camiseta e uma calça, ele poderá montar?", ["7", "10", "24", "12"], 3, "4 × 3 = 12 conjuntos."),
            "F1-Q03": ("A brincadeira do diretor", "Em um desafio do diretor, cada resposta consiste na escolha de 1 objeto entre 5, 1 personagem entre 6 e 1 sala entre 9. Se 280 estudantes participam do desafio, quantos estudantes há a mais do que o total de respostas possíveis?", ["10", "20", "30", "270"], 0, "5 × 6 × 9 = 270; 280 − 270 = 10."),
            "F1-Q04": ("Duas tintas do laboratório", "Dante dispõe de 12 cores diferentes de tinta e deve escolher exatamente 2 para pintar um símbolo. Como a ordem da escolha não importa, de quantas maneiras ele poderá selecionar as cores?", ["24", "66", "132", "144"], 1, "C(12,2) = (12 × 11)/2 = 66 escolhas."),
            "F1-Q05": ("Duelos no pátio", "Oito estudantes participam de um torneio no pátio. Cada dupla de estudantes se enfrenta uma única vez. Quantas partidas serão realizadas?", ["16", "32", "28", "56"], 2, "C(8,2) = (8 × 7)/2 = 28 partidas."),
            "F1-Q06": ("As três lâmpadas", "Três lâmpadas funcionam independentemente e cada uma pode estar acesa ou apagada. Quantas configurações possíveis deixam pelo menos uma lâmpada acesa?", ["3", "6", "8", "7"], 3, "2³ − 1 = 8 − 1 = 7."),
            "F1-Q07": ("Os três livros da punição", "Sobre a mesa da professora há 3 livros diferentes: um vermelho, um azul e um preto. Dante deve organizá-los lado a lado, utilizando cada livro uma única vez. Quantas ordens diferentes são possíveis?", ["6", "3", "9", "12"], 0, "3! = 6 ordens."),
            "F1-Q08": ("Vigia e mensageiro", "Quatro estudantes diferentes aguardam na Sala da Punição. A professora escolherá um para ser vigia e outro para ser mensageiro. Um mesmo estudante não pode exercer as duas funções. De quantas maneiras as funções poderão ser distribuídas?", ["6", "8", "12", "16"], 2, "A(4,2) = 4 × 3 = 12 maneiras."),
            "F1-Q09": ("As portas do corredor", "Dante encontra 3 portas diferentes à esquerda do corredor e 4 portas diferentes à direita. Ele deve escolher exatamente uma porta para tentar sair. Quantas opções de porta possui?", ["3", "4", "12", "7"], 3, "3 + 4 = 7 portas."),
            "F1-Q10": ("A engrenagem proibida", "Para ativar um mecanismo, Dante deve escolher uma das duas alavancas, Sol ou Lua, e um dos três cristais, vermelho, azul ou verde. A única combinação proibida é a alavanca Sol com o cristal vermelho. Quantos pares de alavanca e cristal são permitidos?", ["4", "5", "6", "9"], 1, "2 × 3 − 1 = 5 pares válidos."),
            "F1-Q11": ("As letras do espelho", "Três placas formam a palavra OVO: duas possuem a letra O e uma possui a letra V. As placas com a letra O são indistinguíveis. Quantas sequências distintas podem ser formadas utilizando as três placas?", ["2", "6", "3", "9"], 2, "3!/2! = 3 sequências."),
            "F1-Q12": ("O trio da caixa misteriosa", "Quatro estudantes diferentes se oferecem para carregar uma caixa. A professora precisa escolher exatamente 3 deles, sem atribuir funções ou posições. Quantos trios diferentes ela poderá formar?", ["4", "3", "6", "12"], 0, "C(4,3) = 4 trios."),
            "F1-Q13": ("O painel das duas runas", "Um painel possui duas posições, identificadas como primeira e segunda. Em cada uma, Dante pode colocar uma runa do tipo Sol, Lua ou Estrela. Os tipos podem se repetir, e a ordem das runas importa. Quantos códigos diferentes de duas runas são possíveis?", ["3", "6", "12", "9"], 3, "3 × 3 = 9 códigos."),
            "F1-Q14": ("O retrato no centro", "A professora possui três retratos diferentes: Dante, Lúcio e o professor Math. Ela quer organizá-los em fila, mas o retrato do professor Math deve ocupar a posição central. De quantas maneiras os três retratos podem ser organizados?", ["1", "2", "3", "6"], 1, "2! = 2 ordens."),
            "F1-Q15": ("Os números do cadeado", "O cadeado da primeira sala utiliza números de exatamente dois algarismos, escolhidos entre 1, 2, 3 e 4. Os algarismos devem ser diferentes, e o último precisa ser par. Quantos números atendem a essas condições?", ["4", "8", "6", "12"], 2, "2 × 3 = 6 números."),
        },
        2: {
            "F2-Q01": ("Anagramas de ABRIL", "Uma inscrição apresenta as letras da palavra ABRIL. Quantos anagramas distintos podem ser formados utilizando as cinco letras exatamente uma vez cada, mesmo que não formem palavras existentes?", ["20", "60", "240", "120"], 3, "5! = 120 anagramas."),
            "F2-Q02": ("Trio de monitores", "Cinco estudantes se oferecem para acompanhar Dante. A professora escolherá exatamente 3 deles, sem distinguir posições ou funções. Quantos grupos diferentes poderão ser formados?", ["10", "15", "20", "60"], 0, "C(5,3) = 10 grupos."),
            "F2-Q03": ("Três livros escolhidos entre cinco", "Há 5 livros diferentes sobre a mesa. Dante deve escolher exatamente 3 deles e organizá-los em fila, da esquerda para a direita. Quantas sequências diferentes são possíveis?", ["10", "60", "15", "125"], 1, "A(5,3) = 5 × 4 × 3 = 60 sequências."),
            "F2-Q04": ("A palavra BANANA", "O minotauro apresenta as seis letras da palavra BANANA. Quantos anagramas distintos podem ser formados utilizando todas as letras, independentemente de formarem palavras existentes?", ["30", "120", "60", "720"], 2, "6!/(3! × 2!) = 60 anagramas."),
            "F2-Q05": ("Três amigos no veículo", "Três amigos diferentes precisam ocupar exatamente 3 dos 5 assentos identificados de um veículo. O assento do motorista deve ser ocupado por um deles, e qualquer um dos três pode dirigir. Quantas disposições diferentes são possíveis?", ["12", "24", "60", "36"], 3, "3 × 4 × 3 = 36 disposições."),
            "F2-Q06": ("A prova do professor Math", "O professor Math deseja montar uma avaliação com 2 questões de Matemática, escolhidas entre 3 disponíveis, e 6 questões de Física, escolhidas entre 8 disponíveis. A ordem das questões não altera a avaliação. Quantas avaliações diferentes ele poderá montar?", ["84", "31", "56", "168"], 0, "C(3,2) × C(8,6) = 3 × 28 = 84 avaliações."),
            "F2-Q07": ("Código de identificação", "Um crachá recebe um código formado por exatamente 2 letras maiúsculas diferentes, seguidas de 3 algarismos diferentes. Considerando 26 letras e 10 algarismos possíveis, quantos códigos podem ser formados?", ["676000", "468000", "520000", "456000"], 1, "26 × 25 × 10 × 9 × 8 = 468000 códigos."),
            "F2-Q08": ("Dois modelos de placas", "Um sistema de placas utiliza 3 letras seguidas de 4 algarismos; outro utiliza 4 letras seguidas de 3 algarismos. Em ambos, as posições são fixas e a repetição de caracteres é permitida. Considerando 26 letras e 10 algarismos, quantas vezes a capacidade do segundo sistema é maior que a do primeiro?", ["2 vezes", "2,8 vezes", "2,6 vezes", "3 vezes"], 2, "(26⁴ × 10³)/(26³ × 10⁴) = 26/10 = 2,6 vezes."),
            "F2-Q09": ("Comissão de quatro", "Nove estudantes estão disponíveis para formar uma comissão de exatamente 4 integrantes. Como não existem cargos distintos, a ordem dos escolhidos não importa. Quantas comissões diferentes podem ser formadas?", ["36", "84", "3024", "126"], 3, "C(9,4) = 126 comissões."),
            "F2-Q10": ("Os retratos nas extremidades", "O professor da Sala do Aprendizado possui 6 retratos diferentes, incluindo os de Dante e Lúcio. Ele deseja organizá-los lado a lado em uma estante. Os retratos de Dante e Lúcio devem ocupar as duas extremidades, em qualquer ordem. Quantas organizações diferentes são possíveis?", ["24", "48", "60", "120"], 1, "2! × 4! = 48 organizações."),
            "F2-Q11": ("As duas rotas da Torre", "Dante deve escolher exatamente uma porta para sair da sala. Há 3 portas de madeira, cada uma podendo ser aberta com qualquer uma de 2 chaves diferentes, e 2 portas de ferro, cada uma podendo ser aberta com qualquer um de 4 símbolos diferentes. Em cada tentativa, ele escolhe uma porta e um meio válido de abri-la. Quantos pares de porta e meio de abertura são possíveis?", ["12", "14", "20", "24"], 1, "3 × 2 + 2 × 4 = 14 possibilidades."),
            "F2-Q12": ("As equipes sem nome", "Seis estudantes diferentes devem ser separados em duas equipes de exatamente 3 integrantes cada. As equipes realizarão a mesma tarefa, não possuem nomes ou funções distintas, e trocar uma equipe pela outra não produz uma nova divisão. De quantas maneiras os estudantes podem ser divididos?", ["20", "15", "10", "6"], 2, "C(6,3)/2 = 10 divisões."),
            "F2-Q13": ("O visor de três algarismos", "Um visor da Sala do Aprendizado exige um número de exatamente 3 algarismos, formado apenas com 0, 1, 2, 3 e 4. Os algarismos podem se repetir, mas o primeiro não pode ser zero. Quantos números diferentes podem ser formados?", ["60", "125", "80", "100"], 3, "4 × 5 × 5 = 100 números."),
            "F2-Q14": ("Os passos até a saída", "Em um piso quadriculado, Dante precisa dar exatamente 4 passos para a direita e 2 passos para cima, em qualquer ordem. Cada sequência diferente de 6 passos corresponde a um caminho distinto. Quantos caminhos são possíveis?", ["15", "20", "24", "30"], 0, "6!/(4! × 2!) = 15 caminhos."),
            "F2-Q15": ("O sino obrigatório", "O minotauro possui 8 sinos diferentes e exige que Dante escolha exatamente 3 para tocar simultaneamente. Um deles, marcado com um olho, deve estar obrigatoriamente entre os escolhidos. Como a ordem dos sinos não importa, quantos trios diferentes podem ser formados?", ["28", "56", "21", "35"], 2, "C(7,2) = 21 trios."),
        },
        3: {
            "F3-Q01": ("Comitê misto", "Para investigar a Sala dos Espelhos, há um grupo formado por 6 mulheres e 4 homens. Um comitê será composto por exatamente 2 mulheres e 1 homem, sem cargos distintos. De quantas maneiras o comitê poderá ser escolhido?", ["60", "24", "90", "120"], 0, "C(6,2) × 4 = 15 × 4 = 60 comitês."),
            "F3-Q02": ("Dupla sem dois canhotos", "Dez jogadores diferentes, sendo 4 canhotos e 6 destros, estão disponíveis. Quantas duplas podem ser formadas se não é permitido escolher dois canhotos juntos?", ["36", "39", "40", "45"], 1, "C(10,2) − C(4,2) = 45 − 6 = 39 duplas."),
            "F3-Q03": ("Apartamentos no mesmo andar", "Um prédio possui 9 andares, cada um com 6 apartamentos distintos que atendem a determinada exigência de iluminação. Dante precisa escolher exatamente 2 desses apartamentos situados no mesmo andar. Quantas escolhas diferentes são possíveis?", ["15", "108", "135", "270"], 2, "9 × C(6,2) = 9 × 15 = 135 escolhas."),
            "F3-Q04": ("Sobremesa sem erro", "Após o almoço, há 5 frutas diferentes, 3 pirulitos diferentes e 2 bolos de sabores distintos. Dante escolherá exatamente 2 itens diferentes, sem importar a ordem. Ele não pode escolher dois pirulitos nem um pirulito junto com um bolo. Quantos pares são permitidos?", ["30", "39", "45", "36"], 3, "C(7,2) + 3 × 5 = 21 + 15 = 36 pares."),
            "F3-Q05": ("Equipe por funções", "Uma equipe será formada por 2 guardas escolhidos entre 5 candidatos, 2 pesquisadores escolhidos entre 4 e 1 guia escolhido entre 3. As funções são diferentes, mas não há hierarquia entre integrantes da mesma função. Quantas equipes podem ser formadas?", ["180", "120", "240", "360"], 0, "C(5,2) × C(4,2) × C(3,1) = 10 × 6 × 3 = 180 equipes."),
            "F3-Q06": ("Senha ímpar de quatro dígitos", "Uma senha deve conter exatamente 4 algarismos distintos, incluindo obrigatoriamente 4, 6 e 8. Além disso, o número formado deve ser ímpar. Quantas senhas diferentes podem ser criadas?", ["18", "30", "24", "36"], 1, "5 × 3! = 5 × 6 = 30 senhas."),
            "F3-Q07": ("Cores do carro de fuga", "Uma montadora oferece 7 modelos de veículo, 2 tipos de motor e 3 opcionais independentes, cada um podendo ser incluído ou não. Qual é o número mínimo de cores necessário para oferecer mais de 1.000 configurações diferentes?", ["8", "10", "9", "18"], 2, "7 × 2 × 8 = 112 por cor; com 9 cores são 1008 (> 1000)."),
            "F3-Q08": ("Formato de senha aceitável", "Uma empresa precisa escolher um formato que permita mais de 1.000.000 e, no máximo, 2.000.000 de senhas. Cada letra maiúscula (L) tem 26 possibilidades, e cada algarismo (D) tem 10 possibilidades, com repetição permitida. Qual dos formatos atende ao requisito? I = LDDDDD; II = DDDDDD; III = LLDDDD; IV = DDDDD; V = LLLDD.", ["I", "II", "III", "V"], 3, "Formato V: 26³ × 10² = 1.757.600."),
            "F3-Q09": ("Tecidos e pedras do figurino", "Para montar um figurino, devem ser escolhidos exatamente 2 dos 6 tecidos disponíveis e 5 das 15 pedras ornamentais distintas. A ordem das escolhas não importa. Quantas seleções diferentes de materiais são possíveis?", ["45045", "3003", "18018", "90090"], 0, "C(6,2) × C(15,5) = 15 × 3003 = 45045 seleções."),
            "F3-Q10": ("Fila dos culpados", "Cinco estudantes diferentes devem ficar em fila para uma fotografia. Dois deles, identificados como A e B, não podem ficar lado a lado. Quantas filas diferentes são possíveis?", ["48", "72", "60", "120"], 1, "5! − 4! × 2! = 120 − 48 = 72 filas."),
            "F3-Q11": ("Sete pessoas, nove assentos", "Dante deve acomodar 7 pessoas diferentes em 9 assentos numerados e disponíveis. Cada pessoa ocupará exatamente um assento, e 2 assentos permanecerão vazios. Quantas acomodações diferentes são possíveis?", ["36", "362880", "181440", "5040"], 2, "A(9,7) = 9!/2! = 181440 acomodações."),
            "F3-Q12": ("Triângulos na lousa", "Há 12 pontos distintos: 4 sobre uma reta, 4 sobre outra, 2 sobre uma terceira e 2 sobre uma quarta. Além dos grupos de pontos que estão na mesma reta indicada, não há outros trios colineares. Quantos triângulos podem ser formados com vértices nesses pontos?", ["204", "216", "220", "212"], 3, "C(12,3) − 2 × C(4,3) = 220 − 8 = 212 triângulos."),
            "F3-Q13": ("Teclado de cinco teclas", "Um teclado permite digitar os algarismos 0, 1, 2, 5 e 7. Nas teclas 2, 5 e 7 também estão disponíveis, respectivamente, as letras ABC, JKL e PQRS. Uma senha deve conter 2 algarismos distintos seguidos de 3 letras distintas, escolhidos entre os caracteres disponíveis. Quantas senhas são possíveis?", ["14400", "3600", "7200", "18000"], 0, "(5 × 4) × (10 × 9 × 8) = 20 × 720 = 14400 senhas."),
            "F3-Q14": ("REFLORESTAMENTO", "Quantos anagramas distintos da palavra REFLORESTAMENTO, utilizando todas as letras, começam exatamente com a sequência FLORES?", ["45360", "90720", "181440", "362880"], 1, "9!/(2! × 2!) = 90720 anagramas."),
            "F3-Q15": ("Vogais e consoantes alternadas", "Desconsiderando os espaços, quantos anagramas distintos de I AM POTTER apresentam vogais e consoantes rigorosamente alternadas?", ["720", "2880", "1440", "5760"], 2, "(5!/2!) × 4! = 60 × 24 = 1440."),
        },
        4: {
            "F4-Q01": ("LEGALLE unido", "Quantos anagramas distintos da palavra LEGALLE podem ser formados de modo que suas 4 consoantes fiquem juntas, formando um único bloco?", ["24", "48", "72", "144"], 1, "(4!/3!) × (4!/2!) = 4 × 12 = 48 anagramas."),
            "F4-Q02": ("Diretoria sem casais repetidos", "Dez casais diferentes participam de um conselho. É necessário escolher um presidente, um secretário e um tesoureiro, sem permitir que duas pessoas do mesmo casal ocupem cargos. Quantas diretorias diferentes podem ser formadas?", ["720", "5040", "5760", "6840"], 2, "20 × 18 × 16 = 5760 diretorias."),
            "F4-Q03": ("Estandes da exposição", "Dois estandes distintos devem receber, cada um, 1 carro compacto e 1 caminhonete. Há 4 compactos diferentes e 6 caminhonetes diferentes, e nenhum veículo pode ser usado mais de uma vez. A posição dos veículos dentro de cada estande não importa. Quantas distribuições são possíveis?", ["90", "180", "720", "360"], 3, "4 × 6 × 3 × 5 = 360 distribuições."),
            "F4-Q04": ("Senha de dois tipos de caracteres", "Uma senha possui exatamente 4 caracteres: 2 letras e 2 algarismos, em qualquer ordem. Estão disponíveis 26 letras, cada uma nas versões maiúscula e minúscula, além de 10 algarismos. Os caracteres podem se repetir. Quantas senhas diferentes podem ser formadas?", ["1622400", "270400", "676000", "3244800"], 0, "C(4,2) × 52² × 10² = 6 × 2704 × 100 = 1622400 senhas."),
            "F4-Q05": ("Doze vagões coloridos", "Um trem possui 12 vagões numerados, dispostos em ordem fixa. Exatamente 4 vagões serão pintados de vermelho, 3 de azul, 3 de verde e 2 de amarelo. Quantas colorações distintas são possíveis?", ["138600", "277200", "831600", "479001600"], 1, "12!/(4! × 3! × 3! × 2!) = 277200."),
            "F4-Q06": ("Equipe médica do diretor", "Há 7 cardiologistas e 6 neurologistas, todos diferentes. Uma equipe de 5 profissionais deverá incluir pelo menos 3 cardiologistas. Quantas equipes distintas podem ser formadas?", ["525", "735", "756", "1260"], 2, "C(7,3)C(6,2) + C(7,4)C(6,1) + C(7,5) = 525 + 210 + 21 = 756 equipes."),
            "F4-Q07": ("Caminhos que evitam uma casa", "Em um quadriculado, Dante parte do ponto A = (0, 0) e deseja chegar ao ponto B = (4, 3), movendo-se apenas uma unidade para a direita ou para cima a cada passo. O ponto C = (2, 2) é proibido. Quantos caminhos distintos de A até B não passam por C?", ["12", "18", "35", "17"], 3, "C(7,3) − C(4,2) × C(3,1) = 35 − 18 = 17 caminhos."),
            "F4-Q08": ("Quatro duplas sem canhotos juntos", "Oito pessoas diferentes, incluindo 2 canhotas, serão divididas em 4 duplas sem identificação ou ordem. As duas pessoas canhotas não podem ficar na mesma dupla. Quantas divisões diferentes são possíveis?", ["90", "75", "105", "120"], 0, "105 − 15 = 90 divisões."),
            "F4-Q09": ("Separados na fila", "Seis pessoas diferentes devem ficar em fila. Romeu e Julieta exigem que haja pelo menos 2 pessoas entre eles. Quantas filas diferentes atendem a essa condição?", ["144", "288", "240", "432"], 1, "12 × 4! = 12 × 24 = 288 filas."),
            "F4-Q10": ("A posição de 75913", "Todos os números de 5 algarismos formados com 1, 3, 5, 7 e 9, sem repetição, são listados em ordem crescente. Qual é a posição do número 75913 nessa lista?", ["88", "90", "89", "97"], 2, "72 + 12 + 4 = 88 anteriores; 89ª posição."),
            "F4-Q11": ("Relógio refletido no vidro", "Um relógio digital no formato HH:MM, de 24 horas, utiliza algarismos de sete segmentos. Ao refletir os algarismos verticalmente sobre uma mesa de vidro, 0, 1, 3 e 8 permanecem iguais; 2 torna-se 5; 5 torna-se 2; e os demais deixam de representar algarismos. A reflexão não altera a ordem das posições. Entre 00:00 e 23:59, quantos horários produzem outro horário válido no reflexo?", ["180", "540", "720", "360"], 3, "12 × 30 = 360 horários."),
            "F4-Q12": ("Sete projetos, três departamentos", "Sete projetos distintos devem ser distribuídos entre 3 departamentos identificados como A, B e C. O departamento A receberá 3 projetos; B receberá 2; e C receberá os outros 2. Cada projeto será atribuído a um único departamento. Quantas distribuições diferentes são possíveis?", ["210", "105", "420", "1260"], 0, "C(7,3) × C(4,2) = 35 × 6 = 210 distribuições."),
            "F4-Q13": ("Os seis assentos do Conselho", "No anfiteatro da Sala da Vaidade, 6 pessoas diferentes ocuparão 6 cadeiras igualmente espaçadas ao redor de uma mesa circular. Dante deve ficar exatamente em frente ao mestre de cerimônias, e Lúcio e Vera não podem ocupar cadeiras vizinhas. Quantas disposições diferentes são possíveis? Considere iguais as disposições que diferem apenas por rotação da mesa, mas diferentes as disposições espelhadas.", ["16", "12", "24", "48"], 0, "4 × 2 × 2 = 16 disposições."),
            "F4-Q14": ("As máscaras dos três bustos", "Na Sala da Vaidade, há 3 bustos identificados pelas letras A, B e C, além de 5 máscaras diferentes. Cada máscara deve ser colocada em exatamente um dos bustos. Um busto pode receber várias máscaras, e a ordem delas não importa. Todos os bustos devem receber pelo menos uma máscara, e a máscara com chifres não pode ficar no busto A. De quantas maneiras as máscaras podem ser distribuídas?", ["90", "100", "125", "150"], 1, "2 × (81 − 16 − 16 + 1) = 100 distribuições."),
            "F4-Q15": ("As joias dos quatro pedestais", "Para abrir uma passagem na Sala da Vaidade, Dante encontra 5 rubis diferentes e 4 safiras diferentes. Ele deve escolher exatamente 2 rubis e 2 safiras e colocar uma joia em cada um dos 4 pedestais numerados de 1 a 4. As joias dos pedestais 1 e 4 não podem ser ambas rubis. Quantas escolhas e distribuições diferentes satisfazem essas condições?", ["960", "1080", "1200", "1440"], 2, "60 × (24 − 4) = 1200."),
        },
        5: {
            "F5-Q01": ("Sequência de cobradores", "Uma equipe possui 11 jogadores: 1 atacante principal, 1 goleiro, 3 zagueiros e 6 outros jogadores. É preciso definir a ordem dos 5 primeiros cobradores de pênaltis. O atacante principal cobrará primeiro, o goleiro deve estar entre os cinco, e nenhum zagueiro pode cobrar. Quantas sequências são possíveis?", ["120", "360", "480", "720"], 2, "4 × (6 × 5 × 4) = 480 sequências."),
            "F5-Q02": ("Medalhas de duas equipes", "Em uma competição, há 10 nadadores diferentes: 4 de uma equipe e 6 de outra. Serão distribuídas 4 medalhas distintas a 4 nadadores diferentes. Pelo menos um medalhista deve pertencer à equipe de 4 integrantes. Quantas distribuições são possíveis?", ["4320", "5040", "5400", "4680"], 3, "A(10,4) − A(6,4) = 5040 − 360 = 4680 distribuições."),
            "F5-Q03": ("Soma ímpar de três números", "São escolhidos exatamente 3 números distintos do conjunto {{1, 2, 3, ..., 21}}, sem importar a ordem. Quantos trios possuem soma ímpar?", ["660", "495", "630", "770"], 0, "C(11,3) + 11 × C(10,2) = 165 + 495 = 660 trios."),
            "F5-Q04": ("Oito sessões de filmes", "Um cinema dispõe de 8 filmes de ação, 5 de comédia e 3 de drama, todos diferentes. Dante organizará 8 sessões, cada uma com 1 filme de ação e mais 1 filme. Nas 5 primeiras sessões, o segundo filme será uma comédia; nas 3 últimas, será um drama. Todos os filmes serão exibidos exatamente uma vez. Quantas programações diferentes são possíveis?", ["4838400", "29030400", "9676800", "58060800"], 1, "8! × 5! × 3! = 29030400 programações."),
            "F5-Q05": ("Presentes com uma condição", "Há 8 presentes distintos, incluindo uma bicicleta e um celular, para distribuir entre 3 crianças diferentes. A mais velha receberá 3 presentes, incluindo exatamente um dos dois presentes especiais (bicicleta ou celular); a mais nova receberá 3 presentes; e a criança do meio receberá os 2 restantes. Quantas distribuições são possíveis?", ["200", "360", "300", "560"], 2, "2 × C(6,2) × C(5,3) = 2 × 15 × 10 = 300 distribuições."),
            "F5-Q06": ("Notas do desfile", "Cinco escolas disputam um desfile. Suas pontuações parciais são I = 55, II = 66, III = 50, IV = 68 e V = 54. Cada escola ainda receberá uma nota inteira de 6 a 10. Vence a escola com a maior pontuação final; em caso de empate entre II e IV, a escola II leva vantagem. As outras três escolas não conseguem superar II ou IV, independentemente da nota recebida. Quantas distribuições das cinco notas tornam a escola II campeã?", ["625", "1250", "3125", "750"], 3, "6 × 5³ = 750 distribuições."),
            "F5-Q07": ("Senha de blocos contíguos", "Uma senha de 7 caracteres é formada por 3 blocos: 2 letras distintas escolhidas entre A, B, C, D e E; 2 símbolos distintos escolhidos entre 4 símbolos disponíveis; e 3 algarismos escolhidos entre 1 e 5, com repetição permitida. Os caracteres de cada grupo devem ficar juntos, mas os 3 blocos podem aparecer em qualquer ordem. Quantas senhas distintas podem ser formadas?", ["180000", "30000", "60000", "360000"], 0, "3! × 20 × 12 × 125 = 180000 senhas."),
            "F5-Q08": ("Três sílabas distintas", "Um gerador produz sílabas formadas por uma consoante seguida de uma vogal. Há 17 consoantes e 5 vogais disponíveis, e as letras podem reaparecer em sílabas diferentes. Uma senha terá exatamente 3 sílabas ordenadas, todas diferentes entre si. Quantas senhas podem ser formadas?", ["614125", "592620", "578000", "606900"], 1, "85 × 84 × 83 = 592620 senhas."),
            "F5-Q09": ("Dez estátuas, quatro cores", "O diretor deseja pintar 10 estatuetas indistinguíveis utilizando 4 cores diferentes, cada uma empregada pelo menos uma vez. Só importa a quantidade de estatuetas de cada cor, e não a posição delas. Quantas distribuições diferentes das quantidades são possíveis?", ["35", "120", "84", "210"], 2, "C(9,3) = 84 distribuições."),
            "F5-Q10": ("Os envelopes da sentença", "No gabinete do diretor, há 7 envelopes diferentes, cada um com o nome de um estudante, e 7 gavetas numeradas, cada uma atribuída a um desses estudantes. Dante deve colocar exatamente um envelope em cada gaveta. Exatamente 2 envelopes devem ficar nas gavetas correspondentes a seus nomes, e os outros 5 devem ficar em gavetas incorretas. De quantas maneiras isso pode ser feito?", ["924", "840", "1050", "720"], 0, "C(7,2) × D(5) = 21 × 44 = 924 distribuições."),
            "F5-Q11": ("A estante dos grimórios", "Na biblioteca proibida, Dante encontra 5 grimórios diferentes e 3 diários diferentes. Ele deve organizar os 8 livros em uma única prateleira, utilizando todos. O primeiro e o último livro devem ser grimórios, e nenhum par de diários pode ficar lado a lado. Quantas ordens distintas atendem a essas condições?", ["2400", "2880", "4320", "1440"], 1, "5! × C(4,3) × 3! = 120 × 4 × 6 = 2880 ordens."),
            "F5-Q12": ("Os relicários gêmeos", "O diretor guarda 10 relicários diferentes, organizados em 5 pares identificados. Cada relicário pertence a exatamente um par. Dante deve escolher 4 relicários de modo que exatamente um dos pares fique completo; os outros 2 relicários devem ser escolhidos em dois pares diferentes e incompletos. Depois, ele colocará os 4 relicários em 4 nichos numerados, um em cada nicho. Os relicários do par completo não podem ocupar nichos vizinhos. Quantas escolhas e distribuições diferentes são possíveis?", ["960", "1200", "1680", "1440"], 3, "120 × 12 = 1440."),
            "F5-Q13": ("Os dez selos da coroa", "A coroa do diretor possui 10 selos numerados de 1 a 10, dispostos em círculo. Dante deve ativar exatamente 4 selos, sem ativar dois selos vizinhos; os selos 10 e 1 também são vizinhos. A numeração é fixa: escolhas obtidas por rotação contam como diferentes quando ativam conjuntos de números distintos. Quantos conjuntos de 4 selos podem ser ativados?", ["25", "30", "35", "20"], 0, "C(6,4) + C(5,3) = 15 + 10 = 25 conjuntos."),
            "F5-Q14": ("A fila do último julgamento", "O diretor organiza 8 estudantes diferentes, identificados pelas letras A, B, C, D, E, F, G e H, em uma fila. A deve aparecer antes de B; C deve aparecer antes de D; e E não pode ocupar a primeira nem a última posição. A e B não precisam estar lado a lado, assim como C e D. Quantas filas atendem às três condições?", ["10080", "7560", "5040", "15120"], 1, "(8! − 2 × 7!)/4 = 30240/4 = 7560 filas."),
            "F5-Q15": ("O mosaico do diretor", "Na porta final, há uma grade de 3 linhas e 3 colunas, com 9 posições distintas. Dante possui 3 símbolos de sol diferentes entre si, 3 símbolos de lua diferentes entre si e 3 símbolos de estrela diferentes entre si. Ele deve colocar exatamente um símbolo em cada posição, usando todos. Em cada linha e em cada coluna deve aparecer exatamente um símbolo de cada tipo. Quantas configurações diferentes são possíveis? As posições da grade são fixas; rotações e reflexos não tornam duas configurações equivalentes.", ["1296", "1728", "2592", "5184"], 2, "12 × (3!)³ = 2592 configurações."),
        },
    }

    class BancoCompacto:
        def __init__(self, banco):
            self.banco = banco
            self.usadas = {k: set() for k in banco}
            self.ultima_id = ""

        def resetar(self):
            self.usadas = {k: set() for k in self.banco}
            self.ultima_id = ""

        def montar_questao(self, nivel, qid, embaralhar=True):
            titulo, enunciado, opcoes_orig, idx_correta, resolucao = self.banco[nivel][qid]
            letras = ["A", "B", "C", "D", "E"]
            itens = [(texto, (idx_correta is not None and i == idx_correta)) for i, texto in enumerate(opcoes_orig)]

            if embaralhar and idx_correta is not None and len(itens) > 1:
                random.shuffle(itens)

            menu_opcoes = [("{}) {}".format(letras[i], texto), acertou) for i, (texto, acertou) in enumerate(itens)]
            return titulo, enunciado, menu_opcoes, resolucao

        def sortear(self, nivel, embaralhar=True, apenas_correta=False, qid_fixo=None):
            if qid_fixo:
                titulo, enunciado, menu_opcoes, resolucao = self.montar_questao(nivel, qid_fixo, embaralhar=embaralhar)
                if apenas_correta:
                    menu_opcoes = [(r, ok) for r, ok in menu_opcoes if ok]
                return titulo, enunciado, menu_opcoes, resolucao

            pool_nivel = self.banco.get(nivel, {})
            usadas_nivel = self.usadas.setdefault(nivel, set())
            livres = [qid for qid in pool_nivel if qid not in usadas_nivel and qid != self.ultima_id]

            if not livres:
                usadas_nivel.clear()
                livres = [qid for qid in pool_nivel if qid != self.ultima_id] or list(pool_nivel.keys())

            escolhido = random.choice(livres)
            usadas_nivel.add(escolhido)
            self.ultima_id = escolhido
            return self.montar_questao(nivel, escolhido, embaralhar=embaralhar)

    banco_quiz = BancoCompacto(BANCO_POR_NIVEL)

    def perguntar_compacta(nivel, embaralhar=True, apenas_correta=False, qid_fixo=None):
        titulo, enunciado, menu_opcoes, resolucao = banco_quiz.sortear(
            nivel,
            embaralhar=embaralhar,
            apenas_correta=apenas_correta,
            qid_fixo=qid_fixo
        )
        acertou = renpy.call_screen(
            "tela_questao",
            titulo_q=titulo,
            enunciado_q=enunciado,
            opcoes_menu=menu_opcoes
        )
        tocar_sfx_resposta(bool(acertou))
        return acertou, resolucao

# ------------------------------------------------------------------------------
# TELA DE PERGUNTA + ALTERNATIVAS SIMULTANEAS (1920x1080)
# ------------------------------------------------------------------------------
screen tela_questao(titulo_q, enunciado_q, opcoes_menu):
    modal True
    zorder 100

    add Solid("#09070acc")

    frame:
        xalign 0.5
        yalign 0.07
        xmaximum 1660
        xminimum 1200
        padding (44, 34)
        background Frame(Solid("#1b1116ee"), 0, 0)

        vbox:
            spacing 20
            text titulo_q:
                substitute False
                size 36
                bold True
                color "#ff4d6d"

            text enunciado_q:
                substitute False
                size 32
                color "#f5f0f2"
                line_spacing 8

    vbox:
        xalign 0.5
        yalign 0.88
        spacing 16

        for rotulo, acertou in opcoes_menu:
            textbutton rotulo:
                substitute False
                xminimum 1200
                xmaximum 1600
                padding (34, 20)
                background Solid("#24151cee")
                hover_background Solid("#6e1627ff")
                text_size 30
                text_color "#efe6ea"
                text_hover_color "#ffd166"
                action Return(acertou)

# ------------------------------------------------------------------------------
# DEFINICAO DE PERSONAGENS, SPRITES (600x600) E CENARIOS (1920x1080)
# ------------------------------------------------------------------------------
define D  = Character("Dante", color="#ff4d6d")
define L  = Character("Lúcios", color="#ff2a2a")
define Pf = Character("Prof. Math", color="#c77dff")
define Bf = Character("Bafomath", color="#ff595e")
define Li = Character("Lilim", color="#ff3385")
define C  = Character("Cosmos", color="#99ccff")
define T  = Character("Themis", color="#e6e6e6")
define narrator = Character(None)

image dante neutro = "images/personagens/dante_neutro.png"
image dante apreensivo = "images/personagens/dante_apreensivo.png"
image dante assustado = "images/personagens/dante_assustado.png"

image lucios confiante = "images/personagens/lucios_confiante.png"
image lucios serio = "images/personagens/lucios_serio.png"
image lucios bravo = "images/personagens/lucios_bravo.png"

image prof_math neutro = "images/personagens/prof_math_neutro.png"
image prof_math sorrindo = "images/personagens/prof_math_sorrindo.png"
image prof_math divertido = "images/personagens/prof_math_divertido.png"

image lilim neutra = "images/personagens/lilim_neutra.png"
image lilim rindo = "images/personagens/lilim_rindo.png"
image lilim brava = "images/personagens/lilim_brava.png"

image cosmos neutro = "images/personagens/cosmos_neutro.png"
image themis neutro = "images/personagens/themis_neutro.png"
image bafomath neutro = "images/personagens/bafomath_neutro.png"

image banheiro_escola = "images/cenarios/banheiro_escola.webp"
image sala_prova = "images/cenarios/sala_prova.webp"
image torre_exterior = "images/cenarios/torre_exterior.webp"
image interior_torre = "images/cenarios/interior_torre.webp"
image sala_lilim = "images/cenarios/sala_lilim.webp"
image patio_escola = "images/cenarios/patio_escola.webp"
image patio_torre = "images/cenarios/patio_torre.webp"
image escuridao = "images/cenarios/escuridao.webp"
image sala_cosmos = "images/cenarios/sala_cosmos.webp"
image sala_themis = "images/cenarios/sala_themis.webp"
image sala_lucios = "images/cenarios/sala_lucios.webp"
image sala_bafomath = "images/cenarios/sala_bafomath.webp"
image sala_bafomath_portal = "images/cenarios/sala_bafomath_portal.webp"
image portao_saida = "images/cenarios/portao_saida.webp"
image tela_vitoria = "images/cenarios/tela_vitoria.webp"
image tela_derrota = "images/cenarios/tela_derrota.webp"

# ==============================================================================
# ATALHO DE TESTE PARA VER TODOS OS FINAIS RAPIDAMENTE
# ==============================================================================
label teste_finais:
    $ banco_quiz.resetar()
    play music "audio/Tela inicial.ogg" fadein 0.5 loop

    menu:
        "Teste - Ir para o jogo normal (start)":
            jump inicio_jogo_normal
        "Teste - Final — Você reprovou (recusar cola)":
            jump recusar_cola
        "Teste - Final derrota — 1º andar (Lilim / Desejo)":
            play music "audio/Derrota.ogg" fadein 0.5 loop
            scene sala_lilim with fade
            show lilim brava at pos_solo
            Li "Terceiro erro. Agora o teu desejo virou o meu banquete."
            scene escuridao with fade
            scene tela_derrota with fade
            "Devorado pelo desejo — 1º andar."
            return
        "Teste - Final derrota — 2º andar (Cosmos / Preguiça)":
            play music "audio/Derrota.ogg" fadein 0.5 loop
            scene sala_cosmos with fade
            show cosmos neutro at pos_solo
            C "Terceiro erro. Você entregou os pontos antes da hora."
            scene escuridao with fade
            scene tela_derrota with fade
            "Paralisado pela preguiça — 2º andar."
            return
        "Teste - Final derrota — 3º andar (Themis / Culpa)":
            play music "audio/Derrota.ogg" fadein 0.5 loop
            scene sala_themis with fade
            show themis neutro at pos_solo
            T "Terceiro erro. Você afundou sob o peso da minha culpa."
            scene escuridao with fade
            scene tela_derrota with fade
            "Esmagado pela culpa — 3º andar."
            return
        "Teste - Final derrota — 4º andar (Lúcios / Orgulho)":
            play music "audio/Derrota.ogg" fadein 0.5 loop
            scene sala_lucios with fade
            show lucios bravo at pos_solo
            L "Terceiro erro. O teu próprio ego te enterrou aqui."
            scene escuridao with fade
            scene tela_derrota with fade
            "Quebrado pelo orgulho — 4º andar."
            return
        "Teste - Final ruim — Fugir sem nada":
            jump desafio_recusado
        "Teste - Escolher final após vencer o desafio (nível 5)":
            jump escolher_final_pos_desafio
        "Teste - Final — Virar o novo Prof. Demônio (no trono)":
            jump final_prof_demonio
        "Teste - Final — Cartão sem limites pago pelo Bafomath":
            jump final_cartao_bafomath

# ==============================================================================
# INICIO DO JOGO (JOGO INTEIRO SEM PULAR NADA)
# ==============================================================================
label start:
    if MODO_TESTE_FINAIS:
        jump teste_finais

label inicio_jogo_normal:
    $ banco_quiz.resetar()
    play music "audio/Tela inicial.ogg" fadein 0.8 loop

    scene banheiro_escola with dissolve
    show lucios confiante at pos_dir
    show dante apreensivo at pos_esq

    D "Não estudei porra nenhuma. Se eu rodar nessa prova, tô fodido."
    L "Relaxa. Tenho o gabarito na mão. Só que o preço não é de graça."
    show dante neutro at pos_esq
    D "Que preço?"
    show lucios serio at pos_dir
    L "Você engole o orgulho e entra no jogo. Ou fica aí chafurdando na merda sozinho."
    L "Vai querer?"

    menu:
        "Recusar. Prefiro afundar limpo.":
            jump recusar_cola
        "Aceitar. Quero o atalho.":
            jump aceitar_cola

label recusar_cola:
    play music "audio/Derrota.ogg" fadein 0.5 loop
    show lucios serio at pos_dir
    L "Patético. Boa sorte queimando na recuperação."
    scene sala_prova with dissolve
    "A folha branca pesa mais que a prova inteira."
    scene patio_escola with fade
    $ renpy.pause(1.2)
    scene tela_derrota with fade
    "Você reprovou"
    return

label aceitar_cola:
    show lucios confiante at pos_dir
    L "Sabia que você tinha estômago pra isso. Guarda isso direito."
    "O papel muda de mão. O sinal bate como uma sentença."

    scene sala_prova with dissolve
    "A prova começa. Cada resposta certa é um empréstimo com juros altos."

    $ _ = perguntar_compacta(0, embaralhar=False, apenas_correta=True, qid_fixo="F0-Q01")
    show dante neutro at pos_solo
    D "Primeira no bolso. Fácil demais quando alguém faz o trabalho sujo."

    $ _ = perguntar_compacta(0, embaralhar=False, apenas_correta=True, qid_fixo="F0-Q02")
    D "Segunda garantida. Quase dá pra acreditar que deu certo."

    show dante apreensivo at pos_solo
    D "Espera... cadê a terceira? Não tá no papel."
    D "Merda. A cola acabou antes da hora."

    $ _ = perguntar_compacta(0, embaralhar=False, apenas_correta=False, qid_fixo="F0-Q03")

    show dante apreensivo at pos_solo
    D "Que porra de som é esse? O chão tá cedendo?!"

    stop music fadeout 0.6
    play sound "audio/Entrada.ogg"

    scene torre_exterior with fade
    $ renpy.pause(1.4)
    "A torre surge do nada como um monólito de pedra e fogo, rasgando o céu escuro."
    $ renpy.pause(1.0)

    play music "audio/Pré Torre.ogg" fadein 0.8 loop

    scene interior_torre with dissolve
    $ renpy.pause(1.2)
    "As escadarias sobem em espiral até sumir na névoa vermelha do salão."
    show dante assustado at pos_esq
    show prof_math divertido at pos_dir

    D "Onde é que eu tô?! Que escadarias são essas?!"
    Pf "Bem-vindo ao salão das escadarias da Torre de Hanói, Dante. Você quis o atalho sem pagar o preço."
    show prof_math neutro at pos_dir
    Pf "Cada andar expõe aquilo que te corrói por dentro."
    Pf "Suba. Se falhar, a Torre fica com você."
    hide prof_math
    $ renpy.pause(1.0)
    jump nivel_1

# ==============================================================================
# 1a SALA - LILIM: DESEJO (1 ACERTO | MAXIMO 3 ERROS)
# ==============================================================================
label nivel_1:
    play music "audio/Fase 1.ogg" fadein 0.8 loop
    scene sala_lilim with dissolve
    show lilim neutra at pos_solo
    Li "Olha como você respira quando chega perto... eu sinto o teu desejo daqui."
    Li "Querer tudo na mão, sem suar, sem pedir licença... isso me deixa com fome."
    Li "Acerta 1 e eu te deixo passar. Erra 3 vezes e eu te provo inteiro."

    $ acertos = 0
    $ erros = 0

    while acertos < 1 and erros < 3:
        $ acertou_q, resolucao_q = perguntar_compacta(1, embaralhar=True)
        if acertou_q:
            $ acertos += 1
            show lilim rindo at pos_solo
            Li "Mmm... você tem pegada. Quase dá vontade de te segurar mais um pouco."
        else:
            if resolucao_q:
                "Resolução: [resolucao_q]"
            $ erros += 1
            if erros == 1:
                show lilim brava at pos_solo
                Li "Primeiro erro... tá tremendo por quê? Ainda nem encostei em você."
            elif erros == 2:
                show lilim rindo at pos_solo
                Li "Segundo erro... você fica tão desesperado quando quer demais. Só mais um deslize."
            else:
                show lilim brava at pos_solo
                Li "Terceiro erro. Agora o teu desejo virou o meu banquete."
                play music "audio/Derrota.ogg" fadein 0.5 loop
                scene escuridao with fade
                scene tela_derrota with fade
                "Devorado pelo desejo — 1º andar."
                return

    show lilim neutra at pos_solo
    Li "Passou... mas não esquece o gosto daqui quando o calor subir de novo."
    hide lilim

    scene interior_torre with fade
    $ renpy.pause(1.0)
    "As escadarias giram por dentro da estrutura enquanto você sobe para o próximo andar."
    scene torre_exterior with dissolve
    $ renpy.pause(1.0)
    "Ao redor, a torre se ergue imponente sob a noite, empurrando você para a próxima provação."
    $ renpy.pause(0.8)
    jump nivel_2

# ==============================================================================
# 2a SALA - COSMOS: PREGUICA (2 ACERTOS | MAXIMO 3 ERROS)
# ==============================================================================
label nivel_2:
    play music "audio/Fase 2.ogg" fadein 0.8 loop
    scene sala_cosmos with dissolve
    show cosmos neutro at pos_solo
    C "Preguiça... o conforto barato que te fez empurrar tudo com a barriga."
    C "Você achou que ia chegar longe sem levantar um dedo de verdade."
    C "2 acertos pra seguir. 3 erros e eu te deixo congelado no lugar."

    $ acertos = 0
    $ erros = 0

    while acertos < 2 and erros < 3:
        $ acertou_q, resolucao_q = perguntar_compacta(2, embaralhar=True)
        if acertou_q:
            $ acertos += 1
            if acertos == 1:
                C "Primeiro acerto. Até que tirou a ferrugem da cabeça por um segundo."
            else:
                C "Segundo acerto. Pelo menos você não dormiu no ponto dessa vez."
        else:
            $ erros += 1
            if erros == 1:
                C "Primeiro erro. Preguiça de pensar direito custa caro."
            elif erros == 2:
                C "Segundo erro. Tá ficando pesado se mexer, né? Mais um e você trava."
            else:
                C "Terceiro erro. Você entregou os pontos antes da hora."
                play music "audio/Derrota.ogg" fadein 0.5 loop
                scene escuridao with fade
                scene tela_derrota with fade
                "Paralisado pela preguiça — 2º andar."
                return

    C "Fez o que precisava. Não cochila no caminho."
    hide cosmos

    scene torre_exterior with fade
    $ renpy.pause(1.0)
    "A torre vibra inteira enquanto suas engrenagens abrem caminho mais para o alto."
    scene interior_torre with dissolve
    $ renpy.pause(1.0)
    "As escadarias sobem em espiral, levando você rumo ao próximo patamar."
    $ renpy.pause(0.8)
    jump nivel_3

# ==============================================================================
# 3a SALA - THEMIS: CULPA (3 ACERTOS | MAXIMO 3 ERROS)
# ==============================================================================
label nivel_3:
    play music "audio/Fase 3.ogg" fadein 0.8 loop
    scene sala_themis with dissolve
    show themis neutro at pos_solo
    T "A culpa não é só o que você fez... é o que você chama de minha culpa."
    T "Cada escolha suja carrega o peso da minha culpa atrás de você."
    T "3 acertos pra avançar. 3 erros e a minha culpa te esmaga inteiro."

    $ acertos = 0
    $ erros = 0

    while acertos < 3 and erros < 3:
        $ acertou_q, resolucao_q = perguntar_compacta(3, embaralhar=True)
        if acertou_q:
            $ acertos += 1
            if acertos == 1:
                T "Primeiro acerto. Uma rachadura no silêncio, mas a minha culpa continua intacta."
            elif acertos == 2:
                T "Segundo acerto. Você responde rápido, mas não foge da minha culpa."
            else:
                T "Terceiro acerto. A balança cedeu, mesmo com a minha culpa colada na sua pele."
        else:
            if resolucao_q:
                "Resolução: [resolucao_q]"
            $ erros += 1
            if erros == 1:
                T "Primeiro erro. A minha culpa ficou mais pesada nos seus ombros."
            elif erros == 2:
                T "Segundo erro. Tá sentindo como a minha culpa cobra cada mentira?"
            else:
                T "Terceiro erro. Você afundou sob o peso da minha culpa."
                play music "audio/Derrota.ogg" fadein 0.5 loop
                scene escuridao with fade
                scene tela_derrota with fade
                "Esmagado pela culpa — 3º andar."
                return

    T "Você atravessou a sala... mas a minha culpa continua te seguindo."
    hide themis

    scene interior_torre with fade
    $ renpy.pause(1.0)
    "Novas escadarias se revelam à frente, subindo pela penumbra da torre."
    scene torre_exterior with dissolve
    $ renpy.pause(1.0)
    "Do lado de fora, a silhueta da torre corta o céu antes da próxima sala."
    $ renpy.pause(0.8)
    jump nivel_4

# ==============================================================================
# 4a SALA - LUCIOS: ORGULHO (3 ACERTOS | MAXIMO 3 ERROS)
# ==============================================================================
label nivel_4:
    play music "audio/Fase 4.ogg" fadein 0.8 loop
    scene sala_lucios with dissolve
    show lucios confiante at pos_solo
    L "Olha pra você achando que o teu orgulho aguenta qualquer coisa."
    show lucios serio at pos_solo
    L "Fui eu que te joguei nessa fogueira porque queria ver o teu ego estourar."
    L "Não vem pagar de fodão comigo aqui dentro não, Dante."
    show lucios confiante at pos_solo
    L "3 acertos pra passar. 3 erros e eu esfrego a tua derrota na tua cara."

    $ acertos = 0
    $ erros = 0

    while acertos < 3 and erros < 3:
        $ acertou_q, resolucao_q = perguntar_compacta(4, embaralhar=True)
        if acertou_q:
            $ acertos += 1
            if acertos == 1:
                show lucios bravo at pos_solo
                L "Primeiro acerto. Tsc... não vem fazer cara de superior por tão pouco."
            elif acertos == 2:
                show lucios serio at pos_solo
                L "Segundo acerto. Tá achando mesmo que vai me dobrar aqui dentro?"
            else:
                show lucios bravo at pos_solo
                L "Terceiro acerto... porra, você realmente não recua."
        else:
            if resolucao_q:
                "Resolução: [resolucao_q]"
            $ erros += 1
            if erros == 1:
                show lucios confiante at pos_solo
                L "Primeiro erro. Cadê aquela marra toda agora?"
            elif erros == 2:
                show lucios serio at pos_solo
                L "Segundo erro. O teu orgulho tá rachando e você nem percebe."
            else:
                show lucios bravo at pos_solo
                L "Terceiro erro. O teu próprio ego te enterrou aqui."
                play music "audio/Derrota.ogg" fadein 0.5 loop
                scene escuridao with fade
                scene tela_derrota with fade
                "Quebrado pelo orgulho — 4º andar."
                return

    show lucios serio at pos_solo
    L "Tá bom, admito... você tem mais casca do que eu pensei."
    show lucios confiante at pos_solo
    L "Mas não relaxa. O topo tá logo ali, e lá em cima ninguém tem dó de covarde."
    hide lucios

    scene torre_exterior with fade
    $ renpy.pause(1.0)
    "A torre se eleva até o topo onde o vento sopra forte sobre os últimos degraus."
    scene interior_torre with dissolve
    $ renpy.pause(1.0)
    show dante neutro at pos_esq
    show lucios confiante at pos_dir
    "As escadarias finais levam direto ao topo da estrutura."
    D "Falta só esse último andar."
    L "O topo tá logo ali. Não vacila agora."
    $ renpy.pause(1.0)
    jump nivel_5

# ==============================================================================
# 5a SALA - CONFRONTO FINAL (PROF. MATH MUDA PARA BAFOMATH)
# ==============================================================================
label nivel_5:
    play music "audio/Fase 5.ogg" fadein 0.8 loop
    scene sala_bafomath with dissolve
    show prof_math neutro at pos_dir
    show dante neutro at pos_esq

    Pf "Aqui em cima não tem mais disfarce. Só o abismo e a conta."
    D "Acaba logo com isso."
    Pf "Cada erro aqui é definitivo. Se errar, diga adeus a sua vida."

    $ acertou_q, resolucao_q = perguntar_compacta(5, embaralhar=True)
    if not acertou_q:
        Pf "Caiu fácil."
        play music "audio/Derrota.ogg" fadein 0.5 loop
        scene escuridao with fade
        scene tela_derrota with fade
        "Fim de jogo."
        return
    Pf "Primeiro selo rachou. Vamos ver até onde essa sorte vai."

    $ acertou_q, resolucao_q = perguntar_compacta(5, embaralhar=True)
    if not acertou_q:
        Pf "Mais um que não aguenta."
        play music "audio/Derrota.ogg" fadein 0.5 loop
        scene escuridao with fade
        scene tela_derrota with fade
        "Fim de jogo."
        return
    Pf "Segundo selo cedendo... você ainda não caiu."

    $ acertou_q, resolucao_q = perguntar_compacta(5, embaralhar=True)
    if not acertou_q:
        Pf "Tão perto e tão morto."
        play music "audio/Derrota.ogg" fadein 0.5 loop
        scene escuridao with fade
        scene tela_derrota with fade
        "Fim de jogo."
        return
    Pf "Humpf. Terei de me revelar."

    hide prof_math
    show bafomath neutro at pos_dir with dissolve

    Bf "Chega de disfarce, Dante. Eu sou Bafomath, que estava por trás do Prof. Math."
    Bf "Eu ergui esse trono no topo da Torre de Hanói para vigiar o último selo."
    Bf "Aqui julgamos aqueles que cortam caminho. Todos os traidores vem para cá"
    Bf "Só cabe a você decidir se vai embora daqui como um perdedor, ou se aceita o desafio"

    menu:
        "Aceitar desafio final":
            jump desafio_aceito
        "Fugir sem nada":
            jump desafio_recusado

label desafio_recusado:
    play music "audio/Derrota.ogg" fadein 0.5 loop
    scene sala_bafomath_portal with fade
    show dante apreensivo at pos_solo

    D "Chega... eu só quero sair daqui vivo."
    "Dante foge sem nada antes que tudo desabe."

    play music "audio/Tela inicial.ogg"
    scene patio_escola with fade
    show dante neutro at pos_solo
    D "Bem que minha mãe falou para eu estudar."
    D "Bom, acho que vou pra casa jogar um videogame."

    scene tela_vitoria with fade
    "Dante fugiu sem nada."
    return

label desafio_aceito:
    $ acertou_q, resolucao_q = perguntar_compacta(5, embaralhar=True)
    if not acertou_q:
        Bf "Você aceitou o desafio e perdeu tudo no topo da Torre."
        play music "audio/Derrota.ogg" fadein 0.5 loop
        scene escuridao with fade
        scene tela_derrota with fade
        "Fim de jogo — O desafio falhou."
        return

    jump escolher_final_pos_desafio

label escolher_final_pos_desafio:
    scene sala_bafomath_portal with fade
    show dante neutro at pos_esq
    show bafomath neutro at pos_dir

    Bf "O selo quebrou. Escolha o final que você quer."

    menu:
        "Virar o novo Prof. Demônio":
            jump final_prof_demonio
        "Cartão de crédito sem limites":
            jump final_cartao_bafomath

label final_prof_demonio:
    play music "audio/Vitoria.ogg" fadein 0.8 loop
    scene sala_bafomath with fade
    show dante neutro at pos_trono_dante
    show lilim rindo at pos_trono_esq_frente

    "No trono no topo da Torre de Hanói, Dante assume o posto de novo Prof. Demônio. "
    D "Agora o trono e o título de novo Prof. Demônio são meus."
    Li "Olha só quem sentou no trono... Cabe eu aqui com você? "

    scene tela_vitoria with fade
    "Dante se torna o novo Prof. Demônio, donde a de vir julgar os que colam em provas"
    return

label final_cartao_bafomath:
    play music "audio/Vitoria.ogg" fadein 0.8 loop
    scene portao_saida with fade
    show bafomath neutro at pos_dir
    show dante neutro at pos_esq

    "Dante vai embora da Torre levando um cartão de crédito sem limites, com tudo pago pelo Bafomath."
    Bf "Pegue o cartão. Tudo o que você passar nele vai direto para a minha conta."
    "Com tudo pago pelo Bafomath, Dante deixa a Torre para trás levando o cartão de crédito sem limites."
    scene tela_vitoria with fade
    "Dante escapa e abandona a escola para investir em casas de apostas"
    return