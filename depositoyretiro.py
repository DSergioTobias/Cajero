# Inicializar saldo
saldo = float(input("Escribe el saldo inicial: "))
op = 0

while op != 4:
    print("\n--- MENÚ ---")
    print("1. Consultar saldo")
    print("2. Depositar dinero")
    print("3. Retirar dinero")
    print("4. Salir")

    op = int(input("Seleccione una opción: "))

    if op == 1:
        print(f"Saldo actual: ${saldo}")

    elif op == 2:
        deposito = float(input("Ingrese monto a depositar: "))
        if deposito > 0:
            saldo += deposito
            print(f"Depósito exitoso. Nuevo saldo: ${saldo}")
        else:
            print("Monto de depósito inválido.")

    elif op == 3:
        retiro = float(input("Ingrese monto a retirar: "))
        if retiro > saldo:
            print("Saldo insuficiente.")
        elif retiro <= 0:
            print("Monto de retiro inválido.")
        else:
            saldo -= retiro
            print(f"Retiro exitoso. Nuevo saldo: ${saldo}")

    elif op == 4:
        print("Gracias por usar el sistema bancario.")

    else:
        print("Opción inválida.")
