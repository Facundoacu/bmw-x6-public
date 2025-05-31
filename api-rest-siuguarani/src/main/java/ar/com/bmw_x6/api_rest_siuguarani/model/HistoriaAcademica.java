package ar.com.bmw_x6.api_rest_siuguarani.model;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.FetchType;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.ManyToOne;
import jakarta.persistence.Table;
import lombok.Getter;
import lombok.Setter;

@Entity
@Table(name = "historia_academica")
@Getter
@Setter
public class HistoriaAcademica {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_hist_academica")
    private Integer idHistAcademica;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "id_estudiante", nullable = true)
    private Estudiante estudiante;

    
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "id_materia", nullable = true)
    private Materia materia;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "id_cursa", nullable = true)
    private Cursa cursa;

    @Column(name = "nota_cursada")
    private Integer notaCursada;

    @Column(name = "promocion")
    private Boolean promocion;

    @ManyToOne(fetch = FetchType.EAGER)
    @JoinColumn(name = "id_examen", nullable = true)
    private Examen examen;

	public Integer getIdHistAcademica() {
		return idHistAcademica;
	}

	public Estudiante getEstudiante() {
		return estudiante;
	}

	public Materia getMateria() {
		return materia;
	}

	public Cursa getCursa() {
		return cursa;
	}

	public Integer getNotaCursada() {
		return notaCursada;
	}

	public Boolean getPromocion() {
		return promocion;
	}

	public Examen getExamen() {
		return examen;
	}
    
    
    
}
