# Control de Inventario y Reabastecimiento de Artículos

## Universidad Nacional Abierta y a Distancia (UNAD)

- **Escuela:** Ciencias Básicas, Tecnología e Ingeniería (ECBTI).
- **Curso:** Fundamentos de Programación.
- **Código del curso:** 213022.
- **Actividad:** Fase 5 - Evaluación Final POA.
- **Problema:** 3 - Control de Inventario y Reabastecimiento de Artículos.

---

## Descripción del proyecto

Este proyecto consiste en desarrollar una solución básica de programación en Python para controlar el inventario de una serie de artículos y determinar cuáles necesitan ser reabastecidos.

El programa utiliza una matriz para almacenar la información de cada artículo, incluyendo su código, nombre, stock actual y stock mínimo requerido.

Mediante una función de cálculo y estructuras de control, se determina automáticamente la cantidad exacta de unidades que deben solicitarse para cada artículo.

## Objetivo

Implementar una solución de programación que permita identificar las necesidades de reabastecimiento de un inventario, aplicando conceptos fundamentales de programación como matrices, funciones, estructuras condicionales y ciclos de repetición.

## Requisitos funcionales

El programa cumple con los siguientes requisitos:

- Crear una matriz con al menos cinco artículos.
- Almacenar el código, nombre, stock actual y stock mínimo requerido de cada artículo.
- Implementar una función para calcular la cantidad de unidades que deben solicitarse.
- Aplicar las condiciones establecidas para determinar las necesidades de reabastecimiento.
- Mostrar el nombre de cada artículo y la cantidad exacta que debe solicitarse.

## Lógica de negocio

El cálculo de reabastecimiento se realiza mediante las siguientes condiciones:

1. Si el stock actual es menor que el stock mínimo requerido, la cantidad a solicitar corresponde a la diferencia entre ambos valores.

   **Fórmula:**

   `Cantidad a pedir = Stock mínimo requerido - Stock actual`

2. Si el stock actual es mayor o igual al stock mínimo requerido, la cantidad a solicitar será cero.

## Estructura del proyecto

```text
Control-Inventario/
│
├── control_inventario.py
└── README.md
```

## Tecnologías utilizadas

- **Lenguaje de programación:** Python.
- **Paradigma:** Programación estructurada.
- **Entorno de desarrollo:** Compatible con Visual Studio Code, IDLE y otros editores de Python.

## Conceptos de programación aplicados

- **Matrices:** almacenamiento de los registros del inventario.
- **Funciones:** separación de la lógica de cálculo y el procesamiento de los artículos.
- **Condicionales (`if`):** evaluación de los niveles de inventario.
- **Ciclos de repetición (`for`):** recorrido de los registros de la matriz.
- **Salida de datos (`print`):** presentación de los resultados en consola.

## Ejemplo de ejecución

Al ejecutar el programa, se obtiene el siguiente resultado:

```text
=================================================================
           INFORME DE REABASTECIMIENTO DE INVENTARIO
=================================================================
Artículo: Cuaderno A4
Cantidad a solicitar: 8 unidades
-----------------------------------------------------------------
Artículo: Bolígrafo Azul
Cantidad a solicitar: 0 unidades
-----------------------------------------------------------------
Artículo: Resaltador Amarillo
Cantidad a solicitar: 10 unidades
-----------------------------------------------------------------
Artículo: Carpeta de Archivo
Cantidad a solicitar: 0 unidades
-----------------------------------------------------------------
Artículo: Cinta Adhesiva
Cantidad a solicitar: 8 unidades
-----------------------------------------------------------------
```

## Ejecución del programa

Para ejecutar el proyecto localmente, sigue estos pasos:

1. Clonar o descargar este repositorio.
2. Abrir la carpeta del proyecto en un editor de código.
3. Verificar que Python esté instalado en el equipo.
4. Abrir una terminal en la carpeta del proyecto.
5. Ejecutar el siguiente comando:

```bash
python control_inventario.py
```

## Autor

**Estudiante:** Gabriel Rangel Caricote

**Universidad Nacional Abierta y a Distancia (UNAD)**

**Curso:** Fundamentos de Programación - 213022.

**Grupo:** 1034

---