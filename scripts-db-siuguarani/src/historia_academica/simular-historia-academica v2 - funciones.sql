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
END;
DROP FUNCTION IF EXISTS calcular_probabilidad_desercion;

-- Probabilidad de desertar según cuatrimestre acumulado
CREATE FUNCTION calcular_probabilidad_desercion(cuat_acum INT)
RETURNS FLOAT
DETERMINISTIC
BEGIN
  RETURN CASE cuat_acum
    WHEN 1 THEN 0.05
    WHEN 2 THEN 0.02
    WHEN 3 THEN 0.01
    WHEN 4 THEN 0.01
    WHEN 5 THEN 0.02
    WHEN 6 THEN 0.10
    ELSE 0.02
  END;
END;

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
          SELECT id_materia FROM materias_con_cursada_aprobada
        )
    )
    AND NOT EXISTS (
      SELECT 1 FROM materias_con_cursada_aprobada mc WHERE mc.id_materia = m.id_materia
    );
END;

CREATE  PROCEDURE evaluar_cursadas(
    IN p_est_lu INT
)
BEGIN
  DECLARE done2 BOOLEAN DEFAULT FALSE;
  DECLARE cursada_id INT;
  DECLARE materia_id INT;
  DECLARE profesor_id INT;

  DECLARE nota_cursada INT;
  DECLARE promociona BOOLEAN;
  DECLARE aprobo BOOLEAN;
  DECLARE examen_id INT;
  DECLARE fail_prob FLOAT;

  DECLARE cur2 CURSOR FOR
    SELECT c.id_cursada, c.id_materia, m.id_profesor
    FROM cursa c
    JOIN materia m ON c.id_materia = m.id_materia
    WHERE c.id_estudiante = p_est_lu AND c.fin IS NULL;

  DECLARE CONTINUE HANDLER FOR NOT FOUND SET done2 = TRUE;

  OPEN cur2;
  SET done2 = FALSE;

  cursada_loop: LOOP
    FETCH cur2 INTO cursada_id, materia_id, profesor_id;
    IF done2 THEN
      LEAVE cursada_loop;
    END IF;

    SET fail_prob = calcular_probabilidad_desaprobacion(materia_id, profesor_id);
    SET aprobo = FALSE;
  IF profesor_id IS NULL THEN
    SELECT id_profesor INTO profesor_id
    FROM materia
    WHERE id_materia = materia_id
    LIMIT 1;
  END IF;

    IF RAND() < fail_prob THEN
      -- No aprueba
      UPDATE cursa SET fin = @fechaFinCuatrimestre WHERE id_cursada = cursada_id;
      INSERT INTO examen (id_materia, id_profesor, fecha, turno_mesa, nota)
      VALUES (materia_id, profesor_id, @fechaFinCuatrimestre, 'Cursada', 2);
      SET examen_id = LAST_INSERT_ID();

      INSERT INTO historia_academica (id_estudiante, id_materia, id_cursa, promocion, id_examen, nota_cursada)
      VALUES (p_est_lu, materia_id, cursada_id, 0, examen_id, 2);
    ELSE
      -- Aprueba
      SET aprobo = TRUE;
      SET nota_cursada = FLOOR(4 + RAND() * 4);
      SET promociona = IF(nota_cursada >= 7 AND RAND() > 0.3, 1, 0);

      INSERT INTO examen (id_materia, id_profesor, fecha, turno_mesa, nota)
      VALUES (materia_id, profesor_id, @fechaFinCuatrimestre, 'Cursada', nota_cursada);
      SET examen_id = LAST_INSERT_ID();

      INSERT INTO historia_academica (id_estudiante, id_materia, id_cursa, nota_cursada, promocion, id_examen)
      VALUES (p_est_lu, materia_id, cursada_id, nota_cursada, promociona, examen_id);

      UPDATE cursa SET fin = @fechaFinCuatrimestre WHERE id_cursada = cursada_id;

      IF promociona = 1 THEN
        INSERT IGNORE INTO materias_aprobadas (id_materia) VALUES (materia_id);
      ELSE
        INSERT IGNORE INTO materias_con_cursada_aprobada (id_materia, id_cursa, nota_cursada, id_profesor)
        VALUES (materia_id, cursada_id, nota_cursada, profesor_id);
      END IF;

      CALL generar_encuesta(profesor_id, materia_id, aprobo);
    END IF;

  END LOOP;

  CLOSE cur2;
END;

CREATE PROCEDURE rendir_finales(
    IN p_est_lu INT
)
BEGIN
  DECLARE done3 BOOLEAN DEFAULT FALSE;
  DECLARE mat_final_id INT;
  DECLARE mat_final_cursa INT;
  DECLARE mat_final_prof INT;
  DECLARE mat_final_nota_cursada INT;

  DECLARE cur3 CURSOR FOR 
  SELECT id_materia, id_cursa, id_profesor, nota_cursada FROM materias_con_cursada_aprobada;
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
      VALUES (p_est_lu, mat_final_id, null, null, 0, @id_examen);
      IF @nota_final >= 4 THEN
        INSERT IGNORE INTO materias_aprobadas (id_materia) VALUES (mat_final_id);
        DELETE FROM materias_con_cursada_aprobada WHERE id_materia = mat_final_id;
      END IF;
    END IF;
  END LOOP;

  CLOSE cur3;
END;


CREATE PROCEDURE `generar_encuesta`(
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
    DECLARE texto VARCHAR(255);
    DECLARE encuesta_neutra INT DEFAULT 3;

    -- Listas de textos (puedes expandirlas)
    DECLARE textos_negativos TEXT DEFAULT 'No aprendí nada|El profesor fue muy poco claro|Me sentí frustrado|No me sentí acompañado|La materia fue un caos|No entendí los temas|Me sentí perdido|No hubo respeto|No se cumplían los horarios|Hubo muchas quejas|Me sentí desmotivado|No hubo asistencia|No se resolvieron dudas|El ambiente fue tenso|No hubo empatía|Me sentí ignorado|No hubo interés|No se respetó el tiempo|No hubo apoyo|Me sentí solo|La experiencia fue decepcionante';
    DECLARE textos_positivos TEXT DEFAULT 'Aprendí mucho|El profesor fue excelente|Me sentí motivado|Hubo mucho acompañamiento|La materia fue clara|Entendí todos los temas|Me sentí contenido|Hubo mucho respeto|Se cumplían los horarios|Hubo pocas quejas|Me sentí inspirado|Hubo buena asistencia|Se resolvieron dudas|El ambiente fue ameno|Hubo empatía|Me sentí escuchado|Hubo interés|Se respetó el tiempo|Hubo apoyo|Me sentí parte|La experiencia fue enriquecedora';
    DECLARE textos_neutros TEXT DEFAULT 'La materia fue normal|El profesor fue correcto|No tengo mucho para decir|Fue una experiencia regular|No hubo nada destacable|No me sentí ni bien ni mal|Hubo respeto suficiente|Los horarios fueron aceptables|Hubo algunas quejas|No me sentí especialmente motivado|La asistencia fue normal|Se resolvieron algunas dudas|El ambiente fue neutro|Hubo algo de empatía|Me sentí indiferente|Hubo interés moderado|El tiempo fue suficiente|Hubo algo de apoyo|Me sentí neutral|No hubo grandes problemas|Nada fuera de lo común';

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

    -- Determinar la tendencia de las valoraciones
    IF valoracion_academica <= 2 AND respeto <= 2 AND asistencia <= 2 AND puntualidad <= 2 THEN
        -- Negativo
        SET texto = ELT(FLOOR(1 + RAND() * 20),
            SUBSTRING_INDEX(textos_negativos, '|', 1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_negativos, '|', 2), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_negativos, '|', 3), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_negativos, '|', 4), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_negativos, '|', 5), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_negativos, '|', 6), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_negativos, '|', 7), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_negativos, '|', 8), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_negativos, '|', 9), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_negativos, '|', 10), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_negativos, '|', 11), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_negativos, '|', 12), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_negativos, '|', 13), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_negativos, '|', 14), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_negativos, '|', 15), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_negativos, '|', 16), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_negativos, '|', 17), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_negativos, '|', 18), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_negativos, '|', 19), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_negativos, '|', 20), '|', -1)
        );
    ELSEIF valoracion_academica >= 4 AND respeto >= 4 AND asistencia >= 4 AND puntualidad >= 4 THEN
        -- Positivo
        SET texto = ELT(FLOOR(1 + RAND() * 20),
            SUBSTRING_INDEX(textos_positivos, '|', 1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_positivos, '|', 2), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_positivos, '|', 3), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_positivos, '|', 4), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_positivos, '|', 5), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_positivos, '|', 6), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_positivos, '|', 7), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_positivos, '|', 8), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_positivos, '|', 9), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_positivos, '|', 10), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_positivos, '|', 11), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_positivos, '|', 12), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_positivos, '|', 13), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_positivos, '|', 14), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_positivos, '|', 15), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_positivos, '|', 16), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_positivos, '|', 17), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_positivos, '|', 18), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_positivos, '|', 19), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_positivos, '|', 20), '|', -1)
        );
    ELSE
        -- Neutro
        SET texto = ELT(FLOOR(1 + RAND() * 20),
            SUBSTRING_INDEX(textos_neutros, '|', 1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_neutros, '|', 2), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_neutros, '|', 3), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_neutros, '|', 4), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_neutros, '|', 5), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_neutros, '|', 6), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_neutros, '|', 7), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_neutros, '|', 8), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_neutros, '|', 9), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_neutros, '|', 10), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_neutros, '|', 11), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_neutros, '|', 12), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_neutros, '|', 13), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_neutros, '|', 14), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_neutros, '|', 15), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_neutros, '|', 16), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_neutros, '|', 17), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_neutros, '|', 18), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_neutros, '|', 19), '|', -1),
            SUBSTRING_INDEX(SUBSTRING_INDEX(textos_neutros, '|', 20), '|', -1)
        );
    END IF;

    INSERT INTO encuesta(
        id_materia, id_profesor, valoracion_academica, respeto, asistencia, puntualidad, quejas, texto
    ) VALUES (
        p_id_materia, p_id_profesor, valoracion_academica, respeto, asistencia, puntualidad, quejas, texto
    );
END$$

DELIMITER ;
