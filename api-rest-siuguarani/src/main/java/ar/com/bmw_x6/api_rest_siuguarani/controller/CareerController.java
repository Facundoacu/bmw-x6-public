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
import ar.com.bmw_x6.api_rest_siuguarani.service.CareerService;

@RestController()
@RequestMapping("/carreras")
@Tag(name = "Carreras", description = "Operaciones relacionadas a las carreras universitarias")
public class CareerController {

  @Autowired
  private CareerService careerService;

    @Operation(summary = "Listar todas las carreras")
    @GetMapping()
    public List<Career> getAllCarreras() {
        return careerService.getAllCareers();
    }
/*
    @Operation(summary = "Listar carreras por facultad")
    @GetMapping("/{idFacultad}")
    public List<Career> getCarrerasByFacultad(@PathVariable Integer idFacultad) {
        return careerService.getCarrerasByFacultad(idFacultad);
    }*/
}