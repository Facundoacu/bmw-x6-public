package ar.com.bmw_x6.api_rest_siuguarani.service;
import java.util.List;
import java.util.stream.Collectors;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import ar.com.bmw_x6.api_rest_siuguarani.dto.DictaDTO;
import ar.com.bmw_x6.api_rest_siuguarani.model.Dicta;
import ar.com.bmw_x6.api_rest_siuguarani.repository.RepositorioDicta;

@Service
public class ServicioDicta {
    @Autowired
    private final RepositorioDicta dictaRepository;

    public ServicioDicta(RepositorioDicta dictaRepository) {
        this.dictaRepository = dictaRepository;
    }

    // 23) Obtener materias dictadas por un profesor
    public List<DictaDTO> getMateriasDictadasPorProfesor(Integer profesorId) {
        List<Dicta> dictas = dictaRepository.findById_ProfesorId(profesorId);
        return dictas.stream()
                .map(this::convertToDTO)
                .collect(Collectors.toList());
    }

    // 22) Obtener profesores que dictan una materia
    public List<DictaDTO> getProfesoresQueDictanMateria(String nombreMateria) {
        List<Dicta> dictas = dictaRepository.findByMateria_NombMateriaIgnoreCase(nombreMateria);
        return dictas.stream()
                .map(this::convertToDTO)
                .collect(Collectors.toList());
    }

    // 24) Obtener rol del profesor en una materia
    public String getRolProfesorEnMateria(Integer idMateria, Integer idProfesor) {
        Dicta dicta = dictaRepository.findById_MateriaIdAndId_ProfesorId(idMateria, idProfesor);
        return dicta != null ? dicta.getRol() : null;
    }
    // Método de conversión a DTO
    private DictaDTO convertToDTO(Dicta dicta) {
        DictaDTO dto = new DictaDTO();
        dto.setIdProfesor(dicta.getProfesor().getIdProfesor());
        dto.setIdMateria(dicta.getMateria().getIdMateria());
        dto.setAntiguedadMateria(dicta.getAntiguedadMateria());
        dto.setRol(dicta.getRol());
        return dto;
    }

}