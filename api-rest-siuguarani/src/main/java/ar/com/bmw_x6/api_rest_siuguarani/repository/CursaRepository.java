package ar.com.bmw_x6.api_rest_siuguarani.repository;

import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

import ar.com.bmw_x6.api_rest_siuguarani.model.Cursa;

public interface CursaRepository extends JpaRepository<Cursa, Integer> {

    /**
     * Devuelve las cursadas activas de un estudiante: fin IS NULL o fin >= hoy.
     */
    @Query("""
      SELECT c 
      FROM Cursa c 
      WHERE c.estudiante.LU = :lu 
        AND (c.fin IS NULL OR c.fin >= CURRENT_DATE)
      """)
    List<Cursa> findActiveByEstudianteLU(@Param("lu") Integer lu);
}
