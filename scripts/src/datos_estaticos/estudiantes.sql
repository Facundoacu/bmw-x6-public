DELIMITER $$

DROP PROCEDURE IF EXISTS insertar_estudiantes $$
CREATE PROCEDURE insertar_estudiantes()
BEGIN
  DECLARE i INT DEFAULT 0;
  DECLARE base_lu INT DEFAULT 100000;
  DECLARE base_dni INT DEFAULT 30000000;
  DECLARE nombres TEXT;
  DECLARE apellidos TEXT;
  DECLARE localidades TEXT;
  DECLARE nombre_sel VARCHAR(50);
  DECLARE apellido_sel VARCHAR(50);
  DECLARE localidad_sel VARCHAR(50);
  DECLARE email VARCHAR(255);
  DECLARE fecha_nac DATE;
  DECLARE promedio INT;

  SET nombres = 'Juan,Ana,Carlos,Lucía,Pedro,Sofía,Diego,María,Andrés,Julieta';
  SET apellidos = 'González,Pérez,Ramírez,Suárez,López,Alonso,Ferreyra,Bustos,Cabrera,Domínguez';
  SET localidades = 'Córdoba,Rosario,Mendoza,Salta,Neuquén,Resistencia,San Luis,Paraná,Tandil,Formosa';

  WHILE i < 1000 DO
    -- Selección aleatoria de nombre, apellido y localidad
    SET nombre_sel = ELT(FLOOR(1 + RAND() * 10), 'Juan','Ana','Carlos','Lucía','Pedro','Sofía','Diego','María','Andrés','Julieta');
    SET apellido_sel = ELT(FLOOR(1 + RAND() * 10), 'González','Pérez','Ramírez','Suárez','López','Alonso','Ferreyra','Bustos','Cabrera','Domínguez');
    SET localidad_sel = ELT(FLOOR(1 + RAND() * 10), 'Córdoba','Rosario','Mendoza','Salta','Neuquén','Resistencia','San Luis','Paraná','Tandil','Formosa');
    
    SET email = LOWER(CONCAT(nombre_sel, '.', apellido_sel, i, '@alumnos.fi.edu.ar'));
    SET fecha_nac = DATE_ADD('1995-01-01', INTERVAL FLOOR(RAND() * 3650) DAY); -- entre 1995 y 2005
    SET promedio = FLOOR(6 + RAND() * 5); -- entre 6 y 10

    INSERT INTO estudiante (LU, dni, apellido, nombre, e_mail, fecha_nacimiento, loc_origen)
    VALUES (base_lu + i, base_dni + i, apellido_sel, nombre_sel, email, fecha_nac, localidad_sel);

    INSERT INTO carrera_estudiante (id_carrera, id_estudiante, promedio)
    VALUES (1, base_lu + i, promedio);

    SET i = i + 1;
  END WHILE;
END $$

DELIMITER ;

-- Ejecutar:
CALL insertar_estudiantes();