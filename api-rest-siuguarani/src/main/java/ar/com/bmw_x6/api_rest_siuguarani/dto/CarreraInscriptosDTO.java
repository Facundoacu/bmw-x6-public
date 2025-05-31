package ar.com.bmw_x6.api_rest_siuguarani.dto;

import lombok.Data;

@Data
public class CarreraInscriptosDTO {
	private Integer idCarrera;
    private String nombre;
    private Long cantidadInscriptos;
    
    public CarreraInscriptosDTO(Integer idCarrera, String nombre, Long cantidadInscriptos) {
		this.idCarrera = idCarrera;
		this.nombre = nombre;
		this.cantidadInscriptos = cantidadInscriptos;
	}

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

	public Long getCantidadInscriptos() {
		return cantidadInscriptos;
	}

	public void setCantidadInscriptos(Long cantidadInscriptos) {
		this.cantidadInscriptos = cantidadInscriptos;
	}
    
}