## Datos estáticos

### correlativas.sql

Define las correlatividades entre materias de la carrera. Cada registro en la tabla `correlativa` indica que para cursar una materia (`id_materia`), es necesario haber aprobado previamente otra materia (`id_materia_correlativa`).
Esto permite modelar los requisitos académicos entre asignaturas, asegurando el orden lógico en el avance curricular.

### datos-basicos.sql

Carga los datos iniciales y de referencia para la simulación académica:

* Inserta una facultad y sus autoridades.
* Crea una carrera de ejemplo.
* Agrega 20 profesores con datos ficticios.
* Inserta 30 materias distribuidas en 5 años y 2 cuatrimestres por año, asignando profesores a cada una.
* Añade algunas materias extra para simular correlativas o materias electivas.

Este archivo es fundamental para poblar las tablas principales antes de simular historias académicas.

### estudiantes.sql

Contiene el procedimiento almacenado `insertar_estudiantes`, que genera automáticamente 1000 estudiantes ficticios con datos variados (nombre, apellido, localidad, email, fecha de nacimiento y promedio).
Cada estudiante es insertado en la tabla `estudiante` y vinculado a la carrera en la tabla `carrera_estudiante`.
Permite poblar rápidamente la base de datos con una cohorte de estudiantes para pruebas y simulación.
