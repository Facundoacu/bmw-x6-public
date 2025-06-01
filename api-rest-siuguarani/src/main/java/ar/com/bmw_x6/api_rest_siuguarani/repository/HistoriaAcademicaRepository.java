package ar.com.bmw_x6.api_rest_siuguarani.repository;

import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import ar.com.bmw_x6.api_rest_siuguarani.model.HistoriaAcademica;

@Repository
public interface HistoriaAcademicaRepository extends JpaRepository<HistoriaAcademica, Integer> {
    
    List<HistoriaAcademica> findByEstudiante_LU(Integer lu);

    List<HistoriaAcademica> findByMateria_IdMateria(Integer idMateria);

    List<HistoriaAcademica> findByEstudiante_LUAndMateria_IdMateria(Integer lu, Integer idMateria);

    List<HistoriaAcademica> findAll();
}