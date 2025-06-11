SCHEMA = {

    "estudiante": {
        "columns": {
            "LU": "INT PRIMARY KEY",
            "DNI": "CHAR(8) UNIQUE",
            "apellido": "VARCHAR(50)",
            "nombre": "VARCHAR(50)",
            "e_mail": "VARCHAR(100)",
            "fecha_nacimiento": "DATE",
            "loc_origen": "VARCHAR(100)"
        },
        "relations": {}
    },
    "profesor": {
        "columns": {
            "id_profesor": "INT AUTO_INCREMENT PRIMARY KEY",
            "apellido": "VARCHAR(50)",
            "nombre": "VARCHAR(50)",
            "fecha_nac": "DATE",
            "e_mail": "VARCHAR(100)",
            "antiguedad": "INT"
        },
        "relations": {}
    },
    "materia": {
        "columns": {
            "id_materia": "INT AUTO_INCREMENT PRIMARY KEY",
            "id_carrera": "INT",
            "anio_academico": "INT NOT NULL",
            "cuatrimestre": "INT",
            "nomb_materia": "VARCHAR(100)",
            "id_profesor": "INT"
        },
        "relations": {
            "id_carrera": "carrera(id_carrera)",
            "id_profesor": "profesor(id_profesor)"
        }
    },
    "correlativa": {
        "columns": {
            "id_materia": "INT",
            "id_materia_correlativa": "INT"
        },
        "relations": {
            "id_materia": "materia(id_materia)",
            "id_materia_correlativa": "materia(id_materia)"
        }
    },
    "cursa": {
        "columns": {
            "id_cursada": "INT NOT NULL AUTO_INCREMENT",
            "id_estudiante": "INT NOT NULL",
            "id_materia": "INT NOT NULL",
            "inicio": "DATE NOT NULL",
            "fin": "DATE DEFAULT NULL"
        },
        "relations": {
            "id_estudiante": "estudiante(LU)",
            "id_materia": "materia(id_materia)"
        }
    },

    "examen": {
        "columns": {
            "id_examen": "INT AUTO_INCREMENT PRIMARY KEY",
            "turno_mesa": "VARCHAR(20)",
            "id_materia": "INT",
            "id_profesor": "INT",
            "fecha": "DATE",
            "nota": "INT"
        },
        "relations": {
            "id_materia": "materia(id_materia)",
            "id_profesor": "profesor(id_profesor)"
        }
    },
    "historia_academica": {
        "columns": {
            "id_hist_academica": "INT AUTO_INCREMENT PRIMARY KEY",
            "id_estudiante": "INT",
            "id_materia": "INT",
            "id_cursa": "INT",
            "id_examen": "INT",
            "nota_cursada": "INT",
            "promocion": "BOOLEAN"
        },
        "relations": {
            "id_estudiante": "estudiante(LU)",
            "id_materia": "materia(id_materia)",
            "id_examen": "examen(id_examen)"
        }
    },

    "dicta": {
        "columns": {
            "id_profesor": "INT",
            "id_materia": "INT",
            "rol": "TEXT",
            "antiguedad_materia": "INT"
        },
        "relations": {
            "id_profesor": "profesor(id_profesor)",
            "id_materia": "materia(id_materia)"
        }
    },
    "encuesta": {
    "columns": {
        "id_encuesta": "INT",
        "id_materia": "INT",
        "id_profesor": "INT",
        "valoracion_academica": "INT",
        "respeto": "INT",
        "asistencia": "INT",
        "puntualidad": "INT", 
        "quejas": "INT",
        "comentarios": "TEXT"
    },
    "relations": {
        "id_materia": "materia(id_materia)",
        "id_profesor": "profesor(id_profesor)"
    },
    "notes": "Cada encuesta corresponde a la evaluación que un estudiante hace de una materia cursada. Los valores de recomendación, entendimiento, satisfacción, etc., van de 1 a 5."
    }
}
