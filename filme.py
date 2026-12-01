class Filme:
    def __init__(self, nome, diretor, genero, duracao, ano, classificacao):
        self.nome = nome
        self.diretor = diretor
        self.genero = genero
        self.duracao = duracao
        self.ano = ano  
        self.classificacao = classificacao

        # Atributos de controle
        self.visualizacoes = 0
        self.assistindo = False
        self.favorito = False