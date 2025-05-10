package ar.com.bmw_x6.api_rest_siuguarani.controller;

import java.util.Date;
import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import ar.com.bmw_x6.api_rest_siuguarani.dto.EstudianteDTO;
import ar.com.bmw_x6.api_rest_siuguarani.service.ServicioEstudiante;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;

@RestController()
@RequestMapping("/estudiante")
@Tag(name = "Estudiantes", description = "Operaciones relacionadas con los estudiantes.")
public class ControladorEstudiante {

	@Autowired
	private ServicioEstudiante servicioEstudiante;

	@Operation(summary = "Listar todos los estudiantes")
	@GetMapping("/estudiantes")
	public List<EstudianteDTO> getTodosEstudiantes(
			@RequestParam(required = false) Integer id_carrera,
			@RequestParam(required = false) String nombre, 
			@RequestParam(required = false) String apellido,
			@RequestParam(required = false) String e_mail,
			@RequestParam(required = false) Date fecha_nacimiento,
			@RequestParam(required = false) String loc_origen) {
		
		return servicioEstudiante.getEstudiantes(id_carrera, nombre, apellido, e_mail, fecha_nacimiento, loc_origen);
	}

}