class Pessoa:
    def __init__(self, nome, idade, genero):
        self.__nome = nome
        self.__idade = idade
        self.__genero = genero

    def setNome(self, nome):
        self.__nome = nome

    def getNome(self):
        return self.__nome

    def setIdade(self, idade):
        self.__idade = idade

    def getIdade(self):
        return self.__idade

    def setGenero(self, genero):
        self.__genero = genero

    def getGenero(self):
        return self.__genero


pessoa1 = Pessoa("Matheus", 17, "M")
print(pessoa1.getNome(), pessoa1.getIdade(), pessoa1.getGenero())