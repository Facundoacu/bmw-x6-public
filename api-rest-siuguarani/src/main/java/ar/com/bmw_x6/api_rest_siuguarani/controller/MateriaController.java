package ar.com.bmw_x6.api_rest_siuguarani.controller;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import ar.com.bmw_x6.api_rest_siuguarani.dto.EstudianteDTO;
import ar.com.bmw_x6.api_rest_siuguarani.dto.MateriaDTO;
import ar.com.bmw_x6.api_rest_siuguarani.model.Materia;
import ar.com.bmw_x6.api_rest_siuguarani.service.MateriaService;
import ar.com.bmw_x6.api_rest_siuguarani.util.ApiResponse;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;

@RestController()
@RequestMapping("v1/materia")
@Tag(name = "Materias", description = "Operaciones relacionadas con las materias ")
public class MateriaController {

	@Autowired
	private MateriaService materiaService;

	@Operation(summary = "Listar todas las materias")
	@GetMapping()
	public List<Materia> getAllMaterias() {
		return materiaService.getallMaterias();
	}

	@Operation(summary = "Listar todas las materias por carrera")
	@GetMapping("/{idCarrera}")
	public List<Materia> getMateriasbyCarrera(@PathVariable Integer idCarrera) {
		try {
			if (idCarrera == null || idCarrera <= 0) {
				System.out.println("Error el id de carrera tiene que ser un numero positivo no null");
				return null;
			}

			List<Materia> materias = materiaService.getMateriasbyCarrera(idCarrera);

			if (materias.isEmpty()) {
				System.out.println("No se encontraron materias para esa carrera ");
				return null;
			}

			return materias;
		} catch (Exception e) {
			System.out.println("ocurrio un error ");
			return null;

		}
	}

	@Operation(summary = "Listar todas las correlativas dada una materia")
	@GetMapping("/correlativas")
	public ResponseEntity<ApiResponse<List<MateriaDTO>>> getCorrelativas(@RequestParam Integer idMateria) {
		try {
			List<MateriaDTO> materias = materiaService.getCorrelativas(idMateria);
			return ResponseEntity.ok(new ApiResponse<>(materias));
		} catch (Exception e) {
			ApiResponse<List<MateriaDTO>> errorResp = new ApiResponse<>(
					"Error al listar las correlativas: " + e.getMessage(), "CORRELATIVA_LIST_ERROR", null);
			return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body(errorResp);
		}
	}
	
	@Operation(summary = "Obtener las materias que cursa un estudiante por LU")
	@GetMapping("/cursadas")
	public ResponseEntity<ApiResponse<List<MateriaDTO>>> getMateriasCursando(@RequestParam("lu") Integer lu) {
		if (lu == null || lu <= 0) {
			return ResponseEntity.badRequest().body(new ApiResponse<>("LU inválido", "INVALID_LU", null));
		}
		try {
			List<MateriaDTO> lista = materiaService.getMateriasCursando(lu);
			return ResponseEntity.ok(new ApiResponse<>(lista));
		} catch (Exception ex) {
			return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
					.body(new ApiResponse<>("Error al obtener cursadas: " + ex.getMessage(), "CURSADAS_ERROR", null));
		}
	}
}
