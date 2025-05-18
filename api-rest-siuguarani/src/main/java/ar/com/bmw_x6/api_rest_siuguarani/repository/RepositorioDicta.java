package ar.com.bmw_x6.api_rest_siuguarani.repository;

import java.util.List;
import java.util.Optional;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import ar.com.bmw_x6.api_rest_siuguarani.model.Dicta;
import ar.com.bmw_x6.api_rest_siuguarani.model.DictaId;

@Repository
public interface RepositorioDicta extends JpaRepository<Dicta, DictaId> {

    List<Dicta> findById_ProfesorId(Integer profesorId);
    
    List<Dicta> findByMateria_NombMateriaIgnoreCase(String nombreMateria);
    Dicta findById_MateriaIdAndId_ProfesorId(Integer idMateria, Integer idProfesor);
    
}