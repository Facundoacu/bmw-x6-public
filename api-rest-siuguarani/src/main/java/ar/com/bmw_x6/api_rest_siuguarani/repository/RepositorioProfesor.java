package ar.com.bmw_x6.api_rest_siuguarani.repository;

import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

import ar.com.bmw_x6.api_rest_siuguarani.model.Profesor;

@Repository
public interface RepositorioProfesor extends JpaRepository<Profesor, Integer> {
	
    @Query("SELECT DISTINCT p FROM Profesor p "
         + "WHERE (:nombre IS NULL OR p.nombre LIKE %:nombre%) "
         + "  AND (:antiguedad IS NULL OR p.antiguedad = :antiguedad)")
    List<Profesor> findByNombreAndAntiguedad(
        @Param("nombre")      String nombre,
        @Param("antiguedad")  Integer antiguedad
    );
}