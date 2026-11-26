from classes import *
verClase = banco(0, 0, "", 0, "")

verClase.setInfo("", 0, "")
while True:
    op = input("""
1) Ver info del usuario
2) Ver saldo en pesos
3) Ver saldo en dolales
4) Comprar dolales
5) Ingresar dinero en pesos
6) Salir 
""")
    if op == "1":
        verClase.getInfo()
    elif op == "2":
        verClase.getSaldo()
    elif op == "3":
        verClase.getSalDolal()
    elif op == "4":
        verClase.setDolal(verClase.getDolal())
    elif op == "5":
        verClase.setPesos()
    else:
        break
