package ar.com.bmw_x6.api_rest_siuguarani.controller;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import ar.com.bmw_x6.api_rest_siuguarani.model.Carrera;
import ar.com.bmw_x6.api_rest_siuguarani.service.ServicioCarrera;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;

@RestController()
@RequestMapping("/carreras")
@Tag(name = "Carreras", description = "Operaciones relacionadas a las carreras universitarias")
public class ControladorCarrera {

  @Autowired
  private ServicioCarrera servicioCarrera;

    @Operation(summary = "Listar todas las carreras")
    @GetMapping()
    public List<Carrera> getAllCarreras() {
        return servicioCarrera.getCarreras();
    }

    @Operation(summary = "Listar carreras por facultad")
    @GetMapping("/{idFacultad}")
    public List<Carrera> getCarrerasByFacultad(@PathVariable Integer idFacultad) {
        return servicioCarrera.getCarrerasByFacultad(idFacultad);
    }
}