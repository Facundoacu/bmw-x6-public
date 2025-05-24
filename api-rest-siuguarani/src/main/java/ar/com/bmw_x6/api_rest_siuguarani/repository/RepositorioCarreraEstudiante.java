package ar.com.bmw_x6.api_rest_siuguarani.repository;

import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.stereotype.Repository;

import ar.com.bmw_x6.api_rest_siuguarani.dto.CarreraInscriptosDTO;
import ar.com.bmw_x6.api_rest_siuguarani.model.CarreraEstudiante;
import ar.com.bmw_x6.api_rest_siuguarani.model.CarreraEstudiantePK;
import ar.com.bmw_x6.api_rest_siuguarani.util.InscriptosPorAnioCarreraRaw;

@Repository
public interface RepositorioCarreraEstudiante extends JpaRepository<CarreraEstudiante, CarreraEstudiantePK> {

    // Total inscriptos por carrera
    @Query("SELECT new ar.com.bmw_x6.api_rest_siuguarani.dto.CarreraInscriptosDTO(c.idCarrera, c.nombre, COUNT(ce)) " +
           "FROM CarreraEstudiante ce JOIN ce.carrera c " +
           "GROUP BY c.idCarrera, c.nombre")
    List<CarreraInscriptosDTO> contarInscriptosPorCarrera();

    // Inscriptos por año y carrera
    @Query("SELECT new ar.com.bmw_x6.api_rest_siuguarani.util.InscriptosPorAnioCarreraRaw(YEAR(ce.fechaInscripcion), c.idCarrera, c.nombre, COUNT(ce)) " +
           "FROM CarreraEstudiante ce JOIN ce.carrera c " +
           "GROUP BY YEAR(ce.fechaInscripcion), c.idCarrera, c.nombre " +
           "ORDER BY YEAR(ce.fechaInscripcion) DESC")
    List<InscriptosPorAnioCarreraRaw> contarInscriptosPorAnioYCarrera();
}