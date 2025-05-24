package ar.com.bmw_x6.api_rest_siuguarani.service;

import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.jpa.domain.Specification;
import org.springframework.stereotype.Service;

import ar.com.bmw_x6.api_rest_siuguarani.dto.CarreraDTO;
import ar.com.bmw_x6.api_rest_siuguarani.dto.CarreraInscriptosDTO;
import ar.com.bmw_x6.api_rest_siuguarani.dto.InscriptosPorAnioDTO;
import ar.com.bmw_x6.api_rest_siuguarani.dto.MateriaDTO;
import ar.com.bmw_x6.api_rest_siuguarani.model.Carrera;
import ar.com.bmw_x6.api_rest_siuguarani.repository.RepositorioCarrera;
import ar.com.bmw_x6.api_rest_siuguarani.repository.RepositorioCarreraEstudiante;
import ar.com.bmw_x6.api_rest_siuguarani.util.InscriptosPorAnioCarreraRaw;

@Service
public class ServicioCarrera {

	@Autowired
	private RepositorioCarrera repositorioCarrera;
	
	@Autowired
    private RepositorioCarreraEstudiante repositorioCarreraEstudiante;

	public List<Carrera> getCarreras() {
		return repositorioCarrera.findAll();
	}

	public List<Carrera> getCarrerasByFacultad(Integer idFacultad) {
		return repositorioCarrera.findByFacultad_IdFacultad(idFacultad);
	}

	public List<CarreraDTO> getCarrerasFiltradas(String nombre, Integer idCarrera) {
		Specification<Carrera> spec = Specification.where(null);

		if (nombre != null && !nombre.isBlank()) {
			spec = spec
					.and((root, query, cb) -> cb.like(cb.lower(root.get("nombre")), "%" + nombre.toLowerCase() + "%"));
		}
		if (idCarrera != null) {
			spec = spec.and((root, query, cb) -> cb.equal(root.get("idCarrera"), idCarrera));
		}

		List<Carrera> carrerasFiltradas = repositorioCarrera.findAll(spec);

		return carrerasFiltradas.stream().map(this::convertirADTO).collect(Collectors.toList());
	}

	private CarreraDTO convertirADTO(Carrera c) {
		CarreraDTO dto = new CarreraDTO();
		dto.setIdCarrera(c.getIdCarrera());
		dto.setNombre(c.getNombre());
		dto.setDuracion(c.getDuracion());

		List<MateriaDTO> materias = c.getMaterias().stream().map(m -> {
			MateriaDTO md = new MateriaDTO();
			md.setIdMateria(m.getIdMateria());
			md.setNombre(m.getNombMateria());
			return md;
		}).collect(Collectors.toList());

		dto.setMaterias(materias);
		return dto;
	}
	
	public List<CarreraInscriptosDTO> getCantidadInscriptosPorCarrera() {
        return repositorioCarreraEstudiante.contarInscriptosPorCarrera();
    }
	
	public List<InscriptosPorAnioDTO> getCantidadInscriptosPorAnioYCarrera() {
        List<InscriptosPorAnioCarreraRaw> datos = repositorioCarreraEstudiante.contarInscriptosPorAnioYCarrera();
        Map<Integer, List<CarreraInscriptosDTO>> agrupado = new LinkedHashMap<>();

        for (InscriptosPorAnioCarreraRaw row : datos) {
            agrupado
                .computeIfAbsent(row.getAnio(), a -> new ArrayList<>())
                .add(new CarreraInscriptosDTO(row.getIdCarrera(), row.getNombre(), row.getCantidadInscriptos()));
        }

        List<InscriptosPorAnioDTO> resultado = new ArrayList<>();
        for (Map.Entry<Integer, List<CarreraInscriptosDTO>> entry : agrupado.entrySet()) {
            InscriptosPorAnioDTO dto = new InscriptosPorAnioDTO();
            dto.setAnio(entry.getKey());
            dto.setCarreras(entry.getValue());
            resultado.add(dto);
        }

        return resultado;
    }
}
