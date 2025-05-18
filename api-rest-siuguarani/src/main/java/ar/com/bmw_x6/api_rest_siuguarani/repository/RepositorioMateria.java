package ar.com.bmw_x6.api_rest_siuguarani.repository;

import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;

import ar.com.bmw_x6.api_rest_siuguarani.model.Materia;

import java.util.Optional;

public interface RepositorioMateria extends JpaRepository<Materia, Integer> {
    List<Materia> findByCarrera_IdCarrera(Integer idCarrera);
    Optional<Materia> findByNombMateria(String nombMateria);
}