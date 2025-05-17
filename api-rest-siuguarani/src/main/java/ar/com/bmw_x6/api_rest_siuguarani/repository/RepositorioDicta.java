package ar.com.bmw_x6.api_rest_siuguarani.repository;

import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import ar.com.bmw_x6.api_rest_siuguarani.model.Dicta;
import ar.com.bmw_x6.api_rest_siuguarani.model.DictaId;
import ar.com.bmw_x6.api_rest_siuguarani.model.Materia;

@Repository
public interface RepositorioDicta extends JpaRepository<Dicta, DictaId> {

    List<Dicta> findById_ProfesorId(Integer profesorId);
}