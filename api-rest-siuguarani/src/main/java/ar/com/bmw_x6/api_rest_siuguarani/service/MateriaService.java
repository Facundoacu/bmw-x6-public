package ar.com.bmw_x6.api_rest_siuguarani.service;

import java.util.Collections;
import java.util.List;
import java.util.stream.Collectors;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import ar.com.bmw_x6.api_rest_siuguarani.dto.MateriaDTO;
import ar.com.bmw_x6.api_rest_siuguarani.model.Cursa;
import ar.com.bmw_x6.api_rest_siuguarani.model.Materia;
import ar.com.bmw_x6.api_rest_siuguarani.repository.CorrelativaRepository;
import ar.com.bmw_x6.api_rest_siuguarani.repository.CursaRepository;
import ar.com.bmw_x6.api_rest_siuguarani.repository.MateriaRepository;

@Service
public class MateriaService {

	@Autowired
	private MateriaRepository materiaRepository;
	
	@Autowired
    private CorrelativaRepository correlativaRepository;
	
	@Autowired
    private CursaRepository cursaRepository;

	public List<Materia> getallMaterias() {
		return materiaRepository.findAll();
	}

	public List<Materia> getMateriasbyCarrera(Integer IDcarrera) {
		return materiaRepository.findByCarrera_IdCarrera(IDcarrera);
	}

	public List<MateriaDTO> getCorrelativas(Integer idMateria) {
        List<Materia> correlativas = correlativaRepository.findCorrelativasByMateriaId(idMateria);
        return correlativas.stream()
            .map(this::convertirADTO)
            .collect(Collectors.toList());
    }
	
	private MateriaDTO convertirADTO(Materia m) {
        MateriaDTO dto = new MateriaDTO();
        dto.setIdMateria(m.getIdMateria());
        dto.setNombre(m.getNombMateria());
        // no cargar recursivamente correlativas de las correlativas
        dto.setCorrelativas(Collections.emptyList());
        return dto;
    }
	
	public List<MateriaDTO> getMateriasCursando(Integer lu) {
        List<Cursa> cursas = cursaRepository.findActiveByEstudianteLU(lu);
        return cursas.stream()
            .map(c -> {
                MateriaDTO dto = new MateriaDTO();
                dto.setIdMateria(c.getMateria().getIdMateria());
                dto.setNombre(c.getMateria().getNombMateria());
                return dto;
            })
            .collect(Collectors.toList());
    }
}
