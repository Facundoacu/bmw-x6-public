package ar.com.bmw_x6.api_rest_siuguarani.service;

import java.util.List;
import java.util.stream.Collectors;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import ar.com.bmw_x6.api_rest_siuguarani.dto.CarreraDTO;
import ar.com.bmw_x6.api_rest_siuguarani.dto.FacultadDTO;
import ar.com.bmw_x6.api_rest_siuguarani.dto.MateriaDTO;
import ar.com.bmw_x6.api_rest_siuguarani.model.Facultad;
import ar.com.bmw_x6.api_rest_siuguarani.repository.RepositorioFacultad;

@Service
public class ServicioFacultad {

    @Autowired
    private RepositorioFacultad repositorioFacultad;

    public List<FacultadDTO> getFacultades(Integer idFacultad, String nombre) {
        List<Facultad> facultades = repositorioFacultad.findByFilters(idFacultad, nombre);
        return facultades.stream().map(this::convertirAFacultadDTO).collect(Collectors.toList());
    }

    private FacultadDTO convertirAFacultadDTO(Facultad facultad) {
        FacultadDTO dto = new FacultadDTO();
        dto.setIdFacultad(facultad.getIdFacultad());
        dto.setNombre(facultad.getNombre());

        List<CarreraDTO> carreraDTOs = facultad.getCarreras().stream().map(carrera -> {
            CarreraDTO carreraDTO = new CarreraDTO();
            carreraDTO.setIdCarrera(carrera.getIdCarrera());
            carreraDTO.setNombre(carrera.getNombre());
            carreraDTO.setDuracion(carrera.getDuracion());

            List<MateriaDTO> materiaDTOs = carrera.getMaterias().stream().map(materia -> {
                MateriaDTO materiaDTO = new MateriaDTO();
                materiaDTO.setIdMateria(materia.getIdMateria());
                materiaDTO.setCuatrimestre(materia.getCuatrimestre());
                materiaDTO.setNombre(materia.getNombMateria());
                return materiaDTO;
            }).collect(Collectors.toList());

            carreraDTO.setMaterias(materiaDTOs);
            return carreraDTO;
        }).collect(Collectors.toList());

        dto.setCarreras(carreraDTOs);
        return dto;
    }
}