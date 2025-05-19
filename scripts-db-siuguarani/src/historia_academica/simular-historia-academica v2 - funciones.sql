DELIMITER $$
DROP FUNCTION IF EXISTS calcular_probabilidad_desaprobacion;

CREATE FUNCTION calcular_probabilidad_desaprobacion(mat_id INT, id_profesor INT)
RETURNS FLOAT
DETERMINISTIC
BEGIN
  DECLARE prob_base FLOAT;
  DECLARE impacto_prof FLOAT;

  SET prob_base = CASE mat_id
    WHEN 2 THEN 0.25
    WHEN 4 THEN 0.15
    WHEN 8 THEN 0.18
    WHEN 22 THEN 0.22
    WHEN 23 THEN 0.20
    ELSE 0.08
  END;

  SET impacto_prof = CASE id_profesor
    WHEN 101 THEN 0.05
    WHEN 105 THEN 0.10
    WHEN 110 THEN 0.03
    ELSE 0
  END;

  RETURN prob_base + impacto_prof;
END$$
DROP FUNCTION IF EXISTS calcular_probabilidad_desercion;

-- Probabilidad de desertar según cuatrimestre acumulado
CREATE FUNCTION calcular_probabilidad_desercion(cuat_acum INT)
RETURNS FLOAT
DETERMINISTIC
BEGIN
  RETURN CASE cuat_acum
    WHEN 1 THEN 0.10
    WHEN 2 THEN 0.05
    WHEN 3 THEN 0.05
    WHEN 4 THEN 0.02
    WHEN 5 THEN 0.04
    WHEN 6 THEN 0.10
    ELSE 0.03
  END;
END$$

CREATE PROCEDURE insertar_cursadas_cuatrimestre(
    IN p_est_lu INT,
    IN p_cuatrimestre INT
)
BEGIN
  INSERT INTO cursa (id_estudiante, id_materia, inicio, fin)
  SELECT p_est_lu, m.id_materia, @fechaInicioCuatrimestre, NULL
  FROM materia m
  WHERE m.cuatrimestre = p_cuatrimestre
    AND NOT EXISTS (
      SELECT 1 FROM materias_aprobadas ma WHERE ma.id_materia = m.id_materia
    )
    AND NOT EXISTS (
      SELECT 1
      FROM correlativa c
      WHERE c.id_materia = m.id_materia
        AND c.id_materia_correlativa NOT IN (
          SELECT id_materia FROM materias_aprobadas
        )
    )
    AND NOT EXISTS (
      SELECT 1 FROM materias_con_cursada_aprobada mc WHERE mc.id_materia = m.id_materia
    );
END$$

CREATE PROCEDURE evaluar_cursadas(
    IN p_est_lu INT
)
BEGIN
  DECLARE done2 BOOLEAN DEFAULT FALSE;
  DECLARE mat_id INT;
  DECLARE id_cursada_actual INT;
  DECLARE id_profesor_materia INT;

  DECLARE cur2 CURSOR FOR
    SELECT id_cursada, id_materia, id_profesor_materia
    FROM cursa
    WHERE id_estudiante = p_est_lu AND fin IS NULL;

  DECLARE CONTINUE HANDLER FOR NOT FOUND SET done2 = TRUE;

  SET done2 = FALSE;
  OPEN cur2;

  materia_loop: LOOP
    FETCH cur2 INTO id_cursada_actual, mat_id, id_profesor_materia;
    IF done2 THEN
      LEAVE materia_loop;
    END IF;

    SET @fail_prob = calcular_probabilidad_desaprobacion(mat_id, id_profesor_materia);
    SET @aprobo = false;
    IF RAND() < @fail_prob THEN
      UPDATE cursa SET fin = @fechaFinCuatrimestre WHERE id_cursada = id_cursada_actual;
      INSERT INTO examen (id_materia, id_profesor, fecha, turno_mesa, nota)
      VALUES (mat_id, id_profesor_materia, @fechaFinCuatrimestre, 'Cursada', 2);
      SET @id_examen = LAST_INSERT_ID();
      INSERT INTO historia_academica (id_estudiante, id_materia, id_cursa, promocion, id_examen)
      VALUES (p_est_lu, mat_id, id_cursada_actual, 0, @id_examen);
    ELSE
      SET @aprobo = true;
      SET @nota_cursada = FLOOR(4 + RAND() * 4);
      SET @promociona = IF(@nota_cursada >= 7 AND RAND() > 0.3, 1, 0);
      INSERT INTO examen (id_materia, id_profesor, fecha, turno_mesa, nota)
      VALUES (mat_id, id_profesor_materia, @fechaFinCuatrimestre, 'Cursada', @nota_cursada);
      SET @id_examen = LAST_INSERT_ID();
      INSERT INTO historia_academica (id_estudiante, id_materia, id_cursa, nota_cursada, promocion, id_examen)
      VALUES (p_est_lu, mat_id, id_cursada_actual, @nota_cursada, @promociona, @id_examen);
      UPDATE cursa SET fin = @fechaFinCuatrimestre WHERE id_cursada = id_cursada_actual;
      IF @promociona = 1 THEN
        INSERT IGNORE INTO materias_aprobadas (id_materia) VALUES (mat_id);
      ELSE
        INSERT IGNORE INTO materias_con_cursada_aprobada (id_materia, id_cursa, nota_cursada, id_profesor)
        VALUES (mat_id, id_cursada_actual, @nota_cursada, id_profesor_materia);
      END IF;
    END IF;
    CALL generar_encuesta(id_profesor_materia, mat_id, @aprobo);
  END LOOP;
  CLOSE cur2;
END$$

CREATE PROCEDURE rendir_finales(
    IN p_est_lu INT
)
BEGIN
  DECLARE done3 BOOLEAN DEFAULT FALSE;
  DECLARE mat_final_id INT;
  DECLARE mat_final_cursa INT;
  DECLARE mat_final_prof INT;
  DECLARE mat_final_nota_cursada INT;

  DECLARE cur3 CURSOR FOR SELECT id_materia, id_cursa, id_profesor, nota_cursada FROM materias_con_cursada_aprobada;
  DECLARE CONTINUE HANDLER FOR NOT FOUND SET done3 = TRUE;

  OPEN cur3;
  SET done3 = FALSE;

  finales_loop: LOOP
    FETCH cur3 INTO mat_final_id, mat_final_cursa, mat_final_prof, mat_final_nota_cursada;
    IF done3 THEN
      LEAVE finales_loop;
    END IF;

    SET @fail_prob = calcular_probabilidad_desaprobacion(mat_final_id, mat_final_prof) + 0.05;
    IF RAND() < @fail_prob  THEN
      SET @nota_final = FLOOR(4 + RAND() * 6);
      INSERT INTO examen (id_materia, id_profesor, fecha, turno_mesa, nota)
      VALUES (mat_final_id, mat_final_prof, @fechaFinCuatrimestre, 'Final', @nota_final);
      SET @id_examen = LAST_INSERT_ID();
      INSERT INTO historia_academica (id_estudiante, id_materia, id_cursa, nota_cursada, promocion, id_examen)
      VALUES (p_est_lu, mat_final_id, mat_final_cursa, mat_final_nota_cursada, 0, @id_examen);
      IF @nota_final >= 4 THEN
        INSERT IGNORE INTO materias_aprobadas (id_materia) VALUES (mat_final_id);
        DELETE FROM materias_con_cursada_aprobada WHERE id_materia = mat_final_id;
      END IF;
    END IF;
  END LOOP;

  CLOSE cur3;
END$$

create  PROCEDURE `generar_encuesta`(
    p_id_profesor INT,
    p_id_materia INT,
    p_aprobado BOOL
)
    DETERMINISTIC
BEGIN
    DECLARE valoracion_academica INT;
    DECLARE respeto INT;
    DECLARE asistencia INT;
    DECLARE puntualidad INT;
    DECLARE quejas INT;

    DECLARE encuesta_neutra INT DEFAULT 3;

    IF p_aprobado = 0 THEN
        -- Más probabilidad de valores bajos y quejas altas
        SET valoracion_academica = IF(RAND() < 0.6, FLOOR(RAND() * 3), encuesta_neutra);
        SET respeto = IF(RAND() < 0.6, FLOOR(RAND() * 3), encuesta_neutra);
        SET asistencia = IF(RAND() < 0.6, FLOOR(RAND() * 3), encuesta_neutra);
        SET puntualidad = IF(RAND() < 0.6, FLOOR(RAND() * 3), encuesta_neutra);
        SET quejas = IF(RAND() < 0.6, FLOOR(2 + RAND() * 4), 0);
    ELSE
        -- Alta probabilidad de valores neutros o buenos, pocas quejas
        SET valoracion_academica = IF(RAND() < 0.7, encuesta_neutra, FLOOR(3 + RAND() * 3));
        SET respeto = IF(RAND() < 0.7, encuesta_neutra, FLOOR(3 + RAND() * 3));
        SET asistencia = IF(RAND() < 0.7, encuesta_neutra, FLOOR(3 + RAND() * 3));
        SET puntualidad = IF(RAND() < 0.7, encuesta_neutra, FLOOR(3 + RAND() * 3));
        SET quejas = IF(RAND() < 0.9, 0, FLOOR(RAND() * 2));
    END IF;

    INSERT INTO encuesta(
        id_materia, id_profesor, valoracion_academica, respeto, asistencia, puntualidad, quejas
    ) VALUES (
        p_id_materia, p_id_profesor, valoracion_academica, respeto, asistencia, puntualidad, quejas
    );

    
END$$





DELIMITER ;
