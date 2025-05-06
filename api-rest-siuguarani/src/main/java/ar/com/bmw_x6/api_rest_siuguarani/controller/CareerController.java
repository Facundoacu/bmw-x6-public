package ar.com.bmw_x6.api_rest_siuguarani.controller;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RestController;

import ar.com.bmw_x6.api_rest_siuguarani.model.Career;
import ar.com.bmw_x6.api_rest_siuguarani.service.CareerService;

@RestController()
public class CareerController {

  @Autowired
  private CareerService careerService;

    @GetMapping("/carreras")
    public List<Career> getAllCarreras() {
        return careerService.getAllCareers();
    }

    @GetMapping("/carreras/{idFacultad}")
    public List<Career> getCarrerasByFacultad(@PathVariable Long idFacultad) {
        return careerService.getCarrerasByFacultad(idFacultad);
    }
}