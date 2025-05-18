# Pasos para crear y poblar la base de datos del Guarani 🚀

A continuación, se detallan los pasos para configurar el entorno y ejecutar la simulación de historia académica:

---

## 1. Creación del Esquema de Base de Datos 🧱

Primero, es necesario establecer la estructura de la base de datos.

* Ejecutar el script: [esquema-bmw-v2.sql](src/esquema/esquema-bmw-v2.sql)

---

## 2. Carga de Datos Estáticos 📚


Una vez creado el esquema, se procederá a cargar los datos fundamentales del sistema. Estos datos incluyen información sobre:
* Profesores
* Materias
* Correlatividades
* Carreras
* Etc.

* Ejecutar los scripts de [datos estáticos](src/datos_estaticos) correspondientes.

---

## 3. Definición del Algoritmo de Simulación ⚙️

Con los datos base cargados, el siguiente paso es definir la lógica de la simulación.

* Ejecutar los scripts de [historia_academica](src/historia_academica). Estos scripts contienen el algoritmo de simulación y sus funciones asociadas.

---

## 4. Ejecución de la Simulación 🏁

Finalmente, con todo el entorno preparado, se puede invocar el procedimiento para simular la historia académica.

* Invocar el procedimiento almacenado: `CALL simular_historia_academicav3();`

---
