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

	public Integer getIdProfesor() {
		return idProfesor;
	}

	public void setIdProfesor(Integer idProfesor) {
		this.idProfesor = idProfesor;
	}

	public String getApellido() {
		return apellido;
	}

	public void setApellido(String apellido) {
		this.apellido = apellido;
	}

	public String getNombre() {
		return nombre;
	}

	public void setNombre(String nombre) {
		this.nombre = nombre;
	}

	public LocalDate getFechaNac() {
		return fechaNac;
	}

	public void setFechaNac(LocalDate fechaNac) {
		this.fechaNac = fechaNac;
	}

	public String getEmail() {
		return email;
	}

	public void setEmail(String email) {
		this.email = email;
	}

	public Integer getAntiguedad() {
		return antiguedad;
	}

	public void setAntiguedad(Integer antiguedad) {
		this.antiguedad = antiguedad;
	}

	public List<DictaMateriaDTO> getDictaMaterias() {
		return dictaMaterias;
	}

	public void setDictaMaterias(List<DictaMateriaDTO> dictaMaterias) {
		this.dictaMaterias = dictaMaterias;
	}
	
	
}
