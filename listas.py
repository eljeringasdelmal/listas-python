frutas = ["Manzana","Banana","Melon","Mango","Maracuya"]
print(frutas)

alumnos = ["Juan","Pedro","Carlitos","Kevin","Brayan"]
for alumno in alumnos:
    print(alumno)
#aqui termina la lista de alumnos
print("------------------------------")
print("frutas")
for i in range(3):
    print(frutas[i])
#aqui termina la lista de frutas
#agrega un elemento nuevo a la lista
alumnos.append("Jeringas")
alumnos.insert(0,"Kimberly")
#agregar muchos elementos
alumnos.extend(["Lupita","Kiko"])
print("-------Nuevos elementos--------")
for alumno in alumnos:
    print(alumno)

alumnos.remove("Pedro")
print("-------Lista sin Pedro--------")
for alumno in alumnos:
    print(alumno)

print("-------Lista sin Kevin usando posicion--------")
reprobado = alumnos.pop(3)
for alumno in alumnos:
    print(alumno)
print("---------------")
print("El alumno reproabado es "+reprobado)    