# Lista para guardar usuarios
usuarios = []

# Función para registrar usuario
def registrar():
    print("\n--- REGISTRO ---")
    nombre = input("Nombre: ")
    correo = input("Correo: ")
    password = input("Contraseña: ")
    consumo = int(input("Consumo energético: "))

    usuario = {
        "nombre": nombre,
        "correo": correo,
        "password": password,
        "consumo": consumo
    }

    usuarios.append(usuario)
    print("Usuario registrado correctamente\n")


# Función para login
def login():
    intentos = 0

    while intentos < 3:
        print("\n--- LOGIN ---")
        correo = input("Correo: ")
        password = input("Contraseña: ")

        for usuario in usuarios:
            if usuario["correo"] == correo and usuario["password"] == password:
                print("Login exitoso\n")
                return True

        intentos += 1
        print("Credenciales incorrectas")
        print("Intentos:", intentos)

    print("Demasiados intentos fallidos")
    return False


# Función para gestionar usuarios
def gestionar_usuarios():
    if len(usuarios) == 0:
        print("No hay usuarios registrados")
        return

    # ordenar por consumo
    lista_ordenada = sorted(usuarios, key=lambda x: x["consumo"])

    print("\n--- LISTA DE USUARIOS ORDENADOS POR CONSUMO ---")
    for u in lista_ordenada:
        print(u["nombre"], "-", u["consumo"], "kWh")


# Menú principal
def menu():
    while True:
        print("\n--- MENÚ ---")
        print("1. Gestionar usuarios")
        print("2. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            gestionar_usuarios()
        elif opcion == "2":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida")


# Programa principal
print("Bienvenido al sistema")

while True:
    print("\n¿Qué desea hacer?")
    print("1. Registrarse")
    print("2. Login")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        registrar()

    elif opcion == "2":
        acceso = login()
        if acceso:
            menu()
            break