package ar.com.bmw_x6.api_rest_siuguarani.model;

import java.time.LocalDate;
import java.util.ArrayList;
import java.util.List;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.FetchType;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.OneToMany;
import jakarta.persistence.Table;
import lombok.Getter;
import lombok.Setter;

@Entity
@Table(name = "profesor")
@Getter 
@Setter
public class Profesor {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_profesor")
    private Integer idProfesor;

    @Column(name = "apellido", nullable = false)
    private String apellido;

    @Column(name = "nombre", nullable = false)
    private String nombre;

    @Column(name = "fecha_nac", nullable = false)
    private LocalDate fechaNac;

    @Column(name = "e_mail", nullable = false)
    private String email;

    @Column(name = "antiguedad", nullable = false)
    private Integer antiguedad;

    // relación a la tabla intermedia ProfesorMateria
    @OneToMany(mappedBy = "profesor", fetch = FetchType.LAZY)
    private List<ProfesorMateria> dictaMaterias = new ArrayList<>();
    
    public Integer getIdProfesor() {
    	return idProfesor;
    }
    public String getNombre() {
    	return nombre;
    }
	//@Override
	//public String toString() {
		//return this.getNombre() + " " + this.getApellido() + " " + this.getDictaMaterias();
	public String getApellido() {
		return apellido;
	}
	public LocalDate getFechaNac() {
		return fechaNac;
	}
	public String getEmail() {
		return email;
	}
	public Integer getAntiguedad() {
		return antiguedad;
	}
	public List<ProfesorMateria> getDictaMaterias() {
		return dictaMaterias;
	}
    
	//}
    
    
}