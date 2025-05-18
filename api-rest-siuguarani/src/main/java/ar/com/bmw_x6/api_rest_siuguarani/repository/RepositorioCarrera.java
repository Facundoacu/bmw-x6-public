package ar.com.bmw_x6.api_rest_siuguarani.repository;

import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.JpaSpecificationExecutor;

import ar.com.bmw_x6.api_rest_siuguarani.model.Carrera;

public interface RepositorioCarrera extends JpaRepository<Carrera, Integer>, JpaSpecificationExecutor<Carrera> {
	List<Carrera> findByFacultad_IdFacultad(Integer idFacultad);
}