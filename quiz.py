import random
import os

# Banco de perguntas - 15 perguntas sobre Python (tuplas: enunciado, lista de opcoes, resposta_certa 'A'/'B' etc.)
BANCO_PERGUNTAS = [
    (
        "Qual linguagem foi criada por Guido van Rossum?",
        ["A) Java", "B) Python", "C) C++", "D) Ruby"],
        "B"
    ),
    (
        "Qual é o interpretador padrão do Python?",
        ["A) CPython", "B) PyPy", "C) Jython", "D) IronPython"],
        "A"
    ),
    (
        "Como se define uma função em Python?",
        ["A) function nome()", "B) def nome():", "C) func nome()", "D) define nome()"],
        "B"
    ),
    (
        "Qual estrutura de dados é mutável em Python?",
        ["A) tuple", "B) string", "C) list", "D) frozenset"],
        "C"
    ),
    (
        "O que é um list comprehension?",
        ["A) Loop for simplificado", "B) Dicionário", "C) Função lambda", "D) Classe"],
        "A"
    ),
    (
        "Qual método remove o último elemento de uma lista?",
        ["A) pop(0)", "B) remove()", "C) pop()", "D) del"],
        "C"
    ),
    (
        "O que faz o comando 'with open()'?",
        ["A) Fecha arquivo manualmente", "B) Gerencia contexto de arquivo", "C) Lê binário", "D) Escreve JSON"],
        "B"
    ),
    (
        "Qual é o tipo retornado por range(5)?",
        ["A) list", "B) tuple", "C) range", "D) generator"],
        "C"
    ),
    (
        "Como herda uma classe em Python?",
        ["A) class Filho(Pai):", "B) class Filho extends Pai:", "C) inherit Pai", "D) class Filho : Pai"],
        "A"
    ),
    (
        "O que é uma decorador?",
        ["A) Função que modifica outra", "B) Variável global", "C) Loop", "D) Condicional"],
        "A"
    ),
    (
        "Qual módulo para JSON?",
        ["A) json", "B) pickle", "C) csv", "D) xml"],
        "A"
    ),
    (
        "O que é *args em função?",
        ["A) Argumentos posicionais variáveis", "B) Keyword args", "C) Tipo", "D) Decorator"],
        "A"
    ),
    (
        "Qual exceção para divisão por zero?",
        ["A) ValueError", "B) ZeroDivisionError", "C) TypeError", "D) IndexError"],
        "B"
    ),
    (
        "Método para inverter lista?",
        ["A) reverse()", "B) sort(reverse=True)", "C) flip()", "D) invert()"],
        "A"
    ),
    (
        "O que faz enumerate()?",
        ["A) Conta iterações com índice", "B) Mapeia", "C) Filtra", "D) Reduz"],
        "A"
    )
]

class Pergunta:
    def __init__(self, enunciado, opcoes, resposta_certa):
        self.enunciado = enunciado
        self.opcoes = opcoes
        self.resposta_certa = resposta_certa

    def __str__(self):
        s = f"--- Pergunta ---\n{self.enunciado}\n"
        for opcao in self.opcoes:
            s += f"{opcao}\n"
        return s

class Jogador:
    def __init__(self, nome):
        self._nome = None
        self.nome = nome  # Usa @property setter
        self.pontuacao = 0
        self.historico = []

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        if not valor or not valor.strip():
            raise ValueError("Nome não pode estar vazio!")
        self._nome = valor.strip()

    def registrar_acerto(self):
        self.pontuacao += 1
        self.historico.append("Acerto")

def carregar_ranking(arquivo='ranking.txt'):
    ranking = []
    try:
        if os.path.exists(arquivo):
            with open(arquivo, 'r', encoding='utf-8') as f:
                for linha in f:
                    partes = linha.strip().split(';')
                    if len(partes) == 3:
                        nome, pontos, total = partes
                        pontos = int(pontos)
                        ranking.append((nome, pontos))
        # Ordena desc por pontuacao
        ranking.sort(key=lambda x: x[1], reverse=True)
        return ranking[:10]  # Top 10
    except Exception as e:
        print(f"Erro ao carregar ranking: {e}")
        return []

def salvar_ranking(jogador, total=15, arquivo='ranking.txt'):
    try:
        with open(arquivo, 'a', encoding='utf-8') as f:
            f.write(f"{jogador.nome};{jogador.pontuacao};{total}\n")
        print("Ranking salvo com sucesso!")
    except Exception as e:
        print(f"Erro ao salvar ranking: {e}")

def jogar():
    nome = input("Digite seu nome: ").strip()
    while not nome:
        print("Nome não pode estar vazio!")
        nome = input("Digite seu nome: ").strip()
    
    try:
        jogador = Jogador(nome)
    except ValueError as e:
        print(e)
        return

    perguntas = [Pergunta(p[0], p[1], p[2]) for p in random.sample(BANCO_PERGUNTAS, len(BANCO_PERGUNTAS))]
    
    print(f"=== Iniciando quiz para {jogador.nome} ===")
    
    for i, pergunta in enumerate(perguntas, 1):
        print(f"\n--- Pergunta {i} de {len(perguntas)} ---")
        print(pergunta)
        
        while True:
            resp = input("Sua resposta (A/B/C/D): ").strip().upper()
            if resp in 'ABCD':
                break
            print("Resposta inválida! Digite A, B, C ou D.")
        
        if resp == pergunta.resposta_certa:
            print("Correto! +1 ponto")
            jogador.registrar_acerto()
        else:
            print(f"Errado! A correta era {pergunta.resposta_certa}")
    
    perc = (jogador.pontuacao / len(perguntas)) * 100
    print(f"\n=== RESULTADO FINAL ===")
    print(f"{jogador.nome}: {jogador.pontuacao} de {len(perguntas)} acertos ({perc:.1f}%)")
    
    salvar_ranking(jogador)

def ver_ranking():
    ranking = carregar_ranking()
    if not ranking:
        print("Nenhum ranking disponível ainda.")
        return
    
    print("\n=== RANKING TOP 10 ===")
    for i, (nome, pontos) in enumerate(ranking, 1):
        print(f"{i}. {nome}: {pontos} pontos")

def menu():
    while True:
        print("\n=== BEM-VINDO AO QUIZ PYTHON! ===")
        print("1. Jogar")
        print("2. Ver Ranking")
        print("3. Sair")
        
        try:
            opcao = input("Escolha (1-3): ").strip()
            if opcao == '1':
                jogar()
            elif opcao == '2':
                ver_ranking()
            elif opcao == '3':
                print("Obrigado por jogar!")
                break
            else:
                print("Opção inválida!")
        except KeyboardInterrupt:
            print("\nSaindo...")
            break
        except Exception as e:
            print(f"Erro: {e}")

if __name__ == "__main__":
    menu()

