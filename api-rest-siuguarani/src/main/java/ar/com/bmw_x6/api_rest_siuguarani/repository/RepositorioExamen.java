package ar.com.bmw_x6.api_rest_siuguarani.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import ar.com.bmw_x6.api_rest_siuguarani.model.Examen;

@Repository
public interface RepositorioExamen extends JpaRepository<Examen, Integer> {}