package ar.com.bmw_x6.api_rest_siuguarani.model;

import java.util.Date;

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
@Table(name = "carrera_estudiante")
@IdClass(CarreraEstudiantePK.class)
@Getter
@Setter
public class CarreraEstudiante {

    @Id
    @Column(name = "id_carrera")
    private Integer idCarrera;

    @Id
    @Column(name = "id_estudiante")
    private Integer idEstudiante;

    @Column(name = "promedio")
    private Integer promedio;

    @ManyToOne
    @JoinColumn(name = "id_carrera", insertable = false, updatable = false)
    private Carrera carrera;

    @ManyToOne
    @JoinColumn(name = "id_estudiante", insertable = false, updatable = false)
    private Estudiante estudiante;
    
    @Column(name = "fecha_inscripcion")
    private Date fechaInscripcion;

	public Integer getIdCarrera() {
		return idCarrera;
	}

	public Integer getIdEstudiante() {
		return idEstudiante;
	}

	public Integer getPromedio() {
		return promedio;
	}

	public Carrera getCarrera() {
		return carrera;
	}

	public Estudiante getEstudiante() {
		return estudiante;
	}

	public Date getFechaInscripcion() {
		return fechaInscripcion;
	}
    
}