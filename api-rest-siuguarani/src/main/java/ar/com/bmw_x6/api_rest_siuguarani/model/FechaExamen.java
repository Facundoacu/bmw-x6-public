package ar.com.bmw_x6.api_rest_siuguarani.model;

import java.time.LocalDateTime;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Id;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.ManyToOne;
import jakarta.persistence.Table;
import lombok.Getter;
import lombok.Setter;

@Entity
@Table(name = "fecha_examen")
@Getter
@Setter
public class FechaExamen {
    
    @Id
    @Column(name = "fecha")
    private LocalDateTime fecha;
    
    @ManyToOne
    @JoinColumn(name = "id_materia", referencedColumnName = "id_materia", nullable = false)
    private Materia materia;
    
    @ManyToOne
    @JoinColumn(name = "id_profesor", referencedColumnName = "id_profesor", nullable = false)
    private Profesor profesor;
    
    @Column(name = "turno_mesa", length = 20)
    private String turnoMesa;
    
    @Column(name = "aula", length = 45)
    private String aula;

	public LocalDateTime getFecha() {
		return fecha;
	}

	public Materia getMateria() {
		return materia;
	}

	public Profesor getProfesor() {
		return profesor;
	}

	public String getTurnoMesa() {
		return turnoMesa;
	}

	public String getAula() {
		return aula;
	}
    
    
    
}
