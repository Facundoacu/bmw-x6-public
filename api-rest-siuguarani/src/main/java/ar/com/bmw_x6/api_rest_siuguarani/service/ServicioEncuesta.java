package ar.com.bmw_x6.api_rest_siuguarani.service;

import java.util.List;
import java.util.stream.Collectors;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import ar.com.bmw_x6.api_rest_siuguarani.dto.EncuestaDTO;
import ar.com.bmw_x6.api_rest_siuguarani.model.Encuesta;
import ar.com.bmw_x6.api_rest_siuguarani.repository.RepositorioEncuesta;


@Service
public class ServicioEncuesta {

    @Autowired
    private RepositorioEncuesta repositorioEncuesta;

    public List<EncuestaDTO> getEncuestasPorProfesor(Integer idProfesor) {
        return repositorioEncuesta.findByProfesor_IdProfesor(idProfesor).stream()
                .map(this::toDTO)
                .collect(Collectors.toList());
    }

    public List<EncuestaDTO> getEncuestasPorMateria(Integer idMateria) {
        return repositorioEncuesta.findByMateria_IdMateria(idMateria).stream()
                .map(this::toDTO)
                .collect(Collectors.toList());
    }
    
    public List<EncuestaDTO> getEncuestas(){
    	 return repositorioEncuesta.findAll().stream()
                 .map(this::toDTO)
                 .collect(Collectors.toList());
    }
    private EncuestaDTO toDTO(Encuesta e) {
        return new EncuestaDTO(
                e.getIdEncuesta(),
                e.getProfesor().getIdProfesor(),
                e.getProfesor().getNombre(),
                e.getMateria().getIdMateria(),
                e.getMateria().getNombMateria(),
                e.getValoracionAcademica(),
                e.getRespeto(),
                e.getAsistencia(),
                e.getPuntualidad(),
                e.getQuejas(),
                e.getTexto()
        );
    }
}
