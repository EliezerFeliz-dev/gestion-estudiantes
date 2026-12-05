
class Estudiante:
    def __init__(self, nombre, edad, carrera, matricula, calificaciones = None):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera
        self.matricula = matricula
        self.calificaciones = calificaciones if calificaciones is not None else []
      
    def agregar_calificacion(self, calificacion):
        self.calificaciones.append(calificacion)
    
    def calcular_promedio(self):
        if not self.calificaciones:
            return 0
        return sum(self.calificaciones) / len(self.calificaciones)
    
    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")
        print(f"Carrera: {self.carrera}")
        print(f"Matrícula: {self.matricula}")
        print(f"Calificaciones: {self.calificaciones}")
        print(f"Promedio: {self.calcular_promedio()}")

class GestionDeEstudiantes:
    def __init__(self):
        self.estudiantes = {}
    
    def agregar_estudiante(self, estudiante):
        if estudiante.matricula in self.estudiantes:
            print("El estudiante ya está registrado.")
            return
        self.estudiantes[estudiante.matricula] = estudiante
    
    def buscar_estudiante(self, matricula):
        return self.estudiantes.get(matricula)
    
    def mostrar_estudiantes(self):
        if not self.estudiantes:
            print("No hay estudiantes registrados.")
            return
        for estudiante in self.estudiantes.values():
            estudiante.mostrar_informacion()
            print("--------------------")
    
sistema = GestionDeEstudiantes()




while True:
    print("1. Agregar calificacion")
    print("2. buscar estudiante")
    print("3. Mostrar todos los estudiantes")
    print("4. agregar estudiante")
    print("5. sacar promedio")
    print("6. Salir")
    opcion = input("selecciona una opcion de la lista:")
    
    if opcion == "1":
        matricula_estudiante = input("Ingrese la matrícula del estudiante al que desea agregar una calificación: ")
        if matricula_estudiante not in sistema.estudiantes:
            print("Estudiante no encontrado.")
            continue
        estudiante = sistema.buscar_estudiante(matricula_estudiante)
        try:
            calificacion_nueva = float(input("ingrese la calificacion que deseas agregar: "))
            estudiante.agregar_calificacion(calificacion_nueva)
        except ValueError:
            print("Calificación inválida. Por favor, ingrese un número.")
            
    elif opcion == "2":
        matricula_estudiante = input("Ingrese la matrícula del estudiante que desea buscar: ")
        if matricula_estudiante not in sistema.estudiantes:
            print("Estudiante no encontrado.")
            continue
        estudiante = sistema.buscar_estudiante(matricula_estudiante)
        if estudiante:
            estudiante.mostrar_informacion()
        else:
            print("Estudiante no encontrado.")
            
    elif opcion == "3":
        sistema.mostrar_estudiantes()
    
    elif opcion == "4":
        
        nombre = input("Ingrese el nombre del estudiante: ")
        try:
            edad = int(input("Ingrese la edad del estudiante: "))
        except ValueError:
            print("Edad inválida. Por favor, ingrese un número.")
            continue
        carrera = input("Ingrese la carrera del estudiante: ")
        matricula = input("Ingrese la matrícula del estudiante: ")
        nuevo_estudiante = Estudiante(nombre, edad, carrera, matricula)
        sistema.agregar_estudiante(nuevo_estudiante)
        
    elif opcion == "5":
        matricula_estudiante = input("Ingrese la matrícula del estudiante para calcular su promedio: ")
        if matricula_estudiante not in sistema.estudiantes:
            print("Estudiante no encontrado.")
            continue
        estudiante = sistema.buscar_estudiante(matricula_estudiante)
        promedio = estudiante.calcular_promedio()
        print(f"El promedio del estudiante {estudiante.nombre} es: {promedio}")
    
    elif opcion == "6":
        print("Saliendo del programa...")
        break
    
    else:
        print("Selecciona un numero de la lista")
        


