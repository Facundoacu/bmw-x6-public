package ar.com.bmw_x6.api_rest_siuguarani.service;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import ar.com.bmw_x6.api_rest_siuguarani.model.Career;
import ar.com.bmw_x6.api_rest_siuguarani.model.Materia;
import ar.com.bmw_x6.api_rest_siuguarani.repository.CareerRepository;
import ar.com.bmw_x6.api_rest_siuguarani.repository.MateriaRepository;

@Service
public class MateriaService {

  @Autowired
  private MateriaRepository materiaRepository;

  public List<Materia> getallMaterias() {
    return materiaRepository.findAll();
  }

  public List<Materia> getMateriasbyCarrera(Integer IDcarrera ) {
    return materiaRepository.findByCarrera_IdCarrera(IDcarrera);
  }
}
