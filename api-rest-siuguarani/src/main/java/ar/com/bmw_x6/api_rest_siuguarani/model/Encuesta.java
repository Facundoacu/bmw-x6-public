
package ar.com.bmw_x6.api_rest_siuguarani.model;

import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;

@Entity
@Table(name = "encuesta")
@Getter
@Setter
public class Encuesta {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_encuesta")
    private Integer idEncuesta;

    @ManyToOne
    @JoinColumn(name = "id_profesor", nullable = false)
    private Profesor profesor;

    @ManyToOne
    @JoinColumn(name = "id_materia", nullable = false)
    private Materia materia;

    @Column(name = "valoracion_academica")
    private Integer valoracionAcademica;
    
    @Column(name = "respeto")
    private Integer respeto;
    
    @Column(name = "asistencia")
    private Integer asistencia;
    
    @Column(name = "puntualidad")
    private Integer puntualidad;
    
    @Column(name = "quejas")
    private Integer quejas;
    @Column(name= "texto")
    private String texto;
    
    
	public String getTexto() {
		return texto;
	}

	public void setTexto(String text) {
		this.texto = text;
	}

	public Integer getIdEncuesta() {
		return idEncuesta;
	}

	public Profesor getProfesor() {
		return profesor;
	}

	public Materia getMateria() {
		return materia;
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
