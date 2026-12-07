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

    @property
    def duracao(self):
        return self.__duracao

    @duracao.setter
    def duracao(self, duracao):
        if not isinstance(duracao, int):
            raise TypeError("A duração deve ser um número inteiro.")

        if duracao <= 0:
            raise ValueError("A duração deve ser maior que zero.")

        self.__duracao = duracao

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, nome):
        if not isinstance(nome, str):
            raise TypeError("O nome deve ser um texto.")

        if nome.strip() == "":
            raise ValueError("O nome não pode ser vazio.")

        self.__nome = nome

    @property
    def diretor(self):
        return self.__diretor

    @diretor.setter
    def diretor(self, diretor):
        if not isinstance(diretor, str):
            raise TypeError("O diretor deve ser um texto.")

        if diretor.strip() == "":
            raise ValueError("O diretor não pode ser vazio.")

        self.__diretor = diretor

    @property
    def genero(self):
        return self.__genero

    @genero.setter
    def genero(self, genero):
        if not isinstance(genero, str):
            raise TypeError("O gênero deve ser um texto.")

        if genero.strip() == "":
            raise ValueError("O gênero não pode ser vazio.")

        self.__genero = genero

    @property
    def ano(self):
        return self.__ano

    @ano.setter
    def ano(self, ano):
        if not isinstance(ano, int):
            raise TypeError("O ano deve ser um número inteiro.")

        if ano < 1895:
            raise ValueError("O ano deve ser igual ou superior a 1895.")

        self.__ano = ano

    @property
    def classificacao(self):
        return self.__classificacao

    @classificacao.setter
    def classificacao(self, classificacao):
        if not isinstance(classificacao, int):
            raise TypeError("A classificação deve ser um número inteiro.")

        if classificacao not in [0, 10, 12, 14, 16, 18]:
            raise ValueError("Classificação indicativa inválida.")

        self.__classificacao = classificacao

    # Método para representar o objeto em formato de texto
    def __str__(self):
        return f"{self.nome} ({self.ano}) - {self.genero}"

    # Método para exibir informações do filme
    def mostrar_detalhe(self):
        print(f"Nome: {self.nome}")
        print(f"Diretor: {self.diretor}")
        print(f"Gênero: {self.genero}")
        print(f"Duração: {self.duracao} minutos")
        print(f"Ano: {self.ano}")
        print(f"Classificação: {self.classificacao}")

    # Método para assistir ao filme
    def assistir(self):
        if self.assistindo == False:
            self.assistindo = True
            self.visualizacoes += 1
            print(f"Assistindo ao filme {self.nome}.")
        else:
            print("O filme já está sendo reproduzido.")

    # Método para parar a reprodução do filme
    def parar(self):
        if self.assistindo == True:
            self.assistindo = False
            print(f"Reprodução do filme {self.nome} interrompida.")
        else:
            print("O filme não está sendo reproduzido.")

    # Método para adicionar o filme aos favoritos
    def favoritar(self):
        if self.favorito == False:
            self.favorito = True
            print(f"O filme {self.nome} foi adicionado aos favoritos.")
        else:
            print("O filme já está nos favoritos.")

    # Método para remover o filme dos favoritos
    def desfavoritar(self):
        if self.favorito == True:
            self.favorito = False
            print(f"O filme {self.nome} foi removido dos favoritos.")
        else:
            print("O filme não está nos favoritos.")