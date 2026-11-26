from classes import *

gymm = Gym(input("Ingrese el nombre del gimnasio: "), int(input("Ingrese el precio de la cuota: $")))

while True:
    print("""
    1. Crear atleta
    2. Pagar cuota de atleta
    3. Ver lista de atletas
    4. Ver info gym
    5. Agregar saldo al atleta
    6. Salir
    """)
    try:
        op =int(input("Ingrese una opción: "))
    except ValueError:
        print("Ingrese un número válido.")
        continue
    if op == 1:
        nombre = input("Ingrese el nombre del atleta: ")
        plata = int(input("Ingrese la plata del atleta: "))
        meses = int(input("Ingrese los meses del atleta: "))
        atletaCreado = Atleta(plata, meses, nombre)
        gymm.setLista(atletaCreado)

    elif op == 2:
        nom = input("Ingrese el nombre del atleta que desea pagar: ")
        pago = gymm.realizarPago(nom)

        if pago == True:
            print("El pago se ha realizado con éxito.")
        else: 
            print("El atleta no existe, no se ha podido realizar el pago.")
    elif op == 3:
        gymm.getAtletas()
    elif op == 4:
        opcion = input("Desea cambiar el nombre del gimnasio? (s/n): ")
        if opcion.lower() == "s":
            nuevo_nombre = input("Ingrese el nuevo nombre del gimnasio: ")
            gymm.setNombre(nuevo_nombre)
        opcion = input("Desea cambiar el precio de la cuota? (s/n): ")
        if opcion.lower() == "s":
            nuevo_precio = int(input("Ingrese el nuevo precio de la cuota: $"))
            gymm.setPrecio(nuevo_precio)
        #    
        gymm.getInfo()
    elif op == 5:
        nom = input("Ingrese el nombre del atleta al que desea agregar saldo: ")
        saldoNuevo = int(input("Ingrese el saldo que desea agregar: "))
        gymm.sumarSaldo(nom, saldoNuevo)
    else: break
