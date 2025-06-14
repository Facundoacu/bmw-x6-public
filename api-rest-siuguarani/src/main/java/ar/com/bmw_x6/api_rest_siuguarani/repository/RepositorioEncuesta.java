package ar.com.bmw_x6.api_rest_siuguarani.repository;

import ar.com.bmw_x6.api_rest_siuguarani.model.Encuesta;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface RepositorioEncuesta extends JpaRepository<Encuesta, Integer> {
    List<Encuesta> findByProfesor_IdProfesor(Integer idProfesor);
    List<Encuesta> findByMateria_IdMateria(Integer idMateria);
    List<Encuesta> findAll();
}
