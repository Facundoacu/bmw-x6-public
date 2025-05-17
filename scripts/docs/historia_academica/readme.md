# Documentación: Simulación de Historia Académica

**Archivo principal:** simular-historia-academica v3.sql

## Descripción general

Este archivo contiene el procedimiento principal `simular_historia_academicav3` y funciones/procedimientos auxiliares para simular la trayectoria académica de estudiantes en una carrera universitaria. El algoritmo recorre estudiantes, simula cursadas, aprobaciones, recursadas, finales y encuestas docentes, permitiendo modificar parámetros para ajustar el comportamiento de la simulación.

## Procedimiento principal: simular_historia_academicav3

### Descripción

Simula la historia académica de hasta 100 estudiantes, generando sus cursadas, finales y encuestas para cada cuatrimestre desde un año inicial aleatorio hasta 2025.

**IMPORTANTE:** Se debería ajustar la cantidad de estudiantes en función de cuántos se carguen a la tabla.

### Variables principales

* `est_lu`: Legajo único del estudiante.
* `anio`: Año académico actual del estudiante.
* `cuatrimestre`: Cuatrimestre actual (1 o 2).
* `freeze_prob`: Probabilidad de que el estudiante tome un año sabático.
* `@cuatrimestres_cursados`: Cuatrimestres efectivos cursados por el estudiante (afecta la deserción).
* `@fechaInicioCuatrimestre`: Fecha de inicio del cuatrimestre.
* `@fechaFinCuatrimestre`: Fecha de fin del cuatrimestre.
* `@desert_prob`: Probabilidad de deserción calculada para el estudiante.

### Estructura del algoritmo

1.  **Inicialización:**
    * Crea tablas temporales para materias aprobadas y materias con cursada aprobada.
    * Abre un cursor para recorrer hasta 100 estudiantes.
2.  **Por cada estudiante:**
    * Elimina datos temporales previos.
    * Asigna un año inicial aleatorio y cuatrimestre 1.
    * Inicializa el contador de cuatrimestres cursados.
3.  **Por cada cuatrimestre hasta 2025:**
    * Simula año sabático con probabilidad `freeze_prob`.
    * Calcula fechas de inicio y fin de cuatrimestre.
    * Calcula probabilidad de deserción y simula si el estudiante abandona.
    * Si sigue, incrementa cuatrimestres cursados.
    * Llama a los procedimientos auxiliares:
        * `insertar_cursadas_cuatrimestre`
        * `evaluar_cursadas`
        * `rendir_finales`
    * Avanza cuatrimestre y año según corresponda.
4.  **Cierre:**
    * Cierra el cursor de estudiantes.

### Parámetros y variables modificables

* **Año inicial:**

    ```sql
    SET anio = FLOOR(2018 + RAND() * 6);
    ```

    Puedes cambiar el rango para simular cohortes de otros años.
* **Probabilidad de año sabático:**

    ```sql
    IF freeze_prob < 0.03 THEN ...
    ```

    Modifica `0.03` para ajustar la frecuencia de años sabáticos.
* **Probabilidad de deserción:** Definida en la función `calcular_probabilidad_desercion`.
* **Cantidad de estudiantes:**

    ```sql
    SELECT LU FROM estudiante ORDER BY LU LIMIT 100;
    ```

    Cambia el `LIMIT` para simular más o menos estudiantes.

## Función: calcular_probabilidad_desaprobacion

### Descripción

Calcula la probabilidad de desaprobar una materia según el ID de materia y el profesor.

### Parámetros

* `mat_id`: ID de la materia.
* `id_profesor`: ID del profesor.

### Lógica

Asigna una probabilidad base según la materia.

Suma un impacto adicional según el profesor.

### Modificable

Puedes ajustar los valores en el `CASE` para cada materia y profesor para calibrar la dificultad.

## Función: calcular_probabilidad_desercion

### Descripción

Devuelve la probabilidad de deserción según la cantidad de cuatrimestres cursados.

### Parámetros

* `cuat_acum`: Cuatrimestres acumulados.

### Lógica

Devuelve un valor fijo según el número de cuatrimestres.

### Modificable

Cambia los valores del `CASE` para ajustar la tasa de deserción en cada etapa.

## Procedimiento: insertar_cursadas_cuatrimestre

### Descripción

Inserta en la tabla `cursa` las materias que el estudiante puede cursar en el cuatrimestre actual, considerando correlatividades y materias ya aprobadas.

### Parámetros

* `p_est_lu`: Legajo del estudiante.
* `p_cuatrimestre`: Número de cuatrimestre (1 o 2).

### Lógica

Selecciona materias habilitadas para cursar y las inserta en la tabla `cursa`.

## Procedimiento: evaluar_cursadas

### Descripción

Evalúa el resultado de cada cursada del cuatrimestre para el estudiante, simulando si aprueba, promociona o recursa, y genera la encuesta docente.

### Parámetros

* `p_est_lu`: Legajo del estudiante.

### Lógica

Para cada cursada activa:

* Calcula probabilidad de desaprobación.
* Si desaprueba: registra recursada.
* Si aprueba: asigna nota, determina si promociona, registra en historia académica y actualiza tablas temporales.
* Llama a `generar_encuesta` para simular la encuesta docente.

### Variables internas

* `@fail_prob`: Probabilidad de desaprobar la materia.
* `@aprobo`: Si aprobó la materia.
* `@nota_cursada`: Nota obtenida en la cursada.
* `@promociona`: Si promocionó la materia.

## Procedimiento: rendir_finales

### Descripción

Simula el intento de rendir finales para materias con cursada aprobada pero sin final.

### Parámetros

* `p_est_lu`: Legajo del estudiante.

### Lógica

Para cada materia pendiente de final:

* Calcula probabilidad de desaprobación (más difícil que la cursada).
* Si aprueba, registra nota y elimina de pendientes.
* Si no aprueba, permanece en la lista para futuros intentos.

### Variables internas

* `@fail_prob`: Probabilidad de desaprobar el final.
* `@nota_final`: Nota obtenida en el final.

## Función/Procedimiento: generar_encuesta

### Descripción

Simula la generación de una encuesta docente para una materia y profesor, con resultados influenciados por si el estudiante aprobó o no.

### Parámetros

* `p_id_profesor`: ID del profesor.
* `p_id_materia`: ID de la materia.
* `p_aprobado`: Booleano, indica si el estudiante aprobó.

### Lógica

* Si no aprobó: mayor probabilidad de valoraciones bajas y quejas.
* Si aprobó: mayor probabilidad de valoraciones neutras o altas y pocas quejas.
* Inserta los resultados en la tabla `encuesta`.

### Modificable

Cambia las probabilidades y rangos de valores para ajustar el comportamiento de las encuestas.

## Consideraciones generales

* **Tablas temporales:** `materias_aprobadas` y `materias_con_cursada_aprobada` se recrean para cada estudiante, permitiendo simular el avance individual.
* **Variables globales:** Variables como `@fechaInicioCuatrimestre`, `@fechaFinCuatrimestre`, `@cuatrimestres_cursados` se usan para compartir información entre procedimientos.
* **Ajuste de dificultad y comportamiento:** Modifica las funciones de probabilidad y los parámetros de los procedimientos para calibrar la simulación según tus necesidades.
