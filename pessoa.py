class Pessoa:
    def __init__(self, nome, idade, sexo, prioridade):
        self.nome = nome #String
        self.idade = idade #INT
        self.sexo = sexo #M, m, F e f
        self.prioridade = prioridade #BOOLEAN 

    

    def checaPessoa(self):
        pessoaInvalida = (
            self.nome is None or
            self.nome == "" or
            self.idade is None or 
            self.idade <= 0 or
            self.sexo is None or 
            self.sexo not in ['M', 'F', 'f', 'm'] or
            self.prioridade is None
        )

        return pessoaInvalida

    def validarPessoa(self):
        if pessoaInvalida():
            return -1
        
        return 1