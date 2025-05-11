package ar.com.bmw_x6.api_rest_siuguarani.repository;

import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

import ar.com.bmw_x6.api_rest_siuguarani.model.Facultad;

@Repository
public interface RepositorioFacultad extends JpaRepository<Facultad, Integer> {

    @Query("SELECT f FROM Facultad f " +
           "WHERE (:id_facultad IS NULL OR f.idFacultad = :id_facultad) AND " +
           "(:nombre IS NULL OR f.nombre LIKE %:nombre%)")
    List<Facultad> findByFilters(@Param("id_facultad") Integer idFacultad, 
                                 @Param("nombre") String nombre);
}
