class Gym:
    def __init__(self, nombre, precio_cuota):
        self.nombre = nombre
        self.precio_cuota = precio_cuota
        self.lista_atletas = []

    def setNombre(self, nombre):
        self.nombre = nombre
        print("Nombre del gimnasio:", self.nombre)

    def setPrecio(self, precio):
        self.precio_cuota = precio
        print("Precio de la cuota:", self.precio_cuota)
        
    def getInfo(self):
        print("Nombre del gimnasio:", self.nombre)
        print("Precio de la cuota:", self.precio_cuota)

    def getAtletas(self):
        print("Lista de atletas:")
        for atleta in self.lista_clientes:
            atleta.getInfo()
        
    def realizarPago(self, nom):
        for i in range(len(self.lista_clientes)):
            if self.lista_clientes[i].getNombre() == nom:
                sipagoono = self.lista_clientes[i].pagar(self, self.precio_cuota)
                if sipagoono == True:
                    return True
                else: 
                    return False
        return False

    def sumarSaldo(self, nom, saldoNuevo):
        for i in range(len(self.lista_clientes)):
            if self.lista_clientes[i].getNombre() == nom:
                self.lista_clientes[i].setPlata(saldoNuevo)
                return True
        return False
    
    def setLista(self, atleta):
        self.lista_clientes.append(atleta)
        print("Se ha agregado un nuevo cliente a la lista del gimnasio.")

class Atleta:
    def __init__(self, plata, meses, nombre):
        self.plata = plata
        self.meses = meses
        self.nombre = nombre
        self.situacion = False

    def getNombre(self):
        return self.nombre

    def getInfo(self):
        print("Nombre del atleta:", self.nombre)
        print("Plata del atleta:", self.plata)
        print("Meses del atleta:", self.meses)

    def setPlata(self, plata):
        self.plata += plata

    def pagar(self, precio_cuota):
        if self.plata >= precio_cuota*self.meses:
            self.plata -= precio_cuota*self.meses
            print("Pago realizado con éxito. Saldo restante: $", self.plata)
        else: 
            print("No te alcanza peton")
            return False
        return True