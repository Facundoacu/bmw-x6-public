package ar.com.bmw_x6.api_rest_siuguarani.service;

import java.util.List;
import java.util.Optional;
import java.util.stream.Collectors;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import ar.com.bmw_x6.api_rest_siuguarani.dto.MateriaDTO;
import ar.com.bmw_x6.api_rest_siuguarani.model.Materia;
import ar.com.bmw_x6.api_rest_siuguarani.repository.RepositorioMateria;

@Service
public class ServicioMateria {

	@Autowired
    private RepositorioMateria materiaRepository;

    public List<MateriaDTO> getAllMaterias() {
        return materiaRepository.findAll()
                .stream()
                .map(this::convertToDTO)
                .collect(Collectors.toList());
    }

    public List<MateriaDTO> getMateriasByCarrera(Integer idCarrera) {
        return materiaRepository.findByCarrera_IdCarrera(idCarrera)
                .stream()
                .map(this::convertToDTO)
                .collect(Collectors.toList());
    }

    public Optional<MateriaDTO> getMateriaByNombre(String nombre) {
        return materiaRepository.findByNombMateria(nombre).map(this::convertToDTO);
    }

    public Optional<Integer> getAnioAcademico(String nombre) {
        return materiaRepository.findByNombMateria(nombre).map(Materia::getAnioAcademico);
    }

    public Optional<Integer> getCuatrimestre(String nombre) {
        return materiaRepository.findByNombMateria(nombre).map(Materia::getCuatrimestre);
    }

    public Optional<String> getProfesor(String nombre) {
        return materiaRepository.findByNombMateria(nombre)
                .map(m -> m.getProfesorMateria().getNombre());
    }

    private MateriaDTO convertToDTO(Materia m) {
        MateriaDTO dto = new MateriaDTO();
        dto.setIdMateria(m.getIdMateria());
        dto.setNombre(m.getNombMateria());
        dto.setAnioAcademico(m.getAnioAcademico());
        dto.setCuatrimestre(m.getCuatrimestre());
        dto.setProfesor(m.getProfesorMateria().getIdProfesor());
        return dto;
    }
  
}
