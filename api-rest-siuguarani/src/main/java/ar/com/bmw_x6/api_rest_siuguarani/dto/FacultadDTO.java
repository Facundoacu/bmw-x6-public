package ar.com.bmw_x6.api_rest_siuguarani.dto;

import java.util.List;

import lombok.Data;

@Data
public class FacultadDTO {
    private Integer idFacultad;
    private String nombre;
    private String dirSede;
    private List<CarreraDTO> carreras;
	public Integer getIdFacultad() {
		return idFacultad;
	}
	public void setIdFacultad(Integer idFacultad) {
		this.idFacultad = idFacultad;
	}
	public String getNombre() {
		return nombre;
	}
	public void setNombre(String nombre) {
		this.nombre = nombre;
	}
	public String getDirSede() {
		return dirSede;
	}
	public void setDirSede(String dirSede) {
		this.dirSede = dirSede;
	}
	public List<CarreraDTO> getCarreras() {
		return carreras;
	}
	public void setCarreras(List<CarreraDTO> carreras) {
		this.carreras = carreras;
	}


}