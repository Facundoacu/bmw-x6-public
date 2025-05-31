package ar.com.bmw_x6.api_rest_siuguarani.model;

import jakarta.persistence.Column;
import jakarta.persistence.EmbeddedId;
import jakarta.persistence.Entity;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.ManyToOne;
import jakarta.persistence.Table;
import lombok.Getter;
import lombok.Setter;

@Entity
@Table(name = "dicta")
@Getter
@Setter
public class Dicta {

    @EmbeddedId
    private DictaId id;

    @ManyToOne
    @JoinColumn(name = "id_profesor", insertable = false, updatable = false)
    private Profesor profesor;

    @ManyToOne
    @JoinColumn(name = "id_materia", insertable = false, updatable = false)
    private Materia materia;

    @Column
    private String rol;

    @Column(name = "antiguedad_materia")
    private Integer antiguedadMateria;

	public DictaId getId() {
		return id;
	}

	public Profesor getProfesor() {
		return profesor;
	}

	public Materia getMateria() {
		return materia;
	}

	public String getRol() {
		return rol;
	}

	public Integer getAntiguedadMateria() {
		return antiguedadMateria;
	}
    
    

}
