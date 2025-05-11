package ar.com.bmw_x6.api_rest_siuguarani.service;

import java.util.ArrayList;
import java.util.List;
import java.util.stream.Collectors;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import ar.com.bmw_x6.api_rest_siuguarani.dto.DictaMateriaDTO;
import ar.com.bmw_x6.api_rest_siuguarani.dto.ProfesorDTO;
import ar.com.bmw_x6.api_rest_siuguarani.model.Profesor;
import ar.com.bmw_x6.api_rest_siuguarani.repository.RepositorioProfesor;

@Service
public class ServicioProfesor {

    @Autowired
    private RepositorioProfesor repositorioProfesor;

    public List<ProfesorDTO> getProfesores(String nombre, Integer idMateria, Integer antiguedad) {
    	List<Profesor> profesores = repositorioProfesor.findByNombreAndAntiguedad(nombre, antiguedad);
    	
    	if (idMateria != null) {
            profesores = profesores.stream()
                    .filter(profesor -> profesor.getDictaMaterias().stream()
                            .anyMatch(pm -> pm.getMateria().getIdMateria().equals(idMateria)))
                    .collect(Collectors.toList());
        }
    	
    	List<Profesor> lista = new ArrayList<Profesor>(profesores);

        return lista.stream().map(p -> {
            List<DictaMateriaDTO> materias = p.getDictaMaterias().stream()
                .map(pm -> new DictaMateriaDTO(
                        pm.getMateria().getIdMateria(),
                        pm.getMateria().getNombMateria(),
                        pm.getRol(),
                        pm.getAntiguedadMateria()
                ))
                .collect(Collectors.toList());

            return new ProfesorDTO(
                p.getIdProfesor(),
                p.getApellido(),
                p.getNombre(),
                p.getFechaNac(),
                p.getEmail(),
                p.getAntiguedad(),
                materias
            );
        }).collect(Collectors.toList());
    }
}
