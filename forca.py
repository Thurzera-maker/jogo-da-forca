import os
import sys
import json
import random
import getpass
import unicodedata

ARQUIVO_PLACAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "forca_placar.json")

MAX_ERROS = 6

# ---------- Bonecos (um por quantidade de erros) ----------

BONECOS = [
    r"""
  +---+
  |   |
      |
      |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========""",
]

# ---------- Palavras (palavra, dica) ----------

PALAVRAS = {
    "animais": [
        ("elefante", "O maior animal terrestre"),
        ("golfinho", "Mamífero muito inteligente que vive no mar"),
        ("beija-flor", "Bate as asas muito rápido e adora néctar"),
        ("capivara", "O maior roedor do mundo, comum no Brasil"),
        ("jacare", "Réptil de água doce com mordida forte"),
        ("preguica", "Move-se devagar e vive pendurado em árvores"),
        ("tucano", "Ave de bico grande e colorido"),
        ("onca", "Maior felino das Américas"),
        ("arara", "Ave colorida e barulhenta que imita a fala"),
        ("tamandua", "Come formigas e cupins com a língua comprida"),
        ("lobo-guara", "Canídeo de pernas longas e pelo avermelhado do Cerrado"),
        ("morcego", "Único mamífero que voa de verdade"),
        ("camaleao", "Réptil que muda de cor e mexe os olhos separados"),
        ("pinguim", "Ave que não voa e nada muito bem no frio"),
        ("coruja", "Ave noturna que gira bem o pescoço"),
    ],
    "comida": [
        ("feijoada", "Prato brasileiro de feijão preto com carnes"),
        ("brigadeiro", "Doce de chocolate com leite condensado"),
        ("tapioca", "Feita da fécula da mandioca, comum no Nordeste"),
        ("lasanha", "Massa italiana em camadas assada no forno"),
        ("acaraje", "Bolinho de feijão frito no azeite de dendê"),
        ("moqueca", "Ensopado de peixe com leite de coco"),
        ("pastel", "Frito, recheado, clássico de feira"),
        ("cuscuz", "Feito de milho, cozido no vapor"),
        ("coxinha", "Salgado em formato de gota, geralmente de frango"),
        ("pao de queijo", "Quitute mineiro assado, macio por dentro"),
        ("churrasco", "Carne assada na brasa, tradição gaúcha"),
        ("acai", "Fruta roxa da Amazônia servida gelada na tigela"),
        ("canjica", "Doce de milho branco com leite e canela"),
        ("farofa", "Farinha de mandioca refogada, acompanha quase tudo"),
        ("quindim", "Docinho amarelo de gema de ovo e coco"),
    ],
    "paises": [
        ("argentina", "Vizinho do Brasil, terra do tango"),
        ("portugal", "País europeu que colonizou o Brasil"),
        ("japao", "País do sol nascente, no leste da Ásia"),
        ("egito", "País africano das pirâmides e do rio Nilo"),
        ("canada", "País enorme do norte da América, tem uma folha na bandeira"),
        ("australia", "País e continente ao mesmo tempo, terra dos cangurus"),
        ("franca", "País da Torre Eiffel"),
        ("mexico", "País ao sul dos Estados Unidos, dos tacos e dos maias"),
        ("noruega", "País nórdico dos fiordes"),
        ("india", "País asiático muito populoso, do Taj Mahal"),
    ],
    "profissoes": [
        ("professor", "Ensina os alunos na escola"),
        ("engenheiro", "Projeta pontes, prédios e máquinas"),
        ("bombeiro", "Apaga incêndios e faz resgates"),
        ("jornalista", "Apura e conta as notícias"),
        ("arquiteto", "Desenha os projetos de casas e edifícios"),
        ("veterinario", "Médico de animais"),
        ("eletricista", "Instala e conserta a fiação elétrica"),
        ("cozinheiro", "Prepara os pratos no restaurante"),
        ("pescador", "Vive de tirar peixe do rio ou do mar"),
        ("dentista", "Cuida dos dentes e da boca"),
    ],
    "esportes": [
        ("futebol", "Esporte mais popular do Brasil, jogado com os pés"),
        ("volei", "Dois times, uma rede alta e a bola não pode cair"),
        ("natacao", "Competição dentro da piscina"),
        ("basquete", "O objetivo é acertar a bola numa cesta lá no alto"),
        ("surfe", "Deslizar sobre as ondas numa prancha"),
        ("ciclismo", "Corrida sobre duas rodas a pedal"),
        ("atletismo", "Reúne corridas, saltos e arremessos"),
        ("judo", "Arte marcial japonesa de quimono e faixas"),
        ("tenis", "Raquete, bolinha amarela e uma rede no meio da quadra"),
        ("skate", "Manobras sobre uma prancha com quatro rodinhas"),
    ],
    "natureza": [
        ("cachoeira", "Água que despenca de um penhasco"),
        ("vulcao", "Montanha que expele lava"),
        ("deserto", "Região muito seca e cheia de areia"),
        ("floresta", "Grande área coberta de árvores"),
        ("geleira", "Enorme massa de gelo que se move devagar"),
        ("relampago", "Clarão no céu durante a tempestade"),
        ("arco-iris", "Faixa colorida no céu depois da chuva"),
        ("caverna", "Buraco grande dentro de uma montanha ou rocha"),
        ("pantano", "Terreno alagado e lamacento"),
        ("neblina", "Nuvem baixa que deixa tudo embaçado"),
    ],
}


# ---------- Persistência do placar ----------

def carregar_placar():
    if os.path.exists(ARQUIVO_PLACAR):
        with open(ARQUIVO_PLACAR, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                print("Aviso: placar corrompido, começando do zero.")
    return {"vitorias": 0, "derrotas": 0, "por_categoria": {}}


def salvar_placar(placar):
    with open(ARQUIVO_PLACAR, "w", encoding="utf-8") as f:
        json.dump(placar, f, indent=2, ensure_ascii=False)


# ---------- Utilitários ----------

def normalizar(texto):
    """tira acentos e deixa minúsculo, pra comparar letras sem frescura"""
    sem_acento = unicodedata.normalize("NFKD", texto)
    sem_acento = "".join(c for c in sem_acento if not unicodedata.combining(c))
    return sem_acento.lower()


def ler_opcao(min_op, max_op):
    while True:
        entrada = input("Digite a opção: ").strip()
        if entrada.isdigit() and min_op <= int(entrada) <= max_op:
            return int(entrada)
        print("Opção inválida, tenta de novo.")


def montar_exibicao(palavra, letras_certas):
    partes = []
    for char in palavra:
        if not char.isalpha():
            partes.append(char)  # hífen, espaço, etc. já aparecem
        elif normalizar(char) in letras_certas:
            partes.append(char)
        else:
            partes.append("_")
    return " ".join(partes)


def palavra_completa(palavra, letras_certas):
    return all(
        (not char.isalpha()) or (normalizar(char) in letras_certas)
        for char in palavra
    )


# ---------- Núcleo: uma partida de forca ----------

def partida(palavra, dica, rotulo):
    """Roda o laço da forca. Retorna True se adivinhou, False se enforcou.

    dica=None desliga a opção de dica (usado quando o Jogador 1 não deixou pista).
    """
    tem_dica = dica is not None

    letras_certas = set()
    letras_erradas = set()
    erros = 0
    dica_usada = False

    while True:
        print(BONECOS[erros])
        print("\n   " + montar_exibicao(palavra, letras_certas))
        print(f"\n{rotulo}   |   Erros: {erros}/{MAX_ERROS}")
        if letras_erradas:
            print("Letras que já errou: " + ", ".join(sorted(letras_erradas)))
        if tem_dica and not dica_usada:
            print('(digite "dica" para uma pista — custa 1 erro)')

        palpite = input("\nLetra ou palavra inteira: ").strip()

        if not palpite:
            print("Você não digitou nada.")
            continue

        if normalizar(palpite) == "dica":
            if not tem_dica:
                print("Nessa rodada não tem dica.")
                continue
            if dica_usada:
                print("Você já usou a dica dessa rodada.")
                continue
            dica_usada = True
            erros += 1
            print(f'\n>> Dica: {dica}')
            if erros < MAX_ERROS:
                continue
            # se a dica estourou o limite, o loop trata a derrota logo abaixo

        elif len(palpite) == 1:
            letra = normalizar(palpite)
            if not letra.isalpha():
                print("Digite uma letra de A a Z.")
                continue
            if letra in letras_certas or letra in letras_erradas:
                print("Você já tentou essa letra.")
                continue

            if letra in normalizar(palavra):
                letras_certas.add(letra)
                print("Boa! Tem essa letra.")
            else:
                letras_erradas.add(letra)
                erros += 1
                print("Essa não tem.")

        else:
            # tentativa de chutar a palavra toda
            if normalizar(palpite) == normalizar(palavra):
                for char in palavra:
                    if char.isalpha():
                        letras_certas.add(normalizar(char))
            else:
                erros += 1
                print("Não é essa palavra.")

        # fim de jogo?
        if palavra_completa(palavra, letras_certas):
            print("\n   " + montar_exibicao(palavra, letras_certas))
            print(f"\nA palavra era: {palavra}")
            if tem_dica and not dica_usada:
                print(f"A dica era: {dica}")
            return True

        if erros >= MAX_ERROS:
            print(BONECOS[MAX_ERROS])
            print(f"\nA palavra era: {palavra}")
            if tem_dica and not dica_usada:
                print(f"A dica era: {dica}")
            return False


# ---------- Modo 1: sozinho (computador sorteia) ----------

def jogar_solo(placar):
    categorias = list(PALAVRAS.keys())

    print("\nEscolha a categoria:")
    for i, cat in enumerate(categorias, 1):
        print(f"{i} - {cat}")
    print(f"{len(categorias) + 1} - surpresa (aleatória)")

    opcao = ler_opcao(1, len(categorias) + 1)
    if opcao == len(categorias) + 1:
        categoria = random.choice(categorias)
        print(f"\nCategoria sorteada: {categoria}")
    else:
        categoria = categorias[opcao - 1]

    palavra, dica = random.choice(PALAVRAS[categoria])

    venceu = partida(palavra, dica, f"Categoria: {categoria}")

    stats = placar["por_categoria"].setdefault(categoria, {"v": 0, "d": 0})
    if venceu:
        print("\n*** VOCÊ VENCEU! ***")
        placar["vitorias"] += 1
        stats["v"] += 1
    else:
        print("\nxxx VOCÊ PERDEU. xxx")
        placar["derrotas"] += 1
        stats["d"] += 1
    salvar_placar(placar)


# ---------- Modo 2: em dupla (um digita, o outro adivinha) ----------

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")
    print("\n" * 2)


def _ler_oculto(prompt):
    """Lê escondendo o que é digitado. Se o terminal não suportar
    (Git Bash, VS Code, etc.), lê normal — o chamador limpa a tela depois.
    Retorna (texto, foi_escondido)."""
    if sys.stdin.isatty() and not os.environ.get("FORCA_SEM_OCULTO"):
        try:
            return getpass.getpass(prompt), True
        except (EOFError, KeyboardInterrupt):
            raise
        except Exception:
            pass  # cai no modo visível
    return input(prompt), False


def ler_palavra_secreta():
    """Jogador 1 digita a palavra. Retorna (palavra, dica)."""
    print("\n--- MODO DUPLA ---")
    print("Jogador 1, digite a palavra ou frase secreta.")
    print("Pode usar espaço e hífen. Sem números.")

    if not sys.stdin.isatty():
        print("\n(Seu terminal não esconde o que é digitado — a palavra vai")
        print(" aparecer, mas a tela é limpa antes do Jogador 2 jogar.)")

    escondido = True
    while True:
        secreta, escondido = _ler_oculto("Palavra secreta: ")
        secreta = secreta.strip()
        letras = [c for c in secreta if c.isalpha()]
        if len(letras) < 2:
            print("Precisa ter pelo menos 2 letras. Tenta de novo.")
            continue
        if any(c.isdigit() for c in secreta):
            print("Sem números — só letras, espaço e hífen. Tenta de novo.")
            continue
        break

    dica, _ = _ler_oculto("Dica (opcional — Enter pra pular): ")
    dica = dica.strip()

    if not escondido:
        input("\nJogador 1: aperte Enter para limpar a tela...")
        limpar_tela()

    return secreta, (dica or None)


def jogar_dupla(placar_dupla):
    palavra, dica = ler_palavra_secreta()

    limpar_tela()
    print("Palavra registrada! Jogador 2, é com você.")
    if dica is None:
        print("(O Jogador 1 não deixou dica — boa sorte.)")

    venceu = partida(palavra, dica, "Modo dupla")

    if venceu:
        print("\n*** Jogador 2 adivinhou! Ponto pro Jogador 2. ***")
        placar_dupla["j2"] += 1
    else:
        print("\nxxx Jogador 2 se enforcou. Ponto pro Jogador 1. xxx")
        placar_dupla["j1"] += 1

    print(f"\nPlacar da dupla nesta sessão -> "
          f"Jogador 1: {placar_dupla['j1']}   |   Jogador 2: {placar_dupla['j2']}")


def mostrar_placar(placar):
    v, d = placar["vitorias"], placar["derrotas"]
    total = v + d
    print("\n--- PLACAR GERAL ---")
    print(f"Vitórias: {v}   Derrotas: {d}")
    if total:
        print(f"Aproveitamento: {v / total * 100:.1f}%")
    if placar["por_categoria"]:
        print("\nPor categoria:")
        for cat, s in sorted(placar["por_categoria"].items()):
            print(f"  {cat:12} {s['v']}V / {s['d']}D")


# ---------- Loop principal ----------

def main():
    placar = carregar_placar()
    placar_dupla = {"j1": 0, "j2": 0}  # só nesta sessão, não vai pro arquivo
    print("=== JOGO DA FORCA ===")

    while True:
        print("\n1 - Jogar sozinho (o computador sorteia a palavra)")
        print("2 - Jogar em dupla (um digita a palavra, o outro adivinha)")
        print("3 - Ver placar")
        print("4 - Sair")
        opcao = ler_opcao(1, 4)

        if opcao == 1:
            jogar_solo(placar)
        elif opcao == 2:
            jogar_dupla(placar_dupla)
        elif opcao == 3:
            mostrar_placar(placar)
        elif opcao == 4:
            mostrar_placar(placar)
            if placar_dupla["j1"] or placar_dupla["j2"]:
                print(f"\nDupla nesta sessão -> "
                      f"Jogador 1: {placar_dupla['j1']}   |   Jogador 2: {placar_dupla['j2']}")
            print("\nValeu! Até a próxima.")
            break


if __name__ == "__main__":
    main()
