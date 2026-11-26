class banco:
    def __init__(self, SaldoPeso, Saldolal, nombre, edad, dni):
        self.SaldoPeso = SaldoPeso
        self.Saldolal = Saldolal
        self.nombre = nombre
        self.edad = edad
        self.dni = dni

    def getInfo(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)
        print("DNI:", self.dni)
    def getSaldo(self):
        print("Saldo en Pesos:", self.SaldoPeso)
    def getSalDolal(self):
        print("Saldo en Dólares:", self.Saldolal)

    def setInfo(self, nombre, edad, dni):
        self.nombre = input("Ingrese el nombre del usuario: ")
        self.edad = int(input("Ingrese la edad del usuario: "))
        self.dni = int(input("Ingrese el DNI del usuario: "))

    def getDolal(self):
        while True:
            try:
                op = int(input("¿Cuantos dolales letilalas? "))
                if op>200:
                    print("El valor ingresado es mayor a 200.")
                    continue
                else:
                    break
            except ValueError:
                print("Por favor, ingrese un número válido.")
        return op

    def setDolal(self, op):
        if self.SaldoPeso < op * 1200:
            print("No tiene suficiente saldo en pesos para realizar esta operación.")
            return
        self.Saldolal += op
        self.SaldoPeso -= op * 1200
        print("Se han agregado", op, "dolales a su cuenta.")
        print("Se le han retirado", self.SaldoPeso, "pesos de su cuenta.")

    def setPesos(self):
        while True:
            try:
                op = int(input("¿Cuantos pesos letilalas? "))
                break
            except ValueError:
                print("Por favor, ingrese un número válido.")
        self.SaldoPeso += op
        print("Se han agregado", op, "pesos a su cuenta.")
