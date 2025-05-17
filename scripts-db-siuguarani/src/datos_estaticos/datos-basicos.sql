-- 1. FACULTAD
INSERT INTO facultad (nombre, dir_sede)
VALUES ('Facultad de Ingeniería', 'Av. Siempre Viva 742');

-- 2. AUTORIDAD
INSERT INTO autoridad (id_facultad, cargo)
VALUES 
(1, 'Decano'),
(1, 'Secretario Académico');

-- 3. CARRERA
INSERT INTO carrera (id_facultad, nombre, duracion)
VALUES 
(1, 'Ingeniería en Sistemas', 5);

-- 4. PROFESORES (20 docentes de ejemplo)
INSERT INTO profesor (apell, nombre, fecha_nac, e_mail, antiguedad)
VALUES 
('Gómez', 'Laura', '1975-05-12', 'laura.gomez@fi.edu.ar', 20),
('Pérez', 'Carlos', '1980-08-25', 'carlos.perez@fi.edu.ar', 15),
('Martínez', 'Ana', '1983-02-18', 'ana.martinez@fi.edu.ar', 10),
('Rodríguez', 'Jorge', '1990-10-10', 'jorge.rodriguez@fi.edu.ar', 5),
('Fernández', 'María', '1978-03-22', 'maria.fernandez@fi.edu.ar', 18),
('López', 'Pedro', '1982-11-03', 'pedro.lopez@fi.edu.ar', 14),
('Sánchez', 'Lucía', '1985-01-19', 'lucia.sanchez@fi.edu.ar', 12),
('Ramírez', 'Héctor', '1979-07-07', 'hector.ramirez@fi.edu.ar', 17),
('Torres', 'Mónica', '1988-06-30', 'monica.torres@fi.edu.ar', 8),
('Ruiz', 'Andrés', '1984-09-14', 'andres.ruiz@fi.edu.ar', 11),
('Alvarez', 'Sofía', '1981-12-01', 'sofia.alvarez@fi.edu.ar', 16),
('Moreno', 'Julián', '1977-04-20', 'julian.moreno@fi.edu.ar', 22),
('Herrera', 'Carla', '1986-08-09', 'carla.herrera@fi.edu.ar', 13),
('Castro', 'Federico', '1989-05-18', 'federico.castro@fi.edu.ar', 9),
('Rojas', 'Natalia', '1991-02-11', 'natalia.rojas@fi.edu.ar', 6),
('Ortega', 'Lucas', '1987-03-15', 'lucas.ortega@fi.edu.ar', 10),
('Mendoza', 'Camila', '1980-10-22', 'camila.mendoza@fi.edu.ar', 15),
('Silva', 'Gustavo', '1976-07-27', 'gustavo.silva@fi.edu.ar', 21),
('Vega', 'Florencia', '1992-12-05', 'florencia.vega@fi.edu.ar', 4),
('Ibarra', 'Marcos', '1983-09-29', 'marcos.ibarra@fi.edu.ar', 12);

-- 5. MATERIAS (1° a 5° año, 2 cuatrimestres por año, ejemplo completo con 30 materias)
INSERT INTO materia (id_carrera, anio_academico, cuatrimestre, nomb_materia, id_profesor)
VALUES
-- 1er Año
(1, 1, 1, 'Introducción a la Ingeniería', 1),
(1, 1, 1, 'Análisis Matemático I', 2),
(1, 1, 1, 'Álgebra y Geometría Analítica', 3),
(1, 1, 2, 'Algoritmos y Estructuras de Datos I', 4),
(1, 1, 2, 'Sistemas y Organizaciones', 5),
-- 2do Año
(1, 2, 1, 'Análisis Matemático II', 2),
(1, 2, 1, 'Física I', 6),
(1, 2, 1, 'Arquitectura de Computadoras', 7),
(1, 2, 2, 'Algoritmos y Estructuras de Datos II', 4),
(1, 2, 2, 'Física II', 6),
-- 3er Año
(1, 3, 1, 'Bases de Datos I', 8),
(1, 3, 1, 'Ingeniería de Software I', 9),
(1, 3, 1, 'Probabilidades y Estadística', 10),
(1, 3, 2, 'Redes de Computadoras', 11),
(1, 3, 2, 'Sistemas Operativos', 12),
-- 4to Año
(1, 4, 1, 'Bases de Datos II', 13),
(1, 4, 1, 'Ingeniería de Software II', 9),
(1, 4, 1, 'Simulación', 14),
(1, 4, 2, 'Gestión de Proyectos de Software', 15),
(1, 4, 2, 'Evaluación de Proyectos', 16),
-- 5to Año
(1, 5, 1, 'Aspectos Legales de la Informática', 17),
(1, 5, 1, 'Administración de Recursos Informáticos', 18),
(1, 5, 2, 'Seminario de Sistemas', 19),
(1, 5, 2, 'Seguridad Informática', 20),
(1, 5, 2, 'Práctica Profesional Supervisada', 1);

-- Algunas materias extra para simulación de correlativas o electivas
INSERT INTO materia (id_carrera, anio_academico, cuatrimestre, nomb_materia, id_profesor)
VALUES
(1, 4, 2, 'Inteligencia Artificial', 8),
(1, 4, 2, 'Ingeniería de Requisitos', 9),
(1, 3, 2, 'Programación Concurrente', 10),
(1, 3, 2, 'Teoría de la Computación', 11),
(1, 2, 2, 'Lógica y Matemática Discreta', 12);
