import funciones.logica 
def mostrar_menu(pacientes):
    """
    Muestra un menu para llamar funciones
        1-Cargar pacientes
        2-Mostrar todos los pacientes
        3-Buscar paciente por numero de historia clinica
        4-Ordenar pacientes por historia clinica(en orden ascendente)
        5-Mostrar paciente con mas dias de internacion
        6-Mostrar paciente con menos dias de internacion
        7-Promedio de internacion de todos los pacientes
        8-Eliminar al ultimo Paciente
        9-Salir")

    argumentos:
    pacientes(list)->lista con los datos de pacientes 

    retorno:
    str->"Salistes del programa"


    """
    ingreso = False
    print("\n1-Cargar pacientes\n2-Mostrar todos los pacientes.\n3-Buscar paciente por numero de historia clinica.\n4-Ordenar pacientes por historia clinica(en orden ascendente)\n5-Mostrar paciente con mas dias de internacion\n6-Mostrar paciente con menos dias de internacion\n7-Promedio de internacion de todos los pacientes\n8-Eliminar al ultimo Paciente\n9-Salir")
    
    while not ingreso:
        opcion = input("\n\nIngrese numero de opcion: ")
        if opcion == "1":
            print(funciones.logica.cargar_pacientes(pacientes))
        elif opcion == "9":
            break
        elif len(pacientes) < 1:
            print("---INGRESE PACIENTES PARA ELEJIR UNA OPCION---")
        elif opcion == "2":
            print(funciones.logica.mostrar_lista_pacientes(pacientes))
        elif opcion == "3":
            print(funciones.logica.buscar_numero_paciente(pacientes))
        elif opcion == "4":
            print(funciones.logica.ordenar_paciente_numero(pacientes))
        elif opcion == "5":
            print(funciones.logica.buscar_pacientes_mas_dias(pacientes))
        elif opcion == "6":
            print(funciones.logica.buscar_pacientes_menos_dias(pacientes))
        elif opcion == "7":
            print(funciones.logica.promedio_dias_internados(pacientes))
        elif opcion == "8":
            print(funciones.logica.eliminar_elemento(pacientes))
    return "saliste del programa"