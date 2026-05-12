from abc import ABC, abstractmethod # Importando a classe abstrata

class SomAnimal(ABC): #interface
    @abstractmethod
    def emitir_son(self):
        pass

class Animal():
    def __init__(self,nome,idade):
        self.__nome = nome
        self.__idade = idade
    
    def apresentar(self):
        print("Olá, meu nome é %s e tenho %d anos" % ( self.__nome , self.__idade))

    @abstractmethod
    def emitir_son(self):
        pass

class Cachorro(Animal,SomAnimal):
    def __init__(self, nome, idade,raca):
        super().__init__(nome, idade)
        self.__raca = raca

    def emitir_son(self):
       print("Au Au")

       
class Bezerro(Animal,SomAnimal):
    def __init__(self, nome, idade,coloracao):
        super().__init__(nome, idade)
        self.__coloracao = coloracao

    def emitir_son(self ):
       print("bee")

    
class Gata(Animal,SomAnimal):
    def __init__(self, nome, idade,raca):
        super().__init__(nome, idade)
        self.__raca = raca
    
    def emitir_son(self):
     print("Miau")


c1 = Cachorro("Rex",4,"Vira lata")
b1 = Bezerro("Pingo",2,"Marrom")
g1 = Gata("Fofinha",1,"Siamés")
c1.apresentar()
c1.emitir_son()
b1.apresentar()
b1.emitir_son()
g1.apresentar()
g1.emitir_son()

#.i. Ele obriga as classes filhas a implementarem métodos específicos
# ii. Gera um erro
# iii. A herança herda atributos e métodos, já a Inteface recebe somente os métodos          