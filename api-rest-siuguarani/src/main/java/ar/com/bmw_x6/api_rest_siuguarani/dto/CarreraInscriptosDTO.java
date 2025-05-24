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
}