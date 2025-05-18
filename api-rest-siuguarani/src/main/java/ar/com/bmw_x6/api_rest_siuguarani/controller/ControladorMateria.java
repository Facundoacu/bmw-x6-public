package ar.com.bmw_x6.api_rest_siuguarani.controller;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import ar.com.bmw_x6.api_rest_siuguarani.dto.MateriaDTO;
import ar.com.bmw_x6.api_rest_siuguarani.model.Materia;
import ar.com.bmw_x6.api_rest_siuguarani.service.ServicioMateria;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;

@RestController()
@RequestMapping("/materias")
@Tag(name = "Materias", description = "Operaciones relacionadas con las materias ")
public class ControladorMateria {
    @Autowired
    private ServicioMateria materiaService;

    @Operation(summary = "Listar todas las materias")
    @GetMapping
    public List<MateriaDTO> getAllMaterias() {
        return materiaService.getAllMaterias();
    }

    @Operation(summary = "Listar materias por carrera")
    @GetMapping("/carrera/{idCarrera}")
    public List<MateriaDTO> getMateriasByCarrera(@PathVariable Integer idCarrera) {
        return materiaService.getMateriasByCarrera(idCarrera);
    }

    @Operation(summary = "Buscar materia por nombre")
    @GetMapping("/nombre/{nombre}")
    public MateriaDTO getMateriaByNombre(@PathVariable String nombre) {
        return materiaService.getMateriaByNombre(nombre).orElse(null);
    }

    @Operation(summary = "Obtener año académico por nombre de materia")
    @GetMapping("/anio-academico/{nombre}")
    public Integer getAnioAcademico(@PathVariable String nombre) {
        return materiaService.getAnioAcademico(nombre).orElse(null);
    }

    @Operation(summary = "Obtener cuatrimestre por nombre de materia")
    @GetMapping("/cuatrimestre/{nombre}")
    public Integer getCuatrimestre(@PathVariable String nombre) {
        return materiaService.getCuatrimestre(nombre).orElse(null);
    }

    @Operation(summary = "Obtener profesor por nombre de materia")
    @GetMapping("/profesor/{nombre}")
    public String getProfesor(@PathVariable String nombre) {
        return materiaService.getProfesor(nombre).orElse("No asignado");
    }

	
}