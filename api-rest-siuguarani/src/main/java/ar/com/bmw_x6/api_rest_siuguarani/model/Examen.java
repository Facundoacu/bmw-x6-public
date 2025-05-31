package ar.com.bmw_x6.api_rest_siuguarani.model;

import java.time.LocalDate;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.ManyToOne;
import jakarta.persistence.Table;
import lombok.Getter;
import lombok.Setter;

@Entity
@Table(name = "examen")
@Getter
@Setter
public class Examen {
    
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_examen")
    private Integer idExamen;
    
    @Column(name = "turno_mesa", length = 20)
    private String turnoMesa;
    
    @ManyToOne
    @JoinColumn(name = "id_materia", referencedColumnName = "id_materia", nullable = false)
    private Materia materia;
    
    @ManyToOne
    @JoinColumn(name = "id_profesor", referencedColumnName = "id_profesor")
    private Profesor profesor;
    
    @Column(name = "fecha")
    private LocalDate fecha;
    
    @Column(name = "nota")
    private Integer nota;

	public Integer getIdExamen() {
		return idExamen;
	}

	public String getTurnoMesa() {
		return turnoMesa;
	}

	public Materia getMateria() {
		return materia;
	}

	public Profesor getProfesor() {
		return profesor;
	}

	public LocalDate getFecha() {
		return fecha;
	}

	public Integer getNota() {
		return nota;
	}
    
    
}