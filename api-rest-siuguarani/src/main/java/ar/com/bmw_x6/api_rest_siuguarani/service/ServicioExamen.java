package ar.com.bmw_x6.api_rest_siuguarani.service;

import java.time.LocalDateTime;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;

import ar.com.bmw_x6.api_rest_siuguarani.dto.EvaluacionDTO;
import ar.com.bmw_x6.api_rest_siuguarani.model.FechaExamen;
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
    
    public Page<EvaluacionDTO> getEvaluacionesRecientes(Pageable pageable) {
        return fechaExamenRepository.findAll(pageable).map(this::toDTO);
    }

    private EvaluacionDTO toDTO(FechaExamen fechaExamen) {
        EvaluacionDTO dto = new EvaluacionDTO();
        dto.setMateria(fechaExamen.getMateria().getNombMateria());
        dto.setFecha(fechaExamen.getFecha().toString());
        dto.setInscriptos(0);
        dto.setMesaEvaluadora(fechaExamen.getProfesor() != null ? fechaExamen.getProfesor().getNombre() : "Sin asignar");
        dto.setActa("N/A"); 
        return dto;
    }

}