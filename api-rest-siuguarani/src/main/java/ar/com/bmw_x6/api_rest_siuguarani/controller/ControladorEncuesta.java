package ar.com.bmw_x6.api_rest_siuguarani.controller;

import ar.com.bmw_x6.api_rest_siuguarani.dto.EncuestaDTO;
import ar.com.bmw_x6.api_rest_siuguarani.service.ServicioEncuesta;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/v1/encuestas")
@Tag(name = "Encuesta", description = "Operaciones relacionadas con las encuestas")
public class ControladorEncuesta {

    @Autowired
    private ServicioEncuesta servicioEncuesta;
    @Operation(summary = "Listar encuestas")
    @GetMapping
    public List<EncuestaDTO> getEncuesta(){
    	return servicioEncuesta.getEncuestas();
    }
    @Operation(summary = "Listar encuestas de un profesor (todas las materias)")
    @GetMapping("/profesor/{idProfesor}")
    public List<EncuestaDTO> getEncuestasPorProfesor(@PathVariable Integer idProfesor) {
        return servicioEncuesta.getEncuestasPorProfesor(idProfesor);
    }

    @Operation(summary = "Listar encuestas de una materia (todos los profesores)")
    @GetMapping("/materia/{idMateria}")
    public List<EncuestaDTO> getEncuestasPorMateria(@PathVariable Integer idMateria) {
        return servicioEncuesta.getEncuestasPorMateria(idMateria);
    }
}

