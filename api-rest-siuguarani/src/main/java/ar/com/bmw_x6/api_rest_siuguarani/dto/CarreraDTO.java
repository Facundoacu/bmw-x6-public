package ar.com.bmw_x6.api_rest_siuguarani.dto;

import java.util.List;

import lombok.Data;

@Data
public class CarreraDTO {
    private Integer idCarrera;
    private String nombre;
    private Integer duracion;
    private List<MateriaDTO> materias;
	public Integer getIdCarrera() {
		return idCarrera;
	}
	public void setIdCarrera(Integer idCarrera) {
		this.idCarrera = idCarrera;
	}
	public String getNombre() {
		return nombre;
	}
	public void setNombre(String nombre) {
		this.nombre = nombre;
	}
	public Integer getDuracion() {
		return duracion;
	}
	public void setDuracion(Integer duracion) {
		this.duracion = duracion;
	}
	public List<MateriaDTO> getMaterias() {
		return materias;
	}
	public void setMaterias(List<MateriaDTO> materias) {
		this.materias = materias;
	}
    
    
}