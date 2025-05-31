package ar.com.bmw_x6.api_rest_siuguarani.model;

import java.util.ArrayList;
import java.util.List;
import java.util.Set;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.ManyToOne;
import jakarta.persistence.OneToMany;
import jakarta.persistence.Table;
import lombok.Getter;
import lombok.Setter;

@Entity
@Table(name = "carrera")
@Getter
@Setter
public class Carrera {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_carrera")
    private Integer idCarrera;

    @Column(name = "nombre", nullable = false, length = 100)
    private String nombre;

    @Column(name = "duracion")
    private Integer duracion;
    
    @OneToMany(mappedBy = "carrera")
    private List<CarreraEstudiante> estudiantes = new ArrayList<>();
    
    @OneToMany(mappedBy = "carrera")
    private Set<Materia> materias;
    
    @ManyToOne
    @JoinColumn(name = "id_facultad", nullable = false)
    private Facultad facultad;

	public Integer getIdCarrera() {
		return idCarrera;
	}

	public String getNombre() {
		return nombre;
	}

	public Integer getDuracion() {
		return duracion;
	}

	public List<CarreraEstudiante> getEstudiantes() {
		return estudiantes;
	}

	public Set<Materia> getMaterias() {
		return materias;
	}

	public Facultad getFacultad() {
		return facultad;
	}
    
    
}
