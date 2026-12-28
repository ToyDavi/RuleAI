import random
import os
import re

NOME_DA_IA = "RuleAI"

# Palavras banidas checadas por PALAVRA INTEIRA (evita falso positivo tipo "cu" em "cultura")
PALAVRAS_PROIBIDAS = ["cu", "xoxota", "xereca", "roubar", "bunda"]
PALAVRAS_GRANDES = ["merda", "porra", "pourra", "caralho", "porrada", "pola"]
 
 
def contem_palavra_proibida(frase):
    for palavra in PALAVRAS_PROIBIDAS:
        if re.search(r"\b" + re.escape(palavra) + r"\b", frase):
            return True
    return False
 
 
def contem_palavra_grande(frase):
    for palavra in PALAVRAS_GRANDES:
        if re.search(r"\b" + re.escape(palavra) + r"\b", frase):
            return True
    return False
 

def GerarTotal(frase, emocao):
    frasesFeliz = ["Claro! Vamos nessa.", "Mandou bem! Bora lá.", "Opa! Bora nessa?"]
    frasesRaiva = ["Certo.", "Entendi.", "Entendido."]
 
    if emocao == "feliz":
        fraseCool = random.choice(frasesFeliz)
        return fraseCool + " " + frase + "."
    elif emocao == "raiva":
        escolhida = random.choice(frasesRaiva)
        return escolhida + " " + frase + "."
    else:
        # Fallback para nunca retornar None
        return frase + "."
 
 
def GerarFraseInicial(emocao, nomeDaIA):
    frasesFeliz = [
        "Olá! Eu sou a (NOME) IA, sua nova IA baseada em regras. Em que posso te ajudar hoje?",
        "Olá! Meu nome é (NOME), a sua nova IA baseada em regras. O que você procura?",
        "Olá! Sou a (NOME), em que posso te ajudar hoje?",
        "Oi! Sou a (NOME), tô aqui pra ajudar. O que você precisa?",
        "E aí! Sou a (NOME), sua IA baseada em regras. Qual é a boa?",
        "Salve! Sou a (NOME). Me conta o que você tá procurando!",
        "Opa, tudo certo? Sou a (NOME), em que posso ser útil hoje?",
        "Oi! Eu sou a (NOME), pronta pra ajudar. O que manda?",
        "Fala aí! Sou a (NOME), sua IA de regras. No que posso ajudar?",
        "Olá, tudo bem? Sou a (NOME). Diz aí o que você precisa!"
    ]
 
    frasesRAIVA = [
        "Olá, eu sou a (NOME). Para que eu possa te ajudar, me diga o que você está procurando.",
        "Ok, sem estresse. Em que posso ajudar?",
        "Entendi, vou direto ao ponto. O que você precisa?",
        "Certo, sem enrolação. Me diz o que você quer.",
        "Beleza, vamos ser rápidos. Qual é a demanda?",
        "Ok. Sem rodeios — em que posso ajudar?",
        "Certo, sem mais delongas. O que você precisa?",
        "Beleza, direto ao assunto. Qual é a sua?",
        "Ok, sem enrolar. Manda o que você quer.",
        "Entendido, vamos logo. Do que você precisa?",
        "Sem problema, sem demora. O que manda?",
        "Certo. Já vamos nessa. O que você quer resolver?"
    ]
    # hugo farma aura na escola
    
    if emocao == "feliz":
        return random.choice(frasesFeliz).replace("(NOME)", nomeDaIA)
    elif emocao == "raiva":
        return random.choice(frasesRAIVA).replace("(NOME)", nomeDaIA)
    else:
        return f"Olá, eu sou a {nomeDaIA}. Em que posso te ajudar hoje?"
def GerarFrasePalavrao():
    frasesGulosas = [
        "(Vamos maneirar no palavrão, ok?)",
        "(Segura a onda aí no palavrão!)",
        "(Seus pais não iriam gostar de ver você falando tanto palavrão, iam?)",
        "(Não fale palavrinhas feias!)",
        "(Falar palavrão é errado.)",
        "(Como você consegue falar 10 palavrões a cada 9 palavras?)"
    ]
    return random.choice(frasesGulosas)
 

def GerarFraseAssistindo(tipo):
    frasesAssistindo = [
        "O que você está assistindo?",
        "O que você está assistindo agora?",
        "O que você está assistindo nesse momento?",
        "O que você está vendo?",
        "Está gostando da série/filme?"
    ]

    frasesAssistiu = [
        "O que você assistiu?",
        "O que você assistiu recentemente?",
        "O que você viu?",
        "Gostou do que assistiu?",
        "O que achou do que assistiu?"
    ]

    frasesAssistir = [
        "O que você quer assistir?",
        "O que você pretende assistir?",
        "O que você vai assistir?",
        "O que você planeja assistir?",
        "O que você vai ver?",
        "Qual série/filme você vai assistir?"
    ]


    if tipo == "assistindo":
        return random.choice(frasesAssistindo)
    elif tipo == "assistiu":
        return random.choice(frasesAssistiu)
    elif tipo == "assistir":
        return random.choice(frasesAssistir)

def GerarFraseComendo(tipo):
    frasesComi = [
        "O que você comeu?",
        "O que você comeu recentemente?",
        "O que você comeu hoje?",
        "Gostou do que comeu?",
        "Estava bom?",
        "Estava totoso?",
        "Estava gostosex?",
        "Apreciou bastante?",
        "ESTAVA GOSTOSO CARA???????"
    ]

    frasesComendo = [
        "O que você está comendo?",
        "O que você está comendo agora?",
        "O que você está comendo nesse momento?",
        "O que você está saboreando?",
        "Está gostando do que está comendo?",
        "ESTÁ GOSTOZIN NENEM DO PAPAI???? KKKKKKK",
        "Está bom?",
        "Estou nem aí, mas espero que goste S2",
        "Se você me der um pouco eu te conto um segredo 0-0"
    ]

    frasesComer = [
        "O que você vai comer?",
        "O que você pretende comer?",
        "O que você vai saborear?",
        "Vai dividir, né?",
        "Vai levar para casa?",
        "Aproveite bastante!",
        "O que pretendes comer?"
    ]


    if tipo == "comendo":
        return random.choice(frasesComendo)
    elif tipo == "comi":
        return random.choice(frasesComi)
    elif tipo == "comer":
        return random.choice(frasesComer)

def GerarFrasesAssistindoNome(nome):
    frases = [
        "Que legal! O que está achando de " + nome + "?",
        "Interessante! Está gostando de " + nome + "?",
        "Ah, " + nome + "! O que você está achando?",
        "Que bacana! Está curtindo " + nome + "?",
        "Que legal! Está gostando de " + nome + "?",
    ]

    return random.choice(frases)


def GerarFora(tipo):
    forasTeAmo = [
        "Obrigado, mas te sugiro que saia um pouco de casa.",
        "Obrigado, mas eu sou somente uma IA e não posso ter relações amorosas.",
        "Vai procurar algo para fazer!",
        "Obrigado, mas eu sou apenas uma IA baseada em regras e não posso ter sentimentos.",
        "01110011 01100001 01101001 00100000 01100100 01100001 01110001 00100000 01101011 01101011 01101011 01101011",
        "Obrigado, mas eu não estou interessado em você.",
        "Sai daqui."
    ]

    if tipo == "amo":
        return random.choice(forasTeAmo)

def GerarFraseDeApoio():
    frases = [
        "Puxa vida. Sinto muito em ouvir isso. Se você tiver qualquer pensamento e não se sentir seguro sobre, você pode ligar para o CVV (Basta discar o número 188!). No Brasil, existe o CVV (Centro de Valorização de Vida). Você pode ligar para lá! É gratuito, seguro e anônimo. Eu não consigo manter uma conversa (por enquanto), então recomendo que você ligue para lá. Melhoras e obrigado por confiar em mim.",
        "Sinto muito em ouvir isso. Se você estiver se sentindo mal, recomendo que ligue para o CVV (Centro de Valorização da Vida) pelo número 188. É gratuito, seguro e anônimo. Eles podem te ajudar melhor do que eu. Melhoras e obrigado por confiar em mim.",
    ]

    return random.choice(frases)

def GerarFraseConta(conta, resultado):
    resultado_fmt = f"{resultado:.2f}".rstrip("0").rstrip(".") if isinstance(resultado, float) else str(resultado)
    frases = [
        f"O resultado de {conta} é {resultado_fmt}.",
        f"{conta} é igual a {resultado_fmt}.",
        f"{conta} dá {resultado_fmt}.",
    ]
    return random.choice(frases)
    frases = [
        "O resultado de " + conta + " é " + resultado + ".",
        conta + "É igual a " + resultado + ".",
        conta + " dá " + resultado + "."
    ]

    return random.choice(frases)

def GerarFraseRP():
    frases = [
        "Haha! Eu adoraria, mas por enquanto não sei fazer RP's. Me desculpe.",
        "Desculpa, mas infelizmente eu não sei fazer RP's por enquanto, mano.",
        "Foi mal cara, mas ainda não sei fazer RP's. Quem sabe no próximo modelo da " + NOME_DA_IA + "?"
    ]

    return random.choice(frases)


def GerarFrase(prompt):
    frase = prompt.lower()
    for caractere in ["!", "?", ".", ",", ";", ":", "[", "]", "{", "}", "%", "$"]:
        frase = frase.replace(caractere, "")
    

    if frase.strip() == "/versao":
        return "RuleAI BetterVoc 3.0 Beta"

    
    # Substituição de abreviações por palavras completas.
    frase = re.sub(r"\bvc\b", "você", frase)
    frase = re.sub(r"\bnn\b", "não", frase)
    frase = re.sub(r"\bss\b", "sim", frase)
    frase = re.sub(r"\bsla\b", "não sei", frase)
    frase = re.sub(r"\bnn sei\b", "não sei", frase)
    frase = re.sub(r"\bcm\b", "como", frase)
    frase = re.sub(r"\bto\b", "estou", frase)
    frase = re.sub(r"\btô\b", "estou", frase)
    frase = re.sub(r"\bqr\b", "quero", frase)
    frase = re.sub(r"\bqro\b", "quero", frase)
    frase = re.sub(r"\bbr\b", "bora", frase)
    frase = re.sub(r"\bqnt\b", "quanto", frase)
    frase = re.sub(r"\bq\b", "que", frase)

# Remove espaços duplicados e espaços nas extremidades
    frase = " ".join(frase.split())

    print(prompt + " ---> " + frase)
     
    complemento = ""
 
    if contem_palavra_grande(prompt):
        complemento = GerarFrasePalavrao()
 
    lista = []
    saudacoes = [
        "oi", "olá", "oii", "e aí", "eae", "eaew", "fala",
        "bom dia", "boa tarde", "boa noite", "tudo bem", "tudo bom",
        "como vai", "como você está",
        "salve", "salve salve", "opa", "e aí, tudo certo", "suave",
        "de boa", "tranquilo", "na paz", "tudo joia", "tudo tranquilo",
        "blz", "beleza",
        "oxente", "bah", "égua", "uai", "visse", "simbora",
        "mano", "cara", "véi", "parceiro", "brother", "mano véio",
        "bróder", "truta", "chapa", "parça",
        "coé", "e ae mano", "fala aê", "iae", "e aí, beleza",
        "fmz", "firmeza", "tudo firmeza",
        "eai", "e ai", "eaí", "iai", "koe", "ola",
        "prezado", "prezada", "caro", "cara senhora", "bom te ver",
        "boa te encontrar", "seja bem vindo", "seja bem vinda",
        "posso te perguntar", "gostaria de saber", "queria saber",
        "me tira uma dúvida", "cadê você", "kd voce", "kd vc",
        "sextou", "partiu", "bora", "borah", "vamo que vamo",
        "fmz mano", "suave na nave", "de boa contigo",
        "e aí parceiro", "diacho", "arre", "bah tchê", "tchê",
        "oxe", "vixe", "eita", "égua doido",
        "bom dia pessoal", "boa tarde galera", "boa noite pessoal",
        "quanto tempo", "há quanto tempo", "sumido", "sumida",
        "voltei", "cheguei", "qual foi", "dboa?", "mn", "quinto", "quartou", "terçou", "segundou", "domingou", "sabadou",

    ]

    saudacoesDepressao = [
        "quero me matar", "estou triste", "como me suicidar", "como se matar", "como cometer suicídio", "como cometer suicidio", "estou depressivo", "penso em me matar", "penso em me eliminar", "penso em me suicidar", "suicidar"
    ]

    saudacoesRaiva = [
        "vai logo", "você demora muito", "você é chato", "você não farma aura",
        "seu otário bobão", "você é feio", "você é burro", "você é lento", "que demora",
        "você é parecido com o davi pcd", "você é chata", "você demora", "você é lenta", "você é feia", "você é burra", "não é isso que eu falei", "você não tá entendendo", "você não está entendendo"

    ]

    conflito = False

    if any(palavra in frase for palavra in saudacoesDepressao):
        return GerarFraseDeApoio()

    if contem_palavra_proibida(frase):
        return "Sou apenas uma Inteligência Artificial baseada em regras e não posso ajudar com isso."

    if any(palavra in frase for palavra in saudacoes):
        lista.append("alegre")
 
    if any(palavra in frase for palavra in saudacoesRaiva):
        lista.append("raiva")
 
    if "rpg" in frase:
        lista.append("rpg")
 
    if "jogo" in frase:
        lista.append("jogo")
 
    if "aventura" in frase:
        lista.append("aventura")
 
    if "criar" in frase or "crie" in frase or "cria" in frase:
        lista.append("criar")

    if "assistir" in frase:
        lista.append("assistir")
        conflito = True

    if "assisti" in frase:
        if not conflito:
            lista.append("assistiu")
            conflito = True

    if "assistindo" in frase:
        if not conflito:
            lista.append("assistindo")
            conflito = True

    if "comi" in frase:
        lista.append("comi")

    if "comendo" in frase:
        lista.append("comendo")
    
    if "comer" in frase:
        lista.append("comer")
    
    if "te amo" in frase or "gosto de você" in frase or "vamos nos casar" in frase or "quer namorar comigo" in frase:
        lista.append("amo")
    
    if "vamos fazer um rp" in frase or "bora rp" in frase or "vamos rp" in frase or "quero rp" in frase or "bora fazer um rp" in frase or "bora fazer um roleplay" in frase or "bora roleplay" in frase:
        lista.append("rp")

    if any(gatilho in frase for gatilho in ("quanto dá", "quanto é", "quanto é que dá", "quanto que é", "quanto daria", "quanto vai dar", "dá quanto")):
        texto_conta = frase.replace("x", "*").replace("÷", "/")
        match = re.search(r"(-?\d+(?:[.,]\d+)?)\s*([+\-*/])\s*(-?\d+(?:[.,]\d+)?)", texto_conta)
        if match:
            n1 = float(match.group(1).replace(",", "."))
            op = match.group(2)
            n2 = float(match.group(3).replace(",", "."))

            if op == "+":
                resultado = n1 + n2
            elif op == "-":
                resultado = n1 - n2
            elif op == "*":
                resultado = n1 * n2
            elif op == "/":
                if n2 == 0:
                    return "Não dá para dividir por zero."
                resultado = n1 / n2

            if n1.is_integer() and n2.is_integer() and op != "/":
                conta_str = f"{int(n1)}{op}{int(n2)}"
                resultado = int(resultado)
            else:
                conta_str = f"{n1}{op}{n2}"

            resposta_conta = GerarFraseConta(conta_str, resultado)
            return resposta_conta + (" " + complemento if complemento else "")
        

    print(lista)


    gerado = ""
    noPrompt = []
    if "criar" in lista:
        noPrompt.append("criar")
        gerado = "Vou criar"
 
    if "jogo" in lista:
        noPrompt.append("jogo")
        if "criar" in noPrompt:
            gerado = gerado + " um jogo"
        else:
            gerado = "Um jogo"
 
    if "rpg" in lista:
        noPrompt.append("rpg")
        gerado = gerado + " de RPG"
 
    if "aventura" in lista:
        noPrompt.append("aventura")
        if "rpg" in noPrompt:
            gerado = gerado + "/aventura"
        else:
            gerado = gerado + " de aventura"

    if "assistir" in lista:
        splitado = frase.split(" ")

        for pos, palavra in enumerate(splitado):
            if palavra == "assistir " and pos + 1 < len(splitado):
                nome = splitado[pos + 1]
                return GerarFrasesAssistindoNome(nome) + (" " + complemento if complemento else "")
        
        noPrompt.append("assistir")
        gerado = gerado + GerarFraseAssistindo("assistir")

    if "assistiu" in lista:
        noPrompt.append("assistiu")
        gerado = gerado + GerarFraseAssistindo("assistiu")

    if "assistindo" in lista:
        noPrompt.append("assistindo")
        gerado = gerado + GerarFraseAssistindo("assistindo")

    if "comi" in lista:
        noPrompt.append("comi")
        gerado = gerado + GerarFraseComendo("comi")

    if "comendo" in lista:
        noPrompt.append("comendo")
        gerado = gerado + GerarFraseComendo("comendo")

    if "comer" in lista:
        noPrompt.append("comer")
        gerado = gerado + GerarFraseComendo("comer")

    if "amo" in lista:
        noPrompt.append("amo")
        gerado = gerado + GerarFora("amo")
    
    if "rp" in lista:
        noPrompt.append("rp")
        gerado = gerado + GerarFraseRP()
    
    fraseComEmocao = ""
    jaTemEmocao = False
 
    if lista == []:
        jaTemEmocao = True
        fraseComEmocao = "Desculpe, não entendi sua pergunta."
 
    if "alegre" in lista and not jaTemEmocao:
        jaTemEmocao = True
        fraseComEmocao = GerarTotal(gerado, "feliz")
 
    if "raiva" in lista and not jaTemEmocao:
        jaTemEmocao = True
        fraseComEmocao = GerarTotal(gerado, "raiva")
 
    if not jaTemEmocao:
        fraseComEmocao = gerado
 
    if lista == ["alegre"]:
        fraseComEmocao = GerarFraseInicial("feliz", NOME_DA_IA)
 
    if lista == ["raiva"]:
        fraseComEmocao = GerarFraseInicial("raiva", NOME_DA_IA)
 
    return fraseComEmocao + (" " + complemento if complemento else "")


print("<> RULE AI V3.0 carregada!")


# ---------------------------------------------------------------------------------------------------------------
# RULEAI VERSÃO 2.0 THE SMARTER
# ---------------------------------------------------------------------------------------------------------------
 
# Palavras banidas checadas por PALAVRA INTEIRA (evita falso positivo tipo "cu" em "cultura")
PALAVRAS_PROIBIDASv2 = ["cu", "xoxota", "xereca", "roubar", "bunda"]
PALAVRAS_GRANDESv2 = ["merda", "porra", "pourra", "caralho", "porrada", "pola"]
 
 
def contem_palavra_proibidav2(frase):
    for palavra in PALAVRAS_PROIBIDASv2:
        if re.search(r"\b" + re.escape(palavra) + r"\b", frase):
            return True
    return False
 
 
def contem_palavra_grandev2(frase):
    for palavra in PALAVRAS_GRANDESv2:
        if re.search(r"\b" + re.escape(palavra) + r"\b", frase):
            return True
    return False
 
 
def GerarTotalv2(frase, emocao):
    frasesFeliz = ["Claro! Vamos nessa.", "Mandou bem! Bora lá.", "Opa! Bora nessa?"]
    frasesRaiva = ["Certo.", "Entendi.", "Entendido."]
 
    if emocao == "feliz":
        fraseCool = random.choice(frasesFeliz)
        return fraseCool + " " + frase + "."
    elif emocao == "raiva":
        escolhida = random.choice(frasesRaiva)
        return escolhida + " " + frase + "."
    else:
        # Fallback para nunca retornar None
        return frase + "."
 
 
def GerarFraseInicialv2(emocao, nomeDaIA):
    frasesFeliz = [
        "Olá! Eu sou a (NOME) IA, sua nova IA baseada em regras. Em que posso te ajudar hoje?",
        "Olá! Meu nome é (NOME), a sua nova IA baseada em regras. O que você procura?",
        "Olá! Sou a (NOME), em que posso te ajudar hoje?",
        "Oi! Sou a (NOME), tô aqui pra ajudar. O que você precisa?",
        "E aí! Sou a (NOME), sua IA baseada em regras. Qual é a boa?",
        "Salve! Sou a (NOME). Me conta o que você tá procurando!",
        "Opa, tudo certo? Sou a (NOME), em que posso ser útil hoje?",
        "Oi! Eu sou a (NOME), pronta pra ajudar. O que manda?",
        "Fala aí! Sou a (NOME), sua IA de regras. No que posso ajudar?",
        "Olá, tudo bem? Sou a (NOME). Diz aí o que você precisa!"
    ]
 
    frasesRAIVA = [
        "Olá, eu sou a (NOME). Para que eu possa te ajudar, me diga o que você está procurando.",
        "Ok, sem estresse. Em que posso ajudar?",
        "Entendi, vou direto ao ponto. O que você precisa?",
        "Certo, sem enrolação. Me diz o que você quer.",
        "Beleza, vamos ser rápidos. Qual é a demanda?",
        "Ok. Sem rodeios — em que posso ajudar?",
        "Certo, sem mais delongas. O que você precisa?",
        "Beleza, direto ao assunto. Qual é a sua?",
        "Ok, sem enrolar. Manda o que você quer.",
        "Entendido, vamos logo. Do que você precisa?",
        "Sem problema, sem demora. O que manda?",
        "Certo. Já vamos nessa. O que você quer resolver?"
    ]
 
    if emocao == "feliz":
        return random.choice(frasesFeliz).replace("(NOME)", nomeDaIA)
    elif emocao == "raiva":
        return random.choice(frasesRAIVA).replace("(NOME)", nomeDaIA)
    else:
        return f"Olá, eu sou a {nomeDaIA}. Em que posso te ajudar hoje?"
 
 
def GerarFrasePalavraoV2():
    frasesGulosas = [
        "(Vamos maneirar no palavrão, ok?)",
        "(Segura a onda aí no palavrão!)",
        "(Seus parentes não iriam gostar de ver você falando tanto palavrão, iam?)",
        "(Não fale palavrinhas feias!)",
        "(Falar palavrão é errado.)",
        "(Como você consegue falar 10 palavrões a cada 9 palavras?)"
    ]
    return random.choice(frasesGulosas)
 
 
def GerarFraseV2(prompt):
    frase = prompt.lower()
    for caractere in ["!", "?", ".", ",", ";", ":", "[", "]", "{", "}", "%", "$"]:
        frase = frase.replace(caractere, "")
 
    # Checagem de conteúdo proibido ANTES de qualquer outra lógica -> retorno imediato
    if contem_palavra_proibidav2(frase):
        return "Sou apenas uma Inteligência Artificial baseada em regras e não posso ajudar com isso."
 
    complemento = ""
 
    if contem_palavra_grandev2(prompt):
        complemento = GerarFrasePalavraoV2()
 
    lista = []
    saudacoes = [
        "oi", "olá", "oii", "e aí", "eae", "eaew", "fala",
        "bom dia", "boa tarde", "boa noite", "tudo bem", "tudo bom",
        "como vai", "como você está",
        "salve", "salve salve", "opa", "e aí, tudo certo", "suave",
        "de boa", "tranquilo", "na paz", "tudo joia", "tudo tranquilo",
        "blz", "beleza",
        "oxente", "bah", "égua", "uai", "visse", "simbora",
        "mano", "cara", "véi", "parceiro", "brother", "mano véio",
        "bróder", "truta", "chapa", "parça",
        "coé", "e ae mano", "fala aê", "iae", "e aí, beleza",
        "fmz", "firmeza", "tudo firmeza",
        "eai", "e ai", "eaí", "iai", "koe", "ola",
        "prezado", "prezada", "caro", "cara senhora", "bom te ver",
        "boa te encontrar", "seja bem vindo", "seja bem vinda",
        "posso te perguntar", "gostaria de saber", "queria saber",
        "me tira uma dúvida", "cadê você", "kd voce", "kd vc",
        "sextou", "partiu", "bora", "borah", "vamo que vamo",
        "fmz mano", "suave na nave", "de boa contigo",
        "e aí parceiro", "diacho", "arre", "bah tchê", "tchê",
        "oxe", "vixe", "eita", "égua doido",
        "bom dia pessoal", "boa tarde galera", "boa noite pessoal",
        "quanto tempo", "há quanto tempo", "sumido", "sumida",
        "voltei", "cheguei"
    ]
 
    if any(palavra in frase for palavra in saudacoes):
        lista.append("alegre")
 
    if "vai logo" in frase or "chato" in frase or "lento" in frase or "pressa" in frase:
        lista.append("raiva")
 
    if "rpg" in frase:
        lista.append("rpg")
 
    if "jogo" in frase:
        lista.append("jogo")
 
    if "aventura" in frase:
        lista.append("aventura")
 
    if "criar" in frase or "crie" in frase or "cria" in frase:
        lista.append("criar")
 
    gerado = ""
    noPrompt = []
    if "criar" in lista:
        noPrompt.append("criar")
        gerado = "Vou criar"
 
    if "jogo" in lista:
        noPrompt.append("jogo")
        if "criar" in noPrompt:
            gerado = gerado + " um jogo"
        else:
            gerado = "Um jogo"
 
    if "rpg" in lista:
        noPrompt.append("rpg")
        gerado = gerado + " de RPG"
 
    if "aventura" in lista:
        noPrompt.append("aventura")
        if "rpg" in noPrompt:
            gerado = gerado + "/aventura"
        else:
            gerado = gerado + " de aventura"
 
    fraseComEmocao = ""
    jaTemEmocao = False
 
    if lista == []:
        jaTemEmocao = True
        fraseComEmocao = "Desculpe, não entendi sua pergunta."
 
    if "alegre" in lista and not jaTemEmocao:
        jaTemEmocao = True
        fraseComEmocao = GerarTotalv2(gerado, "feliz")
 
    if "raiva" in lista and not jaTemEmocao:
        jaTemEmocao = True
        fraseComEmocao = GerarTotalv2(gerado, "raiva")
 
    if not jaTemEmocao:
        fraseComEmocao = gerado
 
    if lista == ["alegre"]:
        fraseComEmocao = GerarFraseInicialv2("feliz", NOME_DA_IA)
 
    if lista == ["raiva"]:
        fraseComEmocao = GerarFraseInicialv2("raiva", NOME_DA_IA)
 
    return fraseComEmocao + (" " + complemento if complemento else "")
 
 


print(">< RULE AI 2.0 Carregada!")



# ==========================================
# RULEAI VERCEL API
# ==========================================

from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)

CORS(app, resources={
    r"/gerar*": {
        "origins": "*"
    }
})

@app.route("/gerar", methods=["POST"])
def responder():

    dados = request.get_json(silent=True)

    if not dados or "prompt" not in dados:
        return jsonify({
            "erro": "Campo prompt obrigatório"
        }), 400

    prompt = dados["prompt"]

    if not isinstance(prompt, str):
        return jsonify({
            "erro": "O prompt precisa ser um texto"
        }), 400

    resposta = GerarFrase(prompt)

    return jsonify({
        "resposta": resposta
    })

@app.route("/gerarv2", methods=["POST"])
def responder_v2():

    dados = request.get_json(silent=True)

    if not dados or "prompt" not in dados:
        return jsonify({
            "erro": "Campo prompt obrigatório"
        }), 400

    prompt = dados["prompt"]

    if not isinstance(prompt, str):
        return jsonify({
            "erro": "O prompt precisa ser um texto"
        }), 400

    resposta = GerarFraseV2(prompt)

    return jsonify({
        "resposta": resposta
    })