package ar.com.bmw_x6.api_rest_siuguarani.dto;

import lombok.Data;

@Data
public class DictaMateriaDTO {
    private Integer idMateria;
    private String nombre;
    private String rol;
    private Integer antiguedadMateria;

    public DictaMateriaDTO(Integer idMateria, String nombre, String rol, Integer antiguedadMateria) {
        this.idMateria = idMateria;
        this.nombre = nombre;
        this.rol = rol;
        this.antiguedadMateria = antiguedadMateria;
    }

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

	public String getRol() {
		return rol;
	}

	public void setRol(String rol) {
		this.rol = rol;
	}

	public Integer getAntiguedadMateria() {
		return antiguedadMateria;
	}

	public void setAntiguedadMateria(Integer antiguedadMateria) {
		this.antiguedadMateria = antiguedadMateria;
	}
    
}