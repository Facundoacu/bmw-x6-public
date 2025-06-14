package ar.com.bmw_x6.api_rest_siuguarani.dto;

import lombok.AllArgsConstructor;
import lombok.Data;

@Data

public class EncuestaDTO {
    private Integer idEncuesta;
    private Integer idProfesor;
    private String nombreProfesor;
    private Integer idMateria;
    private String nombreMateria;
    private Integer valoracionAcademica;
    private Integer respeto;
    private Integer asistencia;
    private Integer puntualidad;
    private Integer quejas;
    private String texto;
    
	public EncuestaDTO(Integer idEncuesta, Integer idProfesor, String nombreProfesor, Integer idMateria,
			String nombreMateria, Integer valoracionAcademica, Integer respeto, Integer asistencia, Integer puntualidad,
			Integer quejas,String texto) {
		super();
		this.idEncuesta = idEncuesta;
		this.idProfesor = idProfesor;
		this.nombreProfesor = nombreProfesor;
		this.idMateria = idMateria;
		this.nombreMateria = nombreMateria;
		this.valoracionAcademica = valoracionAcademica;
		this.respeto = respeto;
		this.asistencia = asistencia;
		this.puntualidad = puntualidad;
		this.quejas = quejas;
		this.texto=texto;
	}
	public void setIdEncuesta(Integer idEncuesta) {
		this.idEncuesta = idEncuesta;
	}
	public void setIdProfesor(Integer idProfesor) {
		this.idProfesor = idProfesor;
	}
	public void setNombreProfesor(String nombreProfesor) {
		this.nombreProfesor = nombreProfesor;
	}
	public void setIdMateria(Integer idMateria) {
		this.idMateria = idMateria;
	}
	public void setNombreMateria(String nombreMateria) {
		this.nombreMateria = nombreMateria;
	}
	public void setValoracionAcademica(Integer valoracionAcademica) {
		this.valoracionAcademica = valoracionAcademica;
	}
	public void setRespeto(Integer respeto) {
		this.respeto = respeto;
	}
	public void setAsistencia(Integer asistencia) {
		this.asistencia = asistencia;
	}
	public void setPuntualidad(Integer puntualidad) {
		this.puntualidad = puntualidad;
	}
	public void setQuejas(Integer quejas) {
		this.quejas = quejas;
	}
	public Integer getIdEncuesta() {
		return idEncuesta;
	}
	public Integer getIdProfesor() {
		return idProfesor;
	}
	public String getNombreProfesor() {
		return nombreProfesor;
	}
	public Integer getIdMateria() {
		return idMateria;
	}
	public String getNombreMateria() {
		return nombreMateria;
	}
	public Integer getValoracionAcademica() {
		return valoracionAcademica;
	}
	public Integer getRespeto() {
		return respeto;
	}
	public Integer getAsistencia() {
		return asistencia;
	}
	public Integer getPuntualidad() {
		return puntualidad;
	}
	public Integer getQuejas() {
		return quejas;
	}

    
}
