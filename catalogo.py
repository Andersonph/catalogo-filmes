import csv
from filme import Filme

class Catalogo:
    def __init__(self):
        self.filmes = []
   
    # Método para adicionar um filme ao catálogo
    def adicionar_filme(self, filme):
        if not isinstance(filme, Filme):
            raise TypeError("O objeto deve ser da classe Filme.")

        if self.buscar_filme(filme.nome) != None:
            print("Este filme já está cadastrado no catálogo.")
        else:
            self.filmes.append(filme)
            print(f"O filme {filme.nome} foi adicionado ao catálogo.")

    # Método para listar os filmes do catálogo
    def listar_filmes(self):
        if len(self.filmes) == 0:
            print("O catálogo está vazio.")
        else:
            for filme in self.filmes:
                filme.mostrar_detalhe()
                print()

    # Método para buscar um filme pelo nome
    def buscar_filme(self, nome):
        for filme in self.filmes:
            if filme.nome.lower() == nome.lower():
                return filme

        return None

    # Método para remover um filme do catálogo
    def remover_filme(self, nome):
        filme = self.buscar_filme(nome)

        if filme != None:
            self.filmes.remove(filme)
            print(f"O filme {filme.nome} foi removido do catálogo.")
        else:
            print("Filme não encontrado.")

    # Método para listar os filmes favoritos
    def listar_favoritos(self):
        encontrou = False

        for filme in self.filmes:
            if filme.favorito == True:
                filme.mostrar_detalhe()
                print()
                encontrou = True

        if encontrou == False:
            print("Nenhum filme favorito encontrado.")

    # Método para listar os filmes mais assistidos
    def listar_mais_assistidos(self):
        filmes_ordenados = sorted(self.filmes,
                                  key=lambda filme: filme.visualizacoes,
                                  reverse=True)

        for filme in filmes_ordenados:
            print(f"{filme.nome}: {filme.visualizacoes} visualizações")

    # Método para buscar filmes pelo gênero
    def buscar_por_genero(self, genero):
        encontrou = False

        for filme in self.filmes:
            if genero.lower() in filme.genero.lower():
                filme.mostrar_detalhe()
                print()
                encontrou = True

        if encontrou == False:
            print("Nenhum filme encontrado para esse gênero.")

    # Método para exportar os filmes para um arquivo CSV
    def exportar_csv(self, arquivo):
        with open(arquivo, "w", newline="", encoding="utf-8-sig") as csvfile:
            escritor = csv.writer(csvfile, delimiter=";")

            escritor.writerow(["nome", "diretor", "genero", "duracao",
                               "ano", "classificacao", "visualizacoes",
                               "assistindo", "favorito"])

            for filme in self.filmes:
                escritor.writerow([filme.nome, filme.diretor, filme.genero,
                                   filme.duracao, filme.ano, filme.classificacao,
                                   filme.visualizacoes, filme.assistindo,
                                   filme.favorito])

        print("Catálogo exportado com sucesso.")

    # Método para importar os filmes de um arquivo CSV
    def importar_csv(self, arquivo):
        with open(arquivo, "r", encoding="utf-8-sig") as csvfile:
            leitor = csv.DictReader(csvfile, delimiter=";")

            for linha in leitor:
                filme = Filme(
                    linha["nome"],
                    linha["diretor"],
                    linha["genero"],
                    int(linha["duracao"]),
                    int(linha["ano"]),
                    int(linha["classificacao"])
                )

                filme.visualizacoes = int(linha["visualizacoes"])
                filme.assistindo = linha["assistindo"] == "True"
                filme.favorito = linha["favorito"] == "True"

                self.adicionar_filme(filme)

        print("Catálogo importado com sucesso.")