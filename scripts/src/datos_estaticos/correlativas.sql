INSERT INTO correlativa (id_materia, id_materia_correlativa) VALUES
  -- 1er año
  (2, 1),  -- Análisis Matemático I ← Introducción a la Ingeniería
  (3, 1),  -- Álgebra y Geometría Analítica ← Introducción a la Ingeniería
  (4, 1),  -- Algoritmos y Estructuras de Datos I ← Introducción a la Ingeniería
  (5, 1),  -- Sistemas y Organizaciones ← Introducción a la Ingeniería

  -- 2º año cuatrimestre 1
  (6, 2),  -- Análisis Matemático II ← Análisis Matemático I
  (6, 3),  -- Análisis Matemático II ← Álgebra y Geometría Analítica
  (7, 2),  -- Física I ← Análisis Matemático I
  (8, 4),  -- Arquitectura de Computadoras ← Algoritmos y Estructuras de Datos I

  -- 2º año cuatrimestre 2
  (9, 4),   -- Algoritmos y Estructuras de Datos II ← Algoritmos I
  (10, 7),  -- Física II ← Física I

  -- 3er año cuatrimestre 1
  (11, 4),  -- Bases de Datos I ← Algoritmos I
  (12, 4),  -- Ingeniería de Software I ← Algoritmos I
  (12, 5),  -- Ingeniería de Software I ← Sistemas y Organizaciones
  (13, 2),  -- Probabilidades y Estadística ← Análisis Matemático I
  (13, 3),  -- Probabilidades y Estadística ← Álgebra y Geometría Analítica

  -- 3er año cuatrimestre 2
  (14, 8),  -- Redes de Computadoras ← Arquitectura de Computadoras
  (14, 7),  -- Redes de Computadoras ← Física I
  (15, 5),  -- Sistemas Operativos ← Sistemas y Organizaciones

  -- 4º año cuatrimestre 1
  (16, 11), -- Bases de Datos II ← Bases de Datos I
  (17, 12), -- Ingeniería de Software II ← Ingeniería de Software I
  (18, 10), -- Simulación ← Física II
  (18, 13), -- Simulación ← Probabilidades y Estadística

  -- 4º año cuatrimestre 2
  (19, 12), -- Gestión de Proyectos de Software ← Ingeniería de Software I
  (20, 12), -- Evaluación de Proyectos ← Ingeniería de Software I
  (20, 19), -- Evaluación de Proyectos ← Gestión de Proyectos de Software

  -- 5º año cuatrimestre 1
  (21, 5),   -- Aspectos Legales de la Informática ← Sistemas y Organizaciones
  (22, 5),   -- Administración de Recursos Informáticos ← Sistemas y Organizaciones
  (23, 12),  -- Seminario de Sistemas ← Ingeniería de Software I
  (24, 14),  -- Seguridad Informática ← Redes de Computadoras
  (24, 15),  -- Seguridad Informática ← Sistemas Operativos

  -- 5º año cuatrimestre 2
  (25, 17),  -- Práctica Profesional Supervisada ← Ingeniería de Software II
  (25, 16),  -- Práctica Profesional Supervisada ← Bases de Datos II
  (26, 8),   -- Inteligencia Artificial ← Arquitectura de Computadoras
  (26, 13),  -- Inteligencia Artificial ← Probabilidades y Estadística
  (27, 12),  -- Ingeniería de Requisitos ← Ingeniería de Software I
  (28, 9),   -- Programación Concurrente ← Algoritmos y Estructuras de Datos II
  (29, 4),   -- Teoría de la Computación ← Algoritmos y Estructuras de Datos I
  (30, 3);   -- Lógica y Matemática Discreta ← Álgebra y Geometría Analítica
