
CREATE TABLE facultad (
    id_facultad INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    dir_sede VARCHAR(100)
) ENGINE=InnoDB;

CREATE TABLE autoridad (
    id_autoridad INT AUTO_INCREMENT PRIMARY KEY,
    id_facultad INT,
    cargo VARCHAR(100),
    FOREIGN KEY (id_facultad) REFERENCES facultad(id_facultad)
) ENGINE=InnoDB;


CREATE TABLE carrera (
    id_carrera INT AUTO_INCREMENT PRIMARY KEY,
    id_facultad INT,
    nombre VARCHAR(100) NOT NULL,
    duracion INT,
    FOREIGN KEY (id_facultad) REFERENCES facultad(id_facultad)
) ENGINE=InnoDB;


CREATE TABLE estudiante (
    LU INT PRIMARY KEY,
    DNI CHAR(8) UNIQUE,
    apellido VARCHAR(50),
    nombre VARCHAR(50),
    e_mail VARCHAR(100),
    fecha_nacimiento DATE,
    loc_origen VARCHAR(100)
) ENGINE=InnoDB;


CREATE TABLE profesor (
    id_profesor INT AUTO_INCREMENT PRIMARY KEY,
    apellido VARCHAR(50),
    nombre VARCHAR(50),
    fecha_nac DATE,
    e_mail VARCHAR(100),
    antiguedad INT
) ENGINE=InnoDB;


CREATE TABLE materia (
    id_materia INT AUTO_INCREMENT PRIMARY KEY,
    id_carrera INT,
    anio_academico INT NOT NULL,
    cuatrimestre INT,
    nomb_materia VARCHAR(100),
    id_profesor INT,
    UNIQUE (id_materia, anio_academico),
    FOREIGN KEY (id_carrera) REFERENCES carrera(id_carrera),
    FOREIGN KEY (id_profesor) REFERENCES profesor(id_profesor)
) ENGINE=InnoDB;


CREATE TABLE correlativa (
    id_materia INT,
    id_materia_correlativa INT,
    PRIMARY KEY (id_materia, id_materia_correlativa),
    FOREIGN KEY (id_materia) REFERENCES materia(id_materia),
    FOREIGN KEY (id_materia_correlativa) REFERENCES materia(id_materia)
) ENGINE=InnoDB;


CREATE TABLE cursa (
    id_cursada int NOT NULL AUTO_INCREMENT,
    id_estudiante int NOT NULL,
    id_materia int NOT NULL,
      `inicio` date NOT NULL,
  `fin` date DEFAULT NULL,
    PRIMARY KEY (id_cursada),
    FOREIGN KEY (id_estudiante) REFERENCES estudiante(LU),
    FOREIGN KEY (id_materia) REFERENCES materia(id_materia)
) ENGINE=InnoDB;

CREATE TABLE fecha_examen (
  fecha timestamp NOT NULL,
  id_materia int NOT NULL,
  turno_mesa varchar(20) DEFAULT NULL,
  id_profesor int NOT NULL,
  aula varchar(45) DEFAULT NULL,
  PRIMARY KEY (`fecha`,`id_materia`),
  KEY `fk_materia_examen_idx` (`id_materia`),
  KEY `fk_profesor_examen_idx` (`id_profesor`)
);



CREATE TABLE examen (
    id_examen INT AUTO_INCREMENT PRIMARY KEY,
    turno_mesa VARCHAR(20),
    id_materia INT,
    id_profesor INT,
    fecha DATE,
    nota INT,
    FOREIGN KEY (id_materia) REFERENCES materia(id_materia),
    FOREIGN KEY (id_profesor) REFERENCES profesor(id_profesor)
) ENGINE=InnoDB;


CREATE TABLE carrera_estudiante (
    id_carrera INT,
    id_estudiante INT,
    promedio INT,
    PRIMARY KEY (id_carrera, id_estudiante),
    FOREIGN KEY (id_carrera) REFERENCES carrera(id_carrera),
    FOREIGN KEY (id_estudiante) REFERENCES estudiante(LU)
) ENGINE=InnoDB;


CREATE TABLE historia_academica (
    id_hist_academica INT AUTO_INCREMENT PRIMARY KEY,
    id_estudiante INT,
    id_materia INT,
    id_cursa INT,
    id_examen INT,
    nota_cursada INT,
    promocion BOOLEAN,
    FOREIGN KEY (id_estudiante) REFERENCES estudiante(LU),
    FOREIGN KEY (id_materia) REFERENCES materia(id_materia),
    FOREIGN KEY (id_examen) REFERENCES examen(id_examen)
) ENGINE=InnoDB;


CREATE TABLE encuesta (
    id_encuesta int NOT NULL AUTO_INCREMENT,
    id_materia INT,
    id_profesor INT,
    valoracion_academica INT,
    respeto INT,
    asistencia INT,
    puntualidad INT,
    quejas INT,
    texto TEXT,
    PRIMARY KEY (id_encuesta),
    FOREIGN KEY (id_materia) REFERENCES materia(id_materia),
    FOREIGN KEY (id_profesor) REFERENCES profesor(id_profesor)
) ENGINE=InnoDB;



CREATE TABLE dicta (
    id_profesor INT,
    id_materia INT,
    rol TEXT,
    antiguedad_materia INT,
    PRIMARY KEY (id_profesor, id_materia),
    FOREIGN KEY (id_profesor) REFERENCES profesor(id_profesor),
    FOREIGN KEY (id_materia) REFERENCES materia(id_materia)
) ENGINE=InnoDB;


CREATE TABLE acta (
    id_acta INT AUTO_INCREMENT PRIMARY KEY,
    id_profesor INT,
    fecha DATE,
    motivo TEXT,
    descripcion TEXT,
    consecuencia TEXT,
    FOREIGN KEY (id_profesor) REFERENCES profesor(id_profesor)
) ENGINE=InnoDB;
