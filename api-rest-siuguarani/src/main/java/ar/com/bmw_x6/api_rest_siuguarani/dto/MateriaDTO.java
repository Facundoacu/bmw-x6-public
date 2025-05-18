package ar.com.bmw_x6.api_rest_siuguarani.dto;

import lombok.Data;

@Data
public class MateriaDTO {
    private Integer idMateria;
    private String nombre;
    private Integer idCarrera;
    private Integer anioAcademico;
    private Integer cuatrimestre;
    private Integer profesor;
	public Integer getIdMateria() {
		return idMateria;
	}
	public void setIdMateria(Integer idMateria) {
		this.idMateria = idMateria;
	}
	public String getNombre() {
		return nombre;
	}
	public void setNombre(String nombre) {
		this.nombre = nombre;
	}
	public Integer getIdCarrera() {
		return idCarrera;
	}
	public void setIdCarrera(Integer idCarrera) {
		this.idCarrera = idCarrera;
	}
	public Integer getAnioAcademico() {
		return anioAcademico;
	}
	public void setAnioAcademico(Integer anioAcademico) {
		this.anioAcademico = anioAcademico;
	}
	public Integer getCuatrimestre() {
		return cuatrimestre;
	}
	public void setCuatrimestre(Integer cuatrimestre) {
		this.cuatrimestre = cuatrimestre;
	}
	public Integer getProfesor() {
		return profesor;
	}
	public void setProfesor(Integer profesor) {
		this.profesor = profesor;
	}
	
    
    
}