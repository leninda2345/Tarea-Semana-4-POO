
# Tarea Semana 4
## Organizacion modular de un proyecto Python aplicando POO

**Estudiante:** [Escribir nombre completo]

**Asignatura:** Programacion Orientada a Objetos

**Actividad:** Sistema de gestion de restaurante.

## Descripcion del proyecto

El presente proyecto consiste en desarrollar un sistema
basico de gestion de restaurante utilizando el lenguaje
de programacion Python y los principios de la Programacion
Orientada a Objetos.

El sistema permite representar un restaurante mediante
clases que facilitan el registro y la administracion de
productos y clientes. Ademas, el proyecto esta organizado
en diferentes modulos para mantener el codigo ordenado
y facilitar su comprension.

## Clases desarrolladas

### 1. Clase Producto

Representa los productos disponibles en el restaurante.
Contiene los atributos nombre, categoria y precio.
Tambien incluye metodos para mostrar su informacion
y representar el objeto mediante __str__().

### 2. Clase Cliente

Representa a los clientes del restaurante.
Contiene los atributos nombre, identificacion y telefono.
Permite mostrar la informacion de cada cliente mediante
sus metodos correspondientes.

### 3. Clase Restaurante

Se encarga de administrar los productos y clientes.
Permite agregar productos, registrar clientes y mostrar
la informacion almacenada en sus respectivas listas.

## Estructura del proyecto

restaurante_app/
|
|-- modelos/
|   |-- producto.py
|   |-- cliente.py
|
|-- servicios/
|   |-- restaurante.py
|
|-- main.py

README.md

## Reflexion

Mediante el desarrollo de esta actividad pude comprender
la importancia de organizar un proyecto de Python mediante
modulos y clases.

La modularizacion permite separar las responsabilidades
de cada parte del programa, haciendo que el codigo sea
mas ordenado, facil de comprender y mantener.

Asimismo, la utilizacion de clases y objetos permite
representar elementos del mundo real, mientras que las
importaciones facilitan la comunicacion entre diferentes
archivos.

En conclusion, aplicar estos conceptos ayuda a desarrollar
programas mejor estructurados y facilita la incorporacion
de nuevas funcionalidades en el futuro.

## Lenguaje utilizado

Python 3

## Entorno de desarrollo

Visual Studio Code
