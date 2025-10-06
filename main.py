from clases import Persona, Estudiante, Profesor, Curso

curso_python = Curso("curso_python")

while True:

    print("Bienvenido al sistema de gestion de cursos.")
    print("Opciones: ")
    print("1. Agregar estudiante.")
    print("2. Mostrar estudiantes.")
    print("3. Obtener nota de un estudiante.")
    print("4. Cambiar nota de un estudiante.")
    print("5. Agregar profesor.")
    print("6. Mostrar profesores.")
    print("7. Mostrar promedio de notas.")
    print("8. Mostrar estudiantes mayores de edad.")
    print("9. Salir")

    try:
        opcion = int(input("Que desea hacer?: "))
    except ValueError:
        print("Debe ingresar un numero valido.")
        continue

    if opcion == 1:

        estudiante = Estudiante(nombre= input("Cual es el nombre del estudiante?: "), edad= int(input("Cual es la edad del estudiante?: ")), nota= float(input("Cual es la nota del estudiante?: ")))
        curso_python.agregar_estudiante(estudiante) 
        print(f"Estudiante {estudiante.nombre} agregado correctamente.")


    elif opcion == 2:

        curso_python.mostrar_estudiantes()

    elif opcion == 3:

        estudiante = input("Cual es el nombre del estudiante?: ")
        if not estudiante.replace(" ", "").isalpha():
            raise ValueError ("El estudiante solo puede contener letras.")
        
        for est in curso_python.lista_estudiantes:
            if est.nombre.lower() == estudiante.lower():
                print(f"La nota de {est.nombre} es {est.nota}") 
                break
        else:
            print("Estudiante no encontrado.")

    elif opcion == 4:

        estudiante = input("Cual es el estudiante a cambiar la nota?: ")
        if not estudiante.replace(" ", "").isalpha():
            raise ValueError ("El estudiante solo puede contener letras.")
            
        for est in curso_python.lista_estudiantes:
            if est.nombre.lower() == estudiante.lower():
                nueva_nota = float(input("Cual es la nueva nota del estudiante"))
                est.nota = nueva_nota
                print("Nota cambiada.")
                break
        else:
            print("Estudiante no encontrado.")
        

    elif opcion == 5:

        profesor = Profesor(nombre= str(input("Cual es el nombre del profesor?: ")), edad= int(input("Cual es la edad del profesor?: ")), materia= str(input("Cual es la materia que da el profesor?: ")))
        curso_python.agregar_profesor(profesor)
        print(f"Docente {profesor.nombre} agregado correctamente.")


    elif opcion == 6:

        curso_python.mostrar_profesores()

    elif opcion == 7:

        prom = curso_python.promedio_notas()
        if prom is not None:
            print(f"El promedio de notas es: {prom:.2f}")


    elif opcion == 8:

        curso_python.mostrar_mayores_de_edad()

    elif opcion == 9:

        print("===sesion terminada===")
        break

    else:

        print("Opcion no disponible.")