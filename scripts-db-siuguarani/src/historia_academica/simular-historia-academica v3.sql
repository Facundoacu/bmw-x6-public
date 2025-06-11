DELIMITER $$

DROP PROCEDURE IF EXISTS simular_historia_academicav3;

CREATE PROCEDURE simular_historia_academicav3()
BEGIN
  DECLARE est_lu INT;
  DECLARE anio INT;
  DECLARE cuatrimestre INT;
  DECLARE freeze_prob FLOAT;

  DECLARE done INT DEFAULT FALSE;

  -- Cursor para recorrer estudiantes
  DECLARE cur CURSOR FOR SELECT LU FROM estudiante ORDER BY LU LIMIT 1000;
  DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE;

  -- Tabla temporal para materias aprobadas y cursadas sin final
  DROP TABLE IF EXISTS materias_aprobadas;
  CREATE TABLE materias_aprobadas (
    id_materia INT PRIMARY KEY
  );

  DROP TABLE IF EXISTS materias_con_cursada_aprobada;
  CREATE TABLE materias_con_cursada_aprobada (
    id_materia INT PRIMARY KEY,
    id_cursa INT,
    nota_cursada INT,
    id_profesor INT
  );

  OPEN cur;

  estudiante_loop: LOOP
    FETCH cur INTO est_lu;
    IF done THEN
      LEAVE estudiante_loop;
    END IF;

    DELETE FROM materias_aprobadas;
    DELETE FROM materias_con_cursada_aprobada;

    SET anio = FLOOR(2018 + RAND() * 4);  -- 2018 a 2022 inclusive

    SET cuatrimestre = 1;
    SET @cuatrimestres_cursados = 0;
    anio_loop: WHILE anio <= 2025  DO

      -- Probabilidad de año sabatico
      SET freeze_prob = RAND();
      IF freeze_prob < 0.03 THEN
        SET anio = anio + 1;
        ITERATE anio_loop; -- Vamos al siguiente anio.
      END IF;

      SET @fechaInicioCuatrimestre = makedate(anio, IF(cuatrimestre = 1, 60, 240));
      SET @fechaFinCuatrimestre = makedate(anio, IF(cuatrimestre = 1, 150, 300));

      -- Calcular probabilidad de deserción según cuatrimestres cursados efectivos
      SET @desert_prob = calcular_probabilidad_desercion(@cuatrimestres_cursados);

      -- Ver si deserta
      IF RAND() < @desert_prob THEN
        ITERATE estudiante_loop; -- Vamos al siguiente estudiante.
      END IF;

      -- Si no deserta, entonces sí incrementa el cuatrimestre cursado efectivo
      SET @cuatrimestres_cursados = @cuatrimestres_cursados + 1;

      CALL insertar_cursadas_cuatrimestre(est_lu, cuatrimestre);
      CALL evaluar_cursadas(est_lu);
      CALL rendir_finales(est_lu);

      SET cuatrimestre = cuatrimestre + 1;
      IF cuatrimestre > 2 THEN
        SET cuatrimestre = 1;
        SET anio = anio + 1;
      END IF;
    END WHILE;
  END LOOP;

  CLOSE cur;
END$$

DELIMITER ;