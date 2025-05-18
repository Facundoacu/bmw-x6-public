package ar.com.bmw_x6.api_rest_siuguarani.controller;

import java.util.Date;
import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import ar.com.bmw_x6.api_rest_siuguarani.dto.EstudianteDTO;
import ar.com.bmw_x6.api_rest_siuguarani.dto.HistoriaAcademicaDTO;
import ar.com.bmw_x6.api_rest_siuguarani.service.ServicioEstudiante;
import ar.com.bmw_x6.api_rest_siuguarani.util.ApiResponse;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;

@RestController()
@RequestMapping("v1/estudiante")
@Tag(name = "Estudiantes", description = "Operaciones relacionadas con los estudiantes.")
public class ControladorEstudiante {

	@Autowired
	private ServicioEstudiante servicioEstudiante;

	@Operation(summary = "Listar todos los estudiantes")
	@GetMapping("/estudiantes")
	public ResponseEntity<ApiResponse<List<EstudianteDTO>>> getTodosEstudiantes(
			@RequestParam(required = false) Integer LU, @RequestParam(required = false) Integer idCarrera,
			@RequestParam(required = false) String nombre, @RequestParam(required = false) String apellido,
			@RequestParam(required = false) String email, @RequestParam(required = false) Date fechaNacimiento,
			@RequestParam(required = false) String locOrigen) {

		try {
			List<EstudianteDTO> lista = servicioEstudiante.getEstudiantes(LU, idCarrera, nombre, apellido, email,
					fechaNacimiento, locOrigen);
			return ResponseEntity.ok(new ApiResponse<>(lista));
		} catch (Exception ex) {
			ApiResponse<List<EstudianteDTO>> errorResp = new ApiResponse<>(
					"Error al listar los estudiantes: " + ex.getMessage(), "ESTUDIANTE_LIST_ERROR", null);
			return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body(errorResp);
		}
	}

	@Operation(summary = "Obtener la historica academica de un estudiante por LU")
	@GetMapping("/historia-academica")
	public ResponseEntity<ApiResponse<List<HistoriaAcademicaDTO>>> getHistoriaAcademica(@RequestParam(required = false) Integer lu,
			@RequestParam(required = false) Integer idMateria) {

		if (lu == null || lu <= 0) {
			return ResponseEntity.badRequest().body(new ApiResponse<>("LU inválido", "INVALID_LU", null));
		}

		try {
			List<HistoriaAcademicaDTO> lista = servicioEstudiante.getHistoriaAcademica(lu, idMateria);
			return ResponseEntity.ok(new ApiResponse<>(lista));
		} catch (Exception ex) {
			return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body(new ApiResponse<>(
					"Error al obtener la historia academica: " + ex.getMessage(), "HISTORIA_ACADEMICA_ERROR", null));
		}
	}

}