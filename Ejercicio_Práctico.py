"""
Integrantes:
July Dufay Torres Castellanos
Marlon Jesus Hernandez Gomez 
Gabriel David Morales Gonzalez

#Una universidad quiere desarrollar un pequeño programa en Python que permita registrar estudiantes y evaluar su estado académico de forma simple desde la terminal.
"""

def registrar_estudiante():
    print("\n--- Registrar un nuevo estudiante ---")
    
    while True:
        nombre = input("Ingresa el nombre del estudiante: ").strip()
        if nombre: 
            break
        print("Error: El espacio no puede estar vacío, ingresa un nombre por favor.")
    
    while True:
        try:
            edad = int(input("Ingresa la edad: "))
            if edad > 0:
                break
            print("Error: La edad debe ser mayor que 0.")
        except ValueError:
            print("Error: Ingresa un número que sea válido para la edad.")
    
    while True:
        try:
            nota1 = float(input("Ingresa la nota 1 (0-5): "))
            if 0 <= nota1 <= 5:
                break
            print("Error: La nota debe estar entre 0 y 5.")
        except ValueError:
            print("Error: Ingresa un número que sea válido.")
    
    while True:
        try:
            nota2 = float(input("Ingresa la nota 2 (0-5): "))
            if 0 <= nota2 <= 5:
                break
            print("Error: La nota debe estar entre 0 y 5.")
        except ValueError:
            print("Error: Ingresa un número que sea válido.")
    
    while True:
        try:
            nota3 = float(input("Ingresa la nota 3 (0-5): "))
            if 0 <= nota3 <= 5:
                break
            print("Error: La nota debe estar entre 0 y 5.")
        except ValueError:
            print("Error: Ingresa un número que sea válido.")
    
    return (nombre, edad, nota1, nota2, nota3)


def calcular_promedio(n1, n2, n3):
    promedio = (n1 + n2 + n3) / 3
    return round(promedio, 2)


def evaluar_estado(promedio):
    if promedio >= 4.0:
        return "Aprobado"
    elif promedio >= 3.0:
        return "En recuperación"
    else:
        return "Reprobado"


def mostrar_menu():
    print("\n===== SISTEMA DE ESTUDIANTES =====")
    print("1. Registrar estudiante")
    print("2. Salir")
    print("=" * 35)


def main():
    estudiantes = []  
    
    print("===== SISTEMA DE EVALUACIÓN DE ESTUDIANTES =====\n")
    
    while True:
        mostrar_menu()
        opcion = input("Seleccionea una opción (1 o 2): ").strip()
        
        if opcion == "1":
            nombre, edad, nota1, nota2, nota3 = registrar_estudiante()
            
            promedio = calcular_promedio(nota1, nota2, nota3)
            
            estado = evaluar_estado(promedio)
            
            print(f"\n--- Resultado del estudiante ---")
            print(f"Nombre: {nombre}")
            print(f"Edad: {edad}")
            print(f"Notas: {nota1}, {nota2}, {nota3}")
            print(f"Promedio del estudiante: {promedio}")
            print(f"Estado académico: {estado}")
            
            estudiantes.append({
                "nombre": nombre,
                "edad": edad,
                "notas": [nota1, nota2, nota3],
                "promedio": promedio,
                "estado": estado
            })
            
        elif opcion == "2":
            print("\n===== RESUMEN FINAL =====")
            print(f"Total de estudiantes registrados: {len(estudiantes)}")
            
            if estudiantes:
                suma_promedios = sum(est["promedio"] for est in estudiantes)
                promedio_general = round(suma_promedios / len(estudiantes), 2)
                print(f"Promedio general del grupo: {promedio_general}")
                
                print("\n--- Lista de estudiantes registrados ---")
                for i, est in enumerate(estudiantes, 1):
                    print(f"{i}. {est['nombre']} - Promedio: {est['promedio']} - Estado: {est['estado']}")
            else:
                print("No se registró ningún estudiante.")
            
            print("\n¡Gracias por usar el sistema! Adiós.\n")
            break
        
        else:
            print("Error: La opción no es válida, por favor ingresa 1 o 2")

if __name__ == "__main__":
    main()
