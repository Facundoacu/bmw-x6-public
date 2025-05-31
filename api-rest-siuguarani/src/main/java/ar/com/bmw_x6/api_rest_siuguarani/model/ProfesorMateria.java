package ar.com.bmw_x6.api_rest_siuguarani.model;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Id;
import jakarta.persistence.IdClass;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.ManyToOne;
import jakarta.persistence.Table;
import lombok.Getter;
import lombok.Setter;

@Entity
@Table(name = "dicta")
@IdClass(ProfesorMateriaPK.class)
@Getter @Setter
public class ProfesorMateria {
    @Id
    @Column(name = "id_profesor")
    private Integer idProfesor;

    @Id
    @Column(name = "id_materia")
    private Integer idMateria;

    @Column(name = "rol")
    private String rol;

    @Column(name = "antiguedad_materia")
    private Integer antiguedadMateria;

    @ManyToOne
    @JoinColumn(name = "id_profesor", insertable = false, updatable = false)
    private Profesor profesor;

    @ManyToOne
    @JoinColumn(name = "id_materia", insertable = false, updatable = false)
    private Materia materia;
/*
	@Override
	public String toString() {
		return "[" + this.getIdProfesor() + " - " + this.getIdMateria() + "]";
	}*/

	public Integer getIdProfesor() {
		return idProfesor;
	}

	public Integer getIdMateria() {
		return idMateria;
	}

	public String getRol() {
		return rol;
	}

	public Integer getAntiguedadMateria() {
		return antiguedadMateria;
	}

	public Profesor getProfesor() {
		return profesor;
	}

	public Materia getMateria() {
		return materia;
	}
    
    
}
