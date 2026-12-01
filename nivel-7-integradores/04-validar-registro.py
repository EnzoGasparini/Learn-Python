# Validar registro

"""

Usa: funciones que devuelven True o False, lista de errores, condicionales
DATOS
Un formulario de registro pide cuatro datos: usuario, email, contraseña y edad.
REGLAS
• Usuario válido: de 4 a 12 caracteres y solo letras y números.
• Email válido: tiene exactamente una @, no empieza con @ y tiene un punto en la parte que
viene después de la @.listo
• Contraseña válida: al menos 8 caracteres, un número y una mayúscula.listo
• Edad válida: entre 18 y 99.listo
• Cada validación va en su propia función, que devuelve True o False.
QUÉ MUESTRA
Todos los errores encontrados juntos, no solo el primero: "Usuario inválido", "Email inválido",
"Contraseña débil" o "Edad no permitida". Si no hay ninguno: "Registro exitoso".
"""


def validacion_usuario(usuario):
    return (usuario.isalnum() and len(usuario) >= 4 and len(usuario) <= 12)


def comprobacion_emails(email):
    if email.count("@") == 1 and not email.startswith("@"):
        posicion = email.find("@")
        if "." in email[posicion + 1:] and ".." not in email[posicion + 1:]:
            return True
        else:
            return False
    else:
        return False


def pass_valida(password):
    return len(password) >= 8 and any(c.isdigit() for c in password) and any(c.isupper() for c in password)


def validacion_edad(edad):
    return edad >= 18 and edad <= 99

lista_de_errores = []

nombre_input = input("1. Ingrese su nombre de usuario: ")
email_input = input("2. Ingrese su email de usuario: ")
pass_input = input("3. Ingrese su password de usuario: ")
while True:
    try:
        edad_input = int(input("4. Ingrese su edad de usuario: "))
        break
    except ValueError:
        print("La edad debe ingresarse con números")

if validacion_usuario(nombre_input) == False:
    lista_de_errores.append("Usuario inválido")

if comprobacion_emails(email_input) == False:
    lista_de_errores.append("Email inválido")

if pass_valida(pass_input) == False:
    lista_de_errores.append("Contraseña débil")

if validacion_edad(edad_input) == False:
    lista_de_errores.append("Edad no permitida")


usuario = validacion_usuario(nombre_input)
email = comprobacion_emails(email_input)
password = pass_valida(pass_input)
edad = validacion_edad(edad_input)

if not usuario or not email or not password or not edad:
    for error in lista_de_errores:
        print(error)

if usuario and email and password and edad:
    print("Registro exitoso")
