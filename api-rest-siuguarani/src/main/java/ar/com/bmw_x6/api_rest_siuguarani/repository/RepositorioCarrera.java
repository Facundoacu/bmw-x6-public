package ar.com.bmw_x6.api_rest_siuguarani.repository;

import org.springframework.data.jpa.repository.JpaRepository;

import ar.com.bmw_x6.api_rest_siuguarani.model.Carrera;

public interface RepositorioCarrera extends JpaRepository<Carrera, Integer> {
  //List<Career> findByFacultadIdFacultad(Integer idFacultad);
}