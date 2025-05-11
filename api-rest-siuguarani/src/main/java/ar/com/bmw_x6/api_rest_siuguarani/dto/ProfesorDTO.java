package ar.com.bmw_x6.api_rest_siuguarani.dto;

import java.time.LocalDate;
import java.util.List;

import lombok.Data;

@Data
public class ProfesorDTO {
	private Integer idProfesor;
	private String apellido;
	private String nombre;
	private LocalDate fechaNac;
	private String email;
	private Integer antiguedad;
	private List<DictaMateriaDTO> dictaMaterias;

	public ProfesorDTO(Integer idProfesor, String apellido, String nombre, LocalDate fechaNac, String email,
			Integer antiguedad, List<DictaMateriaDTO> dictaMaterias) {
		this.idProfesor = idProfesor;
		this.apellido = apellido;
		this.nombre = nombre;
		this.fechaNac = fechaNac;
		this.email = email;
		this.antiguedad = antiguedad;
		this.dictaMaterias = dictaMaterias;
	}
}
