package ar.com.bmw_x6.api_rest_siuguarani.dto;

import lombok.Getter;
import lombok.Setter;

@Getter 
@Setter
public class DictaDTO {
    private Integer idProfesor;
    private Integer idMateria;
    private Integer antiguedadMateria;
    private String rol;
	public Integer getIdProfesor() {
		return idProfesor;
	}
	public void setIdProfesor(Integer idProfesor) {
		this.idProfesor = idProfesor;
	}
	public Integer getIdMateria() {
		return idMateria;
	}
	public void setIdMateria(Integer idMateria) {
		this.idMateria = idMateria;
	}
	public Integer getAntiguedadMateria() {
		return antiguedadMateria;
	}
	public void setAntiguedadMateria(Integer antiguedadMateria) {
		this.antiguedadMateria = antiguedadMateria;
	}
	public String getRol() {
		return rol;
	}
	public void setRol(String rol) {
		this.rol = rol;
	}


    
}