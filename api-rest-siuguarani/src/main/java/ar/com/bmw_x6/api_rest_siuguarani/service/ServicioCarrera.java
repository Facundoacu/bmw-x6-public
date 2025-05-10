package ar.com.bmw_x6.api_rest_siuguarani.service;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import ar.com.bmw_x6.api_rest_siuguarani.model.Carrera;
import ar.com.bmw_x6.api_rest_siuguarani.repository.RepositorioCarrera;

@Service
public class ServicioCarrera {

  @Autowired
  private RepositorioCarrera repositorioCarrera;

  public List<Carrera> getCarreras() {
    return repositorioCarrera.findAll();
  }

//  public List<Career> getCarrerasByFacultad(Integer idFacultad) {
//    return careerRepository.findByFacultadIdFacultad(idFacultad);
//  }
}
