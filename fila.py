from node import Node 
from pessoa import Pessoa

class fila:
    def __init__(self):
        self.inicio = None 
        self.fim = None

    def isEmpty(self):
        #Retorna True se estiver vazia e False caso contrário
        if self.inicio == None and self.fim == None:
            return True
        else:
            return False

    def enqueue(self, nome, idade, sexo, prioridade):
        #Declaração de uma nova pessoa a ser inserida
        novaPessoa = Pessoa(nome, idade, sexo, prioridade)

        #Declaração de novo nó
        novo = Node(novaPessoa)

        #caso a fila esteja vazia
        if self.isEmpty():
            self.inicio = novo 
            self.fim = novo 
            return 1
        
        #inclusão de pessoa no final
        self.fim.prox = novo
        self.fim = novo
        return 1

    def dequeue(self):
        #chegagem de se há pessoas na fila | Retorna -1 caso não haja
        if self.isEmpty():
            return -1

        #caso a fila esteja vazia
        self.aux = self.inicio
        self.inicio = self.inicio.prox
        return self.aux.pessoa

        



    