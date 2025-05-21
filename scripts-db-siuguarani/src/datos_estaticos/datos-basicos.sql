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

-- 4. PROFESORES (80 docentes de ejemplo)
INSERT INTO profesor (apellido, nombre, fecha_nac, e_mail, antiguedad)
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
('Ibarra', 'Marcos', '1983-09-29', 'marcos.ibarra@fi.edu.ar', 12)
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
('Ibarra', 'Marcos', '1983-09-29', 'marcos.ibarra@fi.edu.ar', 12),
('Domínguez', 'Valeria', '1979-08-13', 'valeria.dominguez@fi.edu.ar', 17),
('Acosta', 'Ricardo', '1985-10-07', 'ricardo.acosta@fi.edu.ar', 11),
('Cabrera', 'Julia', '1990-01-23', 'julia.cabrera@fi.edu.ar', 7),
('Paredes', 'Diego', '1978-11-11', 'diego.paredes@fi.edu.ar', 19),
('Benítez', 'Elena', '1984-06-02', 'elena.benitez@fi.edu.ar', 14),
('Ramos', 'Matías', '1986-03-05', 'matias.ramos@fi.edu.ar', 13),
('Luna', 'Daniela', '1993-07-29', 'daniela.luna@fi.edu.ar', 3),
('Correa', 'Martín', '1981-01-12', 'martin.correa@fi.edu.ar', 16),
('Aguilar', 'Paula', '1982-08-08', 'paula.aguilar@fi.edu.ar', 15),
('Leiva', 'Emiliano', '1987-05-19', 'emiliano.leiva@fi.edu.ar', 10),
('Bravo', 'Cecilia', '1989-10-25', 'cecilia.bravo@fi.edu.ar', 8),
('Gallardo', 'Santiago', '1975-06-17', 'santiago.gallardo@fi.edu.ar', 22),
('Carrizo', 'Melina', '1988-02-27', 'melina.carrizo@fi.edu.ar', 9),
('Navarro', 'Esteban', '1991-04-04', 'esteban.navarro@fi.edu.ar', 6),
('Salas', 'Vanesa', '1980-09-21', 'vanesa.salas@fi.edu.ar', 18),
('Molina', 'Nicolás', '1983-10-16', 'nicolas.molina@fi.edu.ar', 14),
('Arias', 'Rocío', '1986-11-30', 'rocio.arias@fi.edu.ar', 12),
('Ríos', 'Tomás', '1979-03-03', 'tomas.rios@fi.edu.ar', 19),
('Peña', 'Belén', '1984-12-14', 'belen.pena@fi.edu.ar', 13),
('Vargas', 'Franco', '1985-05-25', 'franco.vargas@fi.edu.ar', 12),
('Soto', 'Milagros', '1992-01-10', 'milagros.soto@fi.edu.ar', 5),
('Gutiérrez', 'Sebastián', '1987-06-06', 'sebastian.gutierrez@fi.edu.ar', 11),
('Campos', 'Marina', '1989-09-09', 'marina.campos@fi.edu.ar', 7),
('Reyes', 'Agustín', '1982-04-28', 'agustin.reyes@fi.edu.ar', 16),
('Palacios', 'Brenda', '1990-07-01', 'brenda.palacios@fi.edu.ar', 9),
('Cruz', 'Iván', '1988-08-15', 'ivan.cruz@fi.edu.ar', 8),
('Delgado', 'Noelia', '1981-03-18', 'noelia.delgado@fi.edu.ar', 17),
('Mansilla', 'Facundo', '1977-12-30', 'facundo.mansilla@fi.edu.ar', 21),
('Espinoza', 'Romina', '1991-06-13', 'romina.espinoza@fi.edu.ar', 5),
('Figueroa', 'Leandro', '1976-09-25', 'leandro.figueroa@fi.edu.ar', 22),
('Suárez', 'Aldana', '1983-07-04', 'aldana.suarez@fi.edu.ar', 14),
('Nieto', 'Cristian', '1980-05-30', 'cristian.nieto@fi.edu.ar', 18),
('Muñoz', 'Verónica', '1985-02-20', 'veronica.munoz@fi.edu.ar', 13),
('Peralta', 'Bruno', '1986-12-08', 'bruno.peralta@fi.edu.ar', 12),
('Godoy', 'Luciana', '1978-01-26', 'luciana.godoy@fi.edu.ar', 20),
('Barrios', 'Ramiro', '1992-10-03', 'ramiro.barrios@fi.edu.ar', 4),
('Maldonado', 'Celeste', '1990-11-17', 'celeste.maldonado@fi.edu.ar', 6),
('Montoya', 'Ezequiel', '1984-05-11', 'ezequiel.montoya@fi.edu.ar', 15),
('Medina', 'Clara', '1979-06-08', 'clara.medina@fi.edu.ar', 19),
('Fuentes', 'Joaquín', '1988-03-31', 'joaquin.fuentes@fi.edu.ar', 9),
('Ledesma', 'Julieta', '1981-08-01', 'julieta.ledesma@fi.edu.ar', 17),
('Orozco', 'Matilde', '1982-10-20', 'matilde.orozco@fi.edu.ar', 15),
('Sosa', 'Diego', '1977-02-14', 'diego.sosa@fi.edu.ar', 21),
('Ponce', 'Daniela', '1993-01-01', 'daniela.ponce@fi.edu.ar', 3),
('Rentería', 'Gabriel', '1986-06-06', 'gabriel.renteria@fi.edu.ar', 12),
('Villalba', 'Carina', '1987-07-19', 'carina.villalba@fi.edu.ar', 10),
('Zamora', 'Oscar', '1983-11-29', 'oscar.zamora@fi.edu.ar', 13),
('Paz', 'Rafael', '1985-09-07', 'rafael.paz@fi.edu.ar', 11),
('Valdez', 'Alicia', '1976-04-02', 'alicia.valdez@fi.edu.ar', 22),
('Moya', 'Patricio', '1991-08-12', 'patricio.moya@fi.edu.ar', 5),
('Tejada', 'Laura', '1989-12-22', 'laura.tejada@fi.edu.ar', 7),
('Ayala', 'Mauricio', '1980-03-10', 'mauricio.ayala@fi.edu.ar', 19),
('Del Valle', 'Tamara', '1984-06-26', 'tamara.delvalle@fi.edu.ar', 13),
('Bustamante', 'Luis', '1981-09-16', 'luis.bustamante@fi.edu.ar', 18);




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



-- Insertar jefes de cátedra desde la tabla materia
INSERT INTO dicta (id_profesor, id_materia, rol, antiguedad_materia)
SELECT id_profesor, id_materia, 'jefe', FLOOR(1 + RAND() * 10)
FROM materia;


-- JTPs (1 por materia, profesores 26 a 50)
INSERT INTO dicta (id_profesor, id_materia, rol, antiguedad_materia) VALUES
(26, 1, 'jtp', 5),
(27, 2, 'jtp', 4),
(28, 3, 'jtp', 6),
(29, 4, 'jtp', 5),
(30, 5, 'jtp', 5),
(31, 6, 'jtp', 4),
(32, 7, 'jtp', 4),
(33, 8, 'jtp', 6),
(34, 9, 'jtp', 3),
(35, 10, 'jtp', 5),
(36, 11, 'jtp', 5),
(37, 12, 'jtp', 4),
(38, 13, 'jtp', 6),
(39, 14, 'jtp', 4),
(40, 15, 'jtp', 5),
(41, 16, 'jtp', 3),
(42, 17, 'jtp', 5),
(43, 18, 'jtp', 6),
(44, 19, 'jtp', 4),
(45, 20, 'jtp', 5),
(46, 21, 'jtp', 3),
(47, 22, 'jtp', 4),
(48, 23, 'jtp', 5),
(49, 24, 'jtp', 4),
(50, 25, 'jtp', 6);

-- Ayudantes (1 por materia, profesores 51 a 75)
INSERT INTO dicta (id_profesor, id_materia, rol, antiguedad_materia) VALUES
(51, 1, 'ayudante', 2),
(52, 2, 'ayudante', 3),
(53, 3, 'ayudante', 1),
(54, 4, 'ayudante', 2),
(55, 5, 'ayudante', 2),
(56, 6, 'ayudante', 3),
(57, 7, 'ayudante', 1),
(58, 8, 'ayudante', 2),
(59, 9, 'ayudante', 3),
(60, 10, 'ayudante', 1),
(61, 11, 'ayudante', 2),
(62, 12, 'ayudante', 1),
(63, 13, 'ayudante', 2),
(64, 14, 'ayudante', 2),
(65, 15, 'ayudante', 3),
(66, 16, 'ayudante', 1),
(67, 17, 'ayudante', 2),
(68, 18, 'ayudante', 1),
(69, 19, 'ayudante', 2),
(70, 20, 'ayudante', 1),
(71, 21, 'ayudante', 3),
(72, 22, 'ayudante', 2),
(73, 23, 'ayudante', 1),
(74, 24, 'ayudante', 2);