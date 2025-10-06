class Persona:
    
    def __init__(self, nombre: str, edad: int):
        
        if not nombre.replace(" ", "").isalpha():
            raise ValueError ("Solo se admiten letras en el nombre.")
        self.nombre = nombre.title()
        
        self.edad = edad
        if edad < 15:
            raise ValueError ("No se admiten estudiantes menores de 15 años.")

    def __str__(self):
        
        return f"Hola, soy {self.nombre} y tengo {self.edad}."


class Estudiante(Persona):
    
    def __init__(self, nombre: str, edad: int, nota: float):
        
        super().__init__(nombre, edad)
        
        if not 0 <= nota <= 5:
            raise ValueError ("La nota debe estar entre 0 y 5.")
        self.__nota = nota

    @property
    def nota(self):
        
        return self.__nota

    @nota.setter
    def nota(self, nueva_nota):
        
        if not 0 <= nueva_nota <= 5:
            raise ValueError ("La nueva nota debe estar entre 0 y 5.")
        self.__nota = nueva_nota

    def __str__(self):
        
        return super().__str__() + f" y mi nota es {self.__nota:.1f}." 


class Profesor(Persona):
    
    def __init__(self, nombre: str, edad: int, materia: str):
        
        super().__init__(nombre, edad)
        self.materia = materia

    def __str__(self):
        
        return f"El profesor {self.nombre} esta dando {self.materia}."


class Curso:
    
    def __init__(self, nombre: str):
        
        self.nombre = nombre.strip().title()
        self.lista_estudiantes: list[Estudiante] = []
        self.lista_profesores: list[Profesor] = []

    def agregar_estudiante(self, estudiante):
        
        if not isinstance(estudiante, Estudiante):
            raise TypeError ("Solo se pueden agregar estudiantes.")
        
        for est in self.lista_estudiantes:
            if est.nombre.lower() == estudiante.nombre.lower():
                raise ValueError ("El estudiante ya esta en la lista")
        
        self.lista_estudiantes.append(estudiante)

    def agregar_profesor(self, profesor):
        
        if not isinstance(profesor, Profesor):
            raise TypeError ("Solo se pueden agregar docentes.")
        
        for prof in self.lista_profesores:
            if prof.nombre.lower() == profesor.nombre.lower():
                raise ValueError ("El docente ya esta en la lista.")
        
        self.lista_profesores.append(profesor)

    def mostrar_estudiantes(self):
        
        if not self.lista_estudiantes:
            print("No hay estudiantes en el curso.")
            return
        
        print(f"estudiantes en {self.nombre}:")
        for est in self.lista_estudiantes:
            print(est)

    def mostrar_profesores(self):
        
        if not self.lista_profesores:
            print("No hay profesores en el curso.")
            return
        
        print(f"profesores en {self.nombre}:")
        for prf in self.lista_profesores:
            print(prf)

    def promedio_notas(self):
        
        if len(self.lista_estudiantes) == 0:
            print("No hay estudiantes en el curso.")
            return 0
        
        total = sum(est.nota for est in self.lista_estudiantes)
        return total / len(self.lista_estudiantes)

    def mostrar_mayores_de_edad(self):
        
        mayores = [est for est in self.lista_estudiantes if est.edad >= 18]

        if not mayores:
            print("No hay estudiantes mayores de edad.")
            return
        
        print(f"Estudiantes mayores de edad en {self.nombre}:")
        for est in mayores:
            print(est) 