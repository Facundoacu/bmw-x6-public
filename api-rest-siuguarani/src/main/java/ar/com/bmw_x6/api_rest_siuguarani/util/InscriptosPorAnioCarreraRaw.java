package ar.com.bmw_x6.api_rest_siuguarani.util;

import lombok.Getter;
import lombok.Setter;

@Getter @Setter
public class InscriptosPorAnioCarreraRaw {
    private Integer anio;
    private Integer idCarrera;
    private String nombre;
    private Long cantidadInscriptos;

    public InscriptosPorAnioCarreraRaw(Integer anio, Integer idCarrera, String nombre, Long cantidadInscriptos) {
        this.anio = anio;
        this.idCarrera = idCarrera;
        this.nombre = nombre;
        this.cantidadInscriptos = cantidadInscriptos;
    }

	public Integer getAnio() {
		return anio;
	}

	public Integer getIdCarrera() {
		return idCarrera;
	}

	public String getNombre() {
		return nombre;
	}

	public Long getCantidadInscriptos() {
		return cantidadInscriptos;
	}

	
}