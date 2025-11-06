# sirve para hacer comentarios de una linea
"""titulo
ergbwg
wergewgewrrg
wegrerwgewrg
"""

#print("Bienvenido a python") # Hola mundo

#nombre de variable = valor
#string variables texto
#texto= "esto es un texto"
# enteros int 1,2,3,-1
#numero = 1
#decimales float 10.2
#numero2 = 2.5
#booleanos true o false
#estado = True

# print equivale a mostrar()
"""print(texto)
print(numero)
print(numero2)
print(estado)"""

# concatenar es unir multiples variables en una sola linea
"""nombre ="cesar"
Apellido ="Villacis"""
#1 forma de concatenar o unir valores
#print(nombre,Apellido)
#2 utilizar formato
#print(f"mi nombre es {nombre} {Apellido}")

"""normativas para variables
no pueden empezar con numero ej 1nombre
no puedes tener espacio o simbolos ej nombre y apellido, N$nombre
en lugar de los espacios se puede colocar guion bajo
coocar un nombre que haga atribucion numero ="perro"""

#crear 3 variables nombrecompleto, edad, cedula
#imprimir hola soy nombrecompleto mi edad edad y mi cedula es

nombre= "Cesar villacis"
edad= 28
cedula = "0926032236"
print(f"hola mi nombres es {nombre}, mi edad es {edad}, y mi numero de cedula es {cedula}")
print("Hola mi nombre es", nombre, "mi edad es", edad, "mi cedula es", cedula)

#herramientas o metodos
#escribe la variable.metodo()

palabra= "computadora"
print (palabra.upper()) #convierte todo a mayusculas
print(palabra.find('a')) # me va a dar la posicion de la letra A
correo = "cesar@gmail.com"
print(correo.endswith('@hotmail.com')) # devuelve verdadero si terina en el parametro caso contrario falso
print(palabra.count('a')) # cuenta el elemento
frase="estoy aprendiendo python, me gusta python"
print(frase.replace('python','javascript')) # reemplaza una palabra o caracter

#slicing fraccion o tomar una porcion
print(palabra[5:]) # python es una lengua no inclusivo
