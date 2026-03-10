from poo3 import Pessoa

class PessoaFisica(Pessoa):
    def__init__(self,nome,idade,genero,cpf):
        super().__init__(nome,idade,genero)
        self.__cpf = cpf

    def GetCpf(self):
        return self.__cpf
    
    def setCpf(self,cpf):
        self.__cpf = cpf

pessoafisica = PessoaFisica("Matheus", 17, "M", 123456789)
print(pessoafisica.getNome(),pessoafisica.getIdade(),pessoafisica.getGenero(),pessoafisica.GetCpf())