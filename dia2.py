# Las variables se utilizan para almacenar, organizar y manipular información.
# Un ejemplo es cuando se necesita almacenar datos de usuarios, como nombre, edad, correos, cedulas, etc.

"""
Basicamente es como tener una caja donde se guarda un objeto.

- Una caja llamada nombre contiene un nombre (Iván por ejemplo).
- Una caja llamada edad contiene una edad (un numero).
- Una caja llamada ciudad contiene una ciudad (Bogotá por ejemplo).

En progremación se utiliza un concepto similar.

Una variable es un nombre que se utiliza para referirse a un valor almacenado durante la ejecución de un programa.
"""

# Por ejemplo:

nombre = "Iván"
edad = 22
ciudad = "Bogotá"

"""
Aqui basicamente esta lo siguiente:

Variable     Dato almacenado
nombre       "Iván"
edad         22
ciudad       "Bogotá"

El simbolo = representa una operación de asignación. Se le esta asignando un valor a una variable.

Entonces se esta asociando la varibale nombre con el valor "Iván".
"""

# Algo importante; En Python no es importante declarar previamente el tipo de dato de una variable.
# Python determina el tipo de dato a partir del valor que se asigna. Esto se conoce como tipado dinámico.

"""
¿Cómo se crea una variable?

La estructura básica es:

nombre_variable = valor:
"""

# Por ejemplo:

producto = "Computador"
precio = 2500000
cantidad = 3

"""
Aquí se tiene

- Producto = Almacena un texto.
- Precio = Alamacena un número entero.
- Cantidad = Almacena otro número entero.
"""

# Despues se pueden utilizar las variables posteriormente:

print(producto)
print(precio)
print(cantidad)

# Cuando se escribe 'producto' por ejemplo dentro de print(), no se colocan las comillas.
# Esto se hace porque se quiere mostrar el dato de la variable, no el texto literal.

"""
Principales tipos de datos en Python:

# Enteros (int).

Son números que no tienen una parte decimal. Por ejemplo:

edad = 22
cantidad = 3
temperatura = -5

Otros ejemplos seria: 0, 100, -20, 1500, etc.

# Decimales (float)

Representan números que tienen una parte decimal. Por ejemplo:

precio = 19.99
estatura = 1.75
temperatura = 36.5

# Cadenas de texto (string - str)

Se utilizan para almarecar caracteres, palabras, frases y otros contenidos textuales. Por ejemplo:

nombre = "Iván"
ciudad = "Bogotá"   
profesion = "Ingeniero de sistemas"

Se pueden utilizar comillas dobles o simples.

nombre = "Iván"
apellido = 'Lobatón'

Las dos formas son correctas.

# Booleanos (bool)

Representan valores logicos, los cuales pueden ser:

verdadero = true
falso = false

activo = true
eliminado = false

Se utilizan principalmente para representar estados y tomar decisiones dentro de programas. Por ejemplo:

- ¿El usuario esta activo?
- ¿La contraseña es correcta?
- ¿El producto está disponible?
"""
