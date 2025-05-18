package ar.com.bmw_x6.api_rest_siuguarani.controller;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import ar.com.bmw_x6.api_rest_siuguarani.dto.DictaDTO;
import ar.com.bmw_x6.api_rest_siuguarani.service.ServicioDicta;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;

@RestController()
@RequestMapping("/dicta")
@Tag(name = "Dicta", description = "Operaciones relacionadas con el dictado de materias ")
public class ControladorDicta {
	 @Autowired
	    private ServicioDicta dictaService;

	    // 23) Obtener materias dictadas por un profesor
	    @Operation(summary = "Obtener materias dictadas por un profesor")
	    @GetMapping("/materias/{idProfesor}")
	    public List<DictaDTO> getMateriasDictadas(@PathVariable Integer idProfesor) {
	        return dictaService.getMateriasDictadasPorProfesor(idProfesor);
	    }

	    // 22) Obtener profesores que dictan una materia
	    @Operation(summary = "Obtener profesores que dictan una materia")
	    @GetMapping("/profesores/{nombreMateria}")
	    public List<DictaDTO> getProfesoresQueDictanMateria(@PathVariable String nombreMateria) {
	        return dictaService.getProfesoresQueDictanMateria(nombreMateria);
	    }

	    // 24) Obtener el rol del profesor en una materia
	    @GetMapping("/rol/{idMateria}/{idProfesor}")
	    public String getRol(@PathVariable Integer idMateria, @PathVariable Integer idProfesor) {
	        String rol = dictaService.getRolProfesorEnMateria(idMateria, idProfesor);
	        if (rol == null) {
	            return "";
	        }
	        return rol;
	    }
}