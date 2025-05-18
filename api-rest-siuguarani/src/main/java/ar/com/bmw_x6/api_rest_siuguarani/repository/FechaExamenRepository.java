package ar.com.bmw_x6.api_rest_siuguarani.repository;

import java.time.LocalDateTime;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

import ar.com.bmw_x6.api_rest_siuguarani.model.FechaExamen;

@Repository
public interface FechaExamenRepository extends JpaRepository<FechaExamen, LocalDateTime> {
    
    @Query("SELECT f.fecha FROM FechaExamen f " +
           "WHERE f.materia.idMateria = :idMateria AND f.fecha > CURRENT_TIMESTAMP " +
           "ORDER BY f.fecha ASC LIMIT 1")
    LocalDateTime findNextFechaExamen(@Param("idMateria") Integer idMateria);

    @Query("SELECT f.fecha FROM FechaExamen f " +
           "WHERE f.materia.idMateria = :idMateria AND f.fecha <= CURRENT_TIMESTAMP " +
           "ORDER BY f.fecha DESC LIMIT 1")
    LocalDateTime findLastFechaExamen(@Param("idMateria") Integer idMateria);
}