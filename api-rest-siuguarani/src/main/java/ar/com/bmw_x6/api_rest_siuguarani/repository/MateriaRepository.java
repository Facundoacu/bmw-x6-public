package ar.com.bmw_x6.api_rest_siuguarani.repository;

import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;

import ar.com.bmw_x6.api_rest_siuguarani.model.Career;
import ar.com.bmw_x6.api_rest_siuguarani.model.Materia;

public interface MateriaRepository extends JpaRepository<Materia, Integer> {
    List<Materia> findByCarrera_IdCarrera(Integer idCarrera);
}