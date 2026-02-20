habitaciones = [1, 2, 3, 4, 5, 7, 8, 9, 10]
huespedes = {}
Ollegada = []
Lsalidas = []

def registrar_huesped():
    ced = input("Ingrese cedula del huesped: ")

    if ced in huespedes:
        print("El huesped ya esta registrado")
        return
    
    nom = input("Ingrese el nombre del huesped: ")
    hab = int(input("Ingrese la habitacion: "))
        
    if hab not in habitaciones:
        print("La habitacion no existe")
        return
        
    for h in huespedes.values():
        if h[hab] == hab:
            print("La habitacion esta ocupada")
            return
        
    huespedes[ced] = {"nombre": nom, "habitacion": hab}
    Ollegada.append(ced)
    print("Huesped registrado")
    
def salida_huesped():
    ced = input("Ingresar cedula del huesped")
    if ced not in huespedes:
        print("Huesped no encontrado")
        return
    Lsalidas.append(huespedes[ced])
    del huespedes[ced]
    print("Huesped retirado")

def consulta_individual():
    ced = input("Ingrese cedula: ")
    if ced in huespedes:
        print("Nombre: ", huespedes[ced]["nombre"])
        print("habitacion: ", huespedes[ced]["habitacion"])
    else:
        print("Huesped no encontrado")

def total_cedula():
    for ced in sorted(huespedes):
        print("cedula: ", ced)
        print("nombre: ", huespedes[ced]["nombre"])
        print("Habitacion: ", huespedes[ced]["habitacion"])

def total_llegada():
    for ced in Ollegada:
        if ced in huespedes:
            print("cedula: ", ced)
            print("nombre: ", huespedes[ced]["nombre"])
            print("habitacion: ", huespedes[ced]["habitacion"])

def hab_disponibles():
    ocup = [h["habitacion"] for h in huespedes.values()]
    print("habitaciones disponibles: ")
    for habi in habitaciones:
        if habi not in ocup:
            print(habi)

def hab_ocupadas():
    print("habitaciones ocupadas: ")
    for h in huespedes.values():
        print(h["habitacion"])

while True:
    print("     MENU HOTEL     ")
    print("1. Registrar huesped")
    print("2. Retirar huesped")
    print("3. consulta individual")
    print("4. total por cedula")
    print("5. total por oren de llegada")
    print("6. habitaciones disponibles")
    print("7. habitaciones ocupadas")
    print("8. salir")

    opcion = input("seleccione una opcion (1 - 8): ")

    if opcion == "1":
        registrar_huesped()
    elif opcion == "2":
        salida_huesped()
    elif opcion == "3": 
        consulta_individual()
    elif opcion == "4": 
        total_cedula()
    elif opcion == "5":
        total_llegada()
    elif opcion == "6": 
        hab_disponibles()
    elif opcion == "7":
        hab_ocupadas()
    elif opcion == "8":
        print("saliendo...")
        break
    else:
        print("seleccione una opcion entre 1 y 8")

