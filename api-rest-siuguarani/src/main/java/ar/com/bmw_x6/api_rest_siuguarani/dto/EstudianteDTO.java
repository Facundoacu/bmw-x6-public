package ar.com.bmw_x6.api_rest_siuguarani.dto;

import java.util.Date;

import lombok.Data;

@Data
public class EstudianteDTO {
    private Integer LU;
    private String DNI;
    private String apellido;
    private String nombre;
    private String email;
    private Date fechaNacimiento;
    private String localidadOrigen;
	public Integer getLU() {
		return LU;
	}
	public void setLU(Integer lU) {
		LU = lU;
	}
	public String getDNI() {
		return DNI;
	}
	public void setDNI(String dNI) {
		DNI = dNI;
	}
	public String getApellido() {
		return apellido;
	}
	public void setApellido(String apellido) {
		this.apellido = apellido;
	}
	public String getNombre() {
		return nombre;
	}
	public void setNombre(String nombre) {
		this.nombre = nombre;
	}
	public String getEmail() {
		return email;
	}
	public void setEmail(String email) {
		this.email = email;
	}
	public Date getFechaNacimiento() {
		return fechaNacimiento;
	}
	public void setFechaNacimiento(Date fechaNacimiento) {
		this.fechaNacimiento = fechaNacimiento;
	}
	public String getLocalidadOrigen() {
		return localidadOrigen;
	}
	public void setLocalidadOrigen(String localidadOrigen) {
		this.localidadOrigen = localidadOrigen;
	}
    
    
}