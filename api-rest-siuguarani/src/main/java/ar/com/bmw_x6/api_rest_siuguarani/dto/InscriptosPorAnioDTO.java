package ar.com.bmw_x6.api_rest_siuguarani.dto;

import java.util.List;

import lombok.Data;

@Data
public class InscriptosPorAnioDTO {
    private Integer anio;
    private List<CarreraInscriptosDTO> carreras;
	public Integer getAnio() {
		return anio;
	}
	public void setAnio(Integer anio) {
		this.anio = anio;
	}
	public List<CarreraInscriptosDTO> getCarreras() {
		return carreras;
	}
	public void setCarreras(List<CarreraInscriptosDTO> carreras) {
		this.carreras = carreras;
	}
    
}