package ar.com.bmw_x6.api_rest_siuguarani.service;
import java.util.List;
import java.util.stream.Collectors;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import ar.com.bmw_x6.api_rest_siuguarani.model.Dicta;
import ar.com.bmw_x6.api_rest_siuguarani.model.Materia;
import ar.com.bmw_x6.api_rest_siuguarani.repository.RepositorioDicta;

@Service
public class ServicioDicta {
	@Autowired
    private final RepositorioDicta dictaRepository;

    
    public ServicioDicta(RepositorioDicta dictaRepository) {
        this.dictaRepository = dictaRepository;
    }

    public List<Materia> getMateriasDictadasPorProfesor(Integer profesorId) {
        List<Dicta> dictas = dictaRepository.findById_ProfesorId(profesorId);
        return dictas.stream()
                .map(Dicta::getMateria)
                .collect(Collectors.toList());
    }
}