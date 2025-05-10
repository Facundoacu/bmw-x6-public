package ar.com.bmw_x6.api_rest_siuguarani.repository;

import org.springframework.data.jpa.repository.JpaRepository;

import ar.com.bmw_x6.api_rest_siuguarani.model.Carrera;
import java.util.List;

public interface RepositorioCarrera extends JpaRepository<Carrera, Integer> {
  List<Carrera> findByFacultad_IdFacultad(Integer idFacultad);
}