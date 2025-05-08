package ar.com.bmw_x6.api_rest_siuguarani.controller;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;

import ar.com.bmw_x6.api_rest_siuguarani.model.Career;
import ar.com.bmw_x6.api_rest_siuguarani.model.Materia;
import ar.com.bmw_x6.api_rest_siuguarani.service.CareerService;
import ar.com.bmw_x6.api_rest_siuguarani.service.MateriaService;

@RestController()
@RequestMapping("/materias")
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
	public List<Materia> getMateriasbyCarrera(@PathVariable Integer idCarrera){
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
}
	
	
	