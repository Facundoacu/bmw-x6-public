package ar.com.bmw_x6.api_rest_siuguarani.service;

import java.util.Date;
import java.util.List;
import java.util.stream.Collectors;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import ar.com.bmw_x6.api_rest_siuguarani.dto.EstudianteDTO;
import ar.com.bmw_x6.api_rest_siuguarani.dto.ExamenDTO;
import ar.com.bmw_x6.api_rest_siuguarani.dto.HistoriaAcademicaDTO;
import ar.com.bmw_x6.api_rest_siuguarani.model.Estudiante;
import ar.com.bmw_x6.api_rest_siuguarani.model.HistoriaAcademica;
import ar.com.bmw_x6.api_rest_siuguarani.repository.HistoriaAcademicaRepository;
import ar.com.bmw_x6.api_rest_siuguarani.repository.RepositorioEstudiante;

@Service
public class ServicioEstudiante {

	@Autowired
	private RepositorioEstudiante repositorioEstudiante;
	
	@Autowired
    private HistoriaAcademicaRepository historiaAcademicaRepository;
	
	public List<EstudianteDTO> getEstudiantes(Integer LU, Integer id_carrera, String nombre, String apellido, String e_mail,
            Date fecha_nacimiento, String loc_origen) {
        List<Estudiante> estudiantes = repositorioEstudiante.findByFilters(LU, id_carrera, nombre, apellido, e_mail, fecha_nacimiento, loc_origen);
        return estudiantes.stream().map(this::convertirEstudianteADTO).collect(Collectors.toList());
    }
	
	public List<HistoriaAcademicaDTO> getHistoriaAcademica(Integer lu, Integer idMateria) {
        List<HistoriaAcademica> historiaList;
        if (lu == null && idMateria == null) {
            historiaList = historiaAcademicaRepository.findAll();
        } else if (lu != null && idMateria != null) {
            historiaList = historiaAcademicaRepository.findByEstudiante_LUAndMateria_IdMateria(lu, idMateria);
        } else if (lu != null) {
            historiaList = historiaAcademicaRepository.findByEstudiante_LU(lu);
        } else {
            // Si solo idMateria está presente, podrías agregar un método para buscar por materia si lo necesitas
            historiaList = historiaAcademicaRepository.findByMateria_IdMateria(idMateria); // O lanzar excepción, según tu lógica
        }

        return historiaList.stream().map(this::convertirHistoriaAcademicaADTO).collect(Collectors.toList());
    }

    private EstudianteDTO convertirEstudianteADTO(Estudiante estudiante) {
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
    
    private HistoriaAcademicaDTO convertirHistoriaAcademicaADTO(HistoriaAcademica historia) {
        HistoriaAcademicaDTO dto = new HistoriaAcademicaDTO();
        dto.setIdHistAcademica(historia.getIdHistAcademica());
        dto.setMateria(historia.getMateria().getNombMateria());
        dto.setNotaCursada(historia.getNotaCursada());
        dto.setPromocion(historia.getPromocion());
        dto.setIdAlumno(historia.getEstudiante().getLU());
        dto.setIdMateria(historia.getMateria().getIdMateria());
        if (historia.getExamen() != null) {
            ExamenDTO examenDTO = new ExamenDTO();
            examenDTO.setIdExamen(historia.getExamen().getIdExamen());
            examenDTO.setNota(historia.getExamen().getNota());
            examenDTO.setTurnoMesa(historia.getExamen().getTurnoMesa());
            examenDTO.setFecha(historia.getExamen().getFecha() != null ? historia.getExamen().getFecha().toString() : null);
            // Agrega más campos si lo necesitas
            dto.setExamen(examenDTO);
        }
        return dto;
    }
}