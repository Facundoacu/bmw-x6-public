package ar.com.bmw_x6.api_rest_siuguarani.dto;

import lombok.Data;

@Data
public class EvaluacionDTO {
    private String materia;
    private String fecha;
    private int inscriptos;
    private String mesaEvaluadora;
    private String acta;
	public String getMateria() {
		return materia;
	}
	public void setMateria(String materia) {
		this.materia = materia;
	}
	public String getFecha() {
		return fecha;
	}
	public void setFecha(String fecha) {
		this.fecha = fecha;
	}
	public int getInscriptos() {
		return inscriptos;
	}
	public void setInscriptos(int inscriptos) {
		this.inscriptos = inscriptos;
	}
	public String getMesaEvaluadora() {
		return mesaEvaluadora;
	}
	public void setMesaEvaluadora(String mesaEvaluadora) {
		this.mesaEvaluadora = mesaEvaluadora;
	}
	public String getActa() {
		return acta;
	}
	public void setActa(String acta) {
		this.acta = acta;
	}
    
}