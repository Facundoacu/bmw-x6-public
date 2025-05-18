package ar.com.bmw_x6.api_rest_siuguarani.service;

import java.time.LocalDateTime;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import ar.com.bmw_x6.api_rest_siuguarani.repository.FechaExamenRepository;

@Service
public class ServicioExamen {

    //@Autowired
    //private RepositorioExamen repositorioExamen;
    
    @Autowired
    private FechaExamenRepository fechaExamenRepository;
    
    public LocalDateTime getNextFechaExamen(Integer idMateria) {
    	return fechaExamenRepository.findNextFechaExamen(idMateria);
    }

    public LocalDateTime getLastFechaExamen(Integer idMateria) {
    	return fechaExamenRepository.findLastFechaExamen(idMateria);
    }
}