package ar.com.bmw_x6.api_rest_siuguarani.repository;

import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;

import ar.com.bmw_x6.api_rest_siuguarani.model.Career;

public interface CareerRepository extends JpaRepository<Career, Integer> {
  //List<Career> findByFacultadIdFacultad(Integer idFacultad);
}