def cargar_pacientes(pacientes: list) -> list:
    """
    pide la cantidad de pacientes a cargar y muestra los datos de los pacientes.

    argumentos:
    pacientes(list)-> lista donde se guarda los datos de los pacientes

    retorna:
    pacientes(list)-> lista con los datos de los paciente/s cargado/s
    """
    cantidad = int(input("\n¿Cuantos pacientes quiere ingresar?: "))
    for i in range(cantidad):
        numero = input("\nIngrese el Número de historia clínica: ")
        nombre = input("\nIngrese el Nombre del paciente: ")
        edad = int(input("\nIngrese la Edad del paciente: "))
        diagnostico = input("\nIngrese el Diagnóstico: ")
        dias = int(input("\nIngrese la Cantidad de días de internación: "))
        pacientes += [[numero, nombre, edad, diagnostico, dias]]
    return pacientes

def mostrar_lista_pacientes(pacientes: list) -> list:
    """
    Muestra la lista de los pacientes.

    argumentos:
    pacientes(list)-> lista con los datos de pacientes

    retorna:
    paciente(list)-> imprime los datos de pacientes
    """
    for i in range(len(pacientes)):
        print(pacientes[i])

def buscar_numero_paciente(pacientes: list) -> list:
    """
    Busca a un paciente por su numero de historia clinica

    argumentos:
    pacientes(list)->lista con los datos de pacientes

    retorno:
    pacientes(list)->lista con los datos del paciente
    """
    numero = int(input("\ningrese el numero del paciente a buscar: "))

    for i in range(len(pacientes)):
        for j in range(len(pacientes)):
            if pacientes[i][0] == numero:
                resultado = pacientes[i]
                return resultado
    else:
        return "El paciente no existe..."

def ordenar_paciente_numero(pacientes: list) -> list:
    """
    ordena la lista de pacientes por el numero de historial clinico

    agumentos:
    pasientes(list)->lista con los datos de pacientes

    retorno:
    pasientes(list)-> Lista con los pacientes ordenados de forma ascendente 
    """
    n = len(pacientes)
    
    for i in range(n - 1):
        for j in range(n - 1):
            if pacientes[i][0] < pacientes[i + 1][0]:
                aux = pacientes[i + 1][0]
                pacientes[i + 1][0] = pacientes[i][0]
                pacientes[i][0] = aux
    return pacientes

def buscar_pacientes_mas_dias(pacientes: list) -> list:
    """
    busca al paciete con mas dias de internado

    argumentos:
    pacientes(list)->lista con los datos de pacientes 

    retorno:
    pacientes(list)->lista con el paciente con mas dias internado
    """
    dia_max = float('-inf')
    fila_max = []

    for i in range(len(pacientes)):
        for j in range(len(pacientes)):
            if pacientes[i][4] > dia_max:
                dia_max = pacientes[i][4]
                fila_max = pacientes[i]
    return fila_max

def buscar_pacientes_menos_dias(pacientes: list) -> list:
    """
    busca al paciete con menos dias de internado

    argumentos:
    pacientes(list)->lista con los datos de pacientes 
    conador(int)->cuenta la cantidad de pacientes con mas de cinco dias de internado

    retorno:
    pacientes(list)->numero de pacientes con menos dias internado
    """
    dia_min = float('inf')
    fila_min = []

    for i in range(len(pacientes)):
        for j in range(len(pacientes)):
            if pacientes[i][4] < dia_min:
                dia_min = pacientes[i][4]
                fila_min = pacientes[i]
    return fila_min

def contar_pacientes_con_dias_mayor_a_valor(pacientes: list) -> list:
    """
    Cuenta cuantos pacientes hay con mas de cinco dias internados
    argumentos:
    pacientes(list)->lista con los datos de pacientes 
    
    retorno:
    conador(int)->la cantidad de pacientes que hay con mas de cinco dias internados
    """
    DIAS = 5
    contador = 0
    for i in range(len(pacientes)):
        for j in range(len(pacientes)):
            if pacientes[i][4] > DIAS:
                contador += 1
                mensaje = f"La cantidad de pacientes que fueron internados mas de cinco dias son: {contador}"
    return mensaje

def promedio_dias_internados(pacientes:list) -> list:
    """
    calcula el promedio de días de internación de todos los pacientes
    argumentos:
    pacientes(list)->pacientes(list)->lista con los datos de pacientes 
    suma(int)->suma de los dias de internacion
    promedio(float)->promedio de dias de internacion
    retorno:
    promedio(float)->promedio de dias de internacion
    """
    suma = 0
    for i in range(len(pacientes)):
        suma += pacientes[i][4]
    
    promedio = suma / len(pacientes)
    mensaje = f"el promedio es: {promedio}"
    return mensaje













"""
def eliminar_elemento(matriz, valor, columna):
    for i in range(len(matriz)):
        if matriz[i][columna] == valor:
            del matriz[i]
    return matriz

def vaciar_lista(lista):
    lista[:] = []
    return lista
"""
