package ar.com.bmw_x6.api_rest_siuguarani.repository;

import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

import ar.com.bmw_x6.api_rest_siuguarani.model.Correlativa;
import ar.com.bmw_x6.api_rest_siuguarani.model.CorrelativaPK;
import ar.com.bmw_x6.api_rest_siuguarani.model.Materia;

public interface CorrelativaRepository extends JpaRepository<Correlativa, CorrelativaPK> {

	@Query("SELECT c.correlativa FROM Correlativa c WHERE c.idMateria = :idMateria")
	List<Materia> findCorrelativasByMateriaId(@Param("idMateria") Integer idMateria);

}
