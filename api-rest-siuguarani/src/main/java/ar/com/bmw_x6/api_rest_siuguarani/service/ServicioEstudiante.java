package ar.com.bmw_x6.api_rest_siuguarani.service;

import java.util.Date;
import java.util.List;
import java.util.stream.Collectors;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import ar.com.bmw_x6.api_rest_siuguarani.dto.EstudianteDTO;
import ar.com.bmw_x6.api_rest_siuguarani.model.Estudiante;
import ar.com.bmw_x6.api_rest_siuguarani.repository.RepositorioEstudiante;

@Service
public class ServicioEstudiante {

	@Autowired
	private RepositorioEstudiante repositorioEstudiante;

	public List<EstudianteDTO> getEstudiantes(Integer id_carrera, String nombre, String apellido, String e_mail,
            Date fecha_nacimiento, String loc_origen) {
        List<Estudiante> estudiantes = repositorioEstudiante.findByFilters(id_carrera, nombre, apellido, e_mail, fecha_nacimiento, loc_origen);
        return estudiantes.stream().map(this::convertirADTO).collect(Collectors.toList());
    }

    private EstudianteDTO convertirADTO(Estudiante estudiante) {
        EstudianteDTO dto = new EstudianteDTO();
        dto.setLU(estudiante.getLU());
        dto.setDNI(estudiante.getDNI());
        dto.setApellido(estudiante.getApellido());
        dto.setNombre(estudiante.getNombre());
        dto.setEmail(estudiante.getEmail());
        dto.setFechaNacimiento(estudiante.getFechaNacimiento());
        dto.setLocalidadOrigen(estudiante.getLocalidadOrigen());
        return dto;
    }
}