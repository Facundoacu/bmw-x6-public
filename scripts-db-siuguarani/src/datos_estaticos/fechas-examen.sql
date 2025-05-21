DELIMITER $$
drop procedure if exists generar_fechas_examen $$
CREATE PROCEDURE generar_fechas_examen()
BEGIN
    DECLARE done INT DEFAULT 0;
    DECLARE id_mat INT;
    DECLARE fecha_base DATE;
    DECLARE fecha_examen DATETIME;
    DECLARE turno VARCHAR(20);
    DECLARE hora INT;
    DECLARE aula VARCHAR(45);
    DECLARE profesor INT;
    DECLARE i INT;

    -- Curso para recorrer materias
    DECLARE cur CURSOR FOR 
        SELECT id_materia FROM materia;
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = 1;

    -- Fechas base (inicio de cada semana de examen)
    SET @fechas_base := '2025-02-03,2025-03-03,2025-03-10,2025-06-09,2025-06-16,2025-06-23,2025-07-07,2025-07-14,2025-07-21';

    SET i = 1;
    WHILE i <= 9 DO
        SET fecha_base = STR_TO_DATE(SUBSTRING_INDEX(SUBSTRING_INDEX(@fechas_base, ',', i), ',', -1), '%Y-%m-%d');

        -- Recorremos materias
        OPEN cur;
        read_loop: LOOP
            FETCH cur INTO id_mat;
            IF done THEN
                LEAVE read_loop;
            END IF;

            -- Día aleatorio (lunes a viernes)
            SET @dia_offset = FLOOR(RAND() * 5);
            SET @fecha_dia = DATE_ADD(fecha_base, INTERVAL @dia_offset DAY);

            -- Turno y hora
            SET turno = IF(RAND() < 0.5, 'mañana', 'tarde');
            SET hora = CASE 
                          WHEN turno = 'mañana' THEN FLOOR(8 + (RAND() * 4))
                          ELSE FLOOR(13 + (RAND() * 4))
                       END;
            SET fecha_examen = TIMESTAMP(@fecha_dia, MAKETIME(hora, 0, 0));

            -- Aula aleatoria
            SET aula = ELT(FLOOR(1 + (RAND() * 10)), 
                           'Exa 1', 'Exa 2', 'Exa 3', 'Exa 4', 
                           'Comunes 1 Aula 1', 'Comunes 1 Aula 2', 'Comunes 1 Aula 3',
                           'Comunes 2 Aula 1', 'Comunes 2 Aula 2', 'Comunes 2 Aula 3');

            -- Selección del profesor
			 -- Preferentemente el jefe, si existe. Si no, elijo un jtp o ayudante.
		            SET profesor = (
                SELECT id_profesor
                FROM dicta
                WHERE id_materia = id_mat
                  AND (
                    (rol = 'jefe' AND RAND() < 0.75) OR 
                    (rol != 'jefe' AND RAND() >= 0.75)
                  )
                ORDER BY 
                    CASE 
                        WHEN rol = 'jefe' THEN 1
                        WHEN rol = 'jtp' THEN 2
                        ELSE 3
                    END,
                    RAND()
                LIMIT 1
            );

            -- Insertar examen si se encontró profesor
            IF profesor IS NOT NULL THEN
                INSERT INTO fecha_examen (fecha, id_materia, turno_mesa, id_profesor, aula)
                VALUES (fecha_examen, id_mat, turno, profesor, aula);
            END IF;

        END LOOP;
        CLOSE cur;
        SET done = 0;

        SET i = i + 1;
    END WHILE;
END $$

DELIMITER ;

call generar_fechas_examen();

