package ar.com.bmw_x6.api_rest_siuguarani.dto;

import lombok.Data;

@Data
public class HistoriaAcademicaDTO {
    private Integer idHistAcademica;
    private Integer idAlumno;
    private Integer idMateria;
    private String materia;
    private Integer notaCursada;
    private Boolean promocion;
    private ExamenDTO examen;
	public Integer getIdHistAcademica() {
		return idHistAcademica;
	}
	public void setIdHistAcademica(Integer idHistAcademica) {
		this.idHistAcademica = idHistAcademica;
	}
	public Integer getIdAlumno() {
		return idAlumno;
	}
	public void setIdAlumno(Integer idAlumno) {
		this.idAlumno = idAlumno;
	}
	public Integer getIdMateria() {
		return idMateria;
	}
	public void setIdMateria(Integer idMateria) {
		this.idMateria = idMateria;
	}
	public String getMateria() {
		return materia;
	}
	public void setMateria(String materia) {
		this.materia = materia;
	}
	public Integer getNotaCursada() {
		return notaCursada;
	}
	public void setNotaCursada(Integer notaCursada) {
		this.notaCursada = notaCursada;
	}
	public Boolean getPromocion() {
		return promocion;
	}
	public void setPromocion(Boolean promocion) {
		this.promocion = promocion;
	}
	public ExamenDTO getExamen() {
		return examen;
	}
	public void setExamen(ExamenDTO examen) {
		this.examen = examen;
	}
    
    
}
