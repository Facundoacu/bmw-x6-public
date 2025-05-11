package ar.com.bmw_x6.api_rest_siuguarani.controller;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import ar.com.bmw_x6.api_rest_siuguarani.model.Materia;
import ar.com.bmw_x6.api_rest_siuguarani.service.ServicioDicta;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;

@RestController()
@RequestMapping("/dicta")
@Tag(name = "Dicta", description = "Operaciones relacionadas con el dictado de materias ")
public class ControladorDicta {

    @Autowired
    private ServicioDicta dictaService;
    @Operation(summary = "Listar todas las materias dictas ")
    @GetMapping("/materias/{idProfesor}")
    public List<Materia> getMateriasDictadas(@PathVariable Integer idProfesor) {
        List<Materia> materias= dictaService.getMateriasDictadasPorProfesor(idProfesor);
        return materias;
    }
}