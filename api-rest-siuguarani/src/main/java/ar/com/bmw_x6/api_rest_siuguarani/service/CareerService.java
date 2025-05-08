package ar.com.bmw_x6.api_rest_siuguarani.service;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import ar.com.bmw_x6.api_rest_siuguarani.model.Career;
import ar.com.bmw_x6.api_rest_siuguarani.repository.CareerRepository;

@Service
public class CareerService {

  @Autowired
  private CareerRepository careerRepository;

  public List<Career> getAllCareers() {
    return careerRepository.findAll();
  }
/*
  public List<Career> getCarrerasByFacultad(Integer idFacultad) {
    return careerRepository.findByFacultadIdFacultad(idFacultad);
  }*/
}
