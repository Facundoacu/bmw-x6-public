package ar.com.bmw_x6.api_rest_siuguarani.model;

import java.util.ArrayList;
import java.util.Date;
import java.util.List;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.OneToMany;
import jakarta.persistence.Table;
import lombok.Getter;
import lombok.Setter;

@Entity
@Table(name = "estudiante")
@Getter
@Setter
public class Estudiante {
	
	@Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer LU;
	
	@Column(name = "DNI")
	private String DNI;
	
	@Column(name = "apellido")
	private String apellido;
	
	@Column(name = "nombre")
	private String nombre;
	
	@Column(name = "e_mail")
	private String email;
	
	@Column(name = "fecha_nacimiento")
	private Date fechaNacimiento;
	
	@Column(name = "loc_origen")
	private String localidadOrigen;
	
	@OneToMany(mappedBy = "estudiante")
    private List<CarreraEstudiante> carreras = new ArrayList<>();

	public Integer getLU() {
		return LU;
	}

	public String getDNI() {
		return DNI;
	}

	public String getApellido() {
		return apellido;
	}

	public String getNombre() {
		return nombre;
	}

	public String getEmail() {
		return email;
	}

	public Date getFechaNacimiento() {
		return fechaNacimiento;
	}

	public String getLocalidadOrigen() {
		return localidadOrigen;
	}

	public List<CarreraEstudiante> getCarreras() {
		return carreras;
	}
	
	
}
