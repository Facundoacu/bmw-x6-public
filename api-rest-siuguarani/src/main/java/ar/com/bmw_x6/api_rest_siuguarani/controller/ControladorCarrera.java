package ar.com.bmw_x6.api_rest_siuguarani.controller;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import ar.com.bmw_x6.api_rest_siuguarani.dto.CarreraDTO;
import ar.com.bmw_x6.api_rest_siuguarani.dto.CarreraInscriptosDTO;
import ar.com.bmw_x6.api_rest_siuguarani.dto.InscriptosPorAnioDTO;
import ar.com.bmw_x6.api_rest_siuguarani.model.Carrera;
import ar.com.bmw_x6.api_rest_siuguarani.service.ServicioCarrera;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;

@RestController()
@RequestMapping("v1/carrera")
@Tag(name = "Carreras", description = "Operaciones relacionadas a las carreras universitarias")
public class ControladorCarrera {

	@Autowired
	private ServicioCarrera servicioCarrera;

	@Operation(summary = "Listar todas las carreras (opcionalmente filtradas por nombre e id)")
	@GetMapping("/carreras")
	public List<CarreraDTO> getAllCarreras(@RequestParam(name = "nombre", required = false) String nombre,
			@RequestParam(name = "id_carrera", required = false) Integer idCarrera) {
		return servicioCarrera.getCarrerasFiltradas(nombre, idCarrera);
	}

	@Operation(summary = "Listar carreras por facultad")
	@GetMapping("/{idFacultad}")
	public List<Carrera> getCarrerasByFacultad(@PathVariable Integer idFacultad) {
		return servicioCarrera.getCarrerasByFacultad(idFacultad);
	}
	
	@Operation(summary = "Cantidad de inscriptos por carrera")
	@GetMapping("/inscriptos-por-carrera")
	public List<CarreraInscriptosDTO> getInscriptosPorCarrera() {
	    return servicioCarrera.getCantidadInscriptosPorCarrera();
	}

	@Operation(summary = "Cantidad de inscriptos por año y carrera")
	@GetMapping("/inscriptos-por-anio")
	public List<InscriptosPorAnioDTO> getInscriptosPorAnioYCarrera() {
	    return servicioCarrera.getCantidadInscriptosPorAnioYCarrera();
	}
}