package ar.com.bmw_x6.api_rest_siuguarani.model;

import java.io.Serializable;

import lombok.Getter;
import lombok.Setter;

@Getter @Setter
public class ProfesorMateriaPK implements Serializable {
	private static final long serialVersionUID = 2441439304543584311L;
	
	private Integer idProfesor;
	private Integer idMateria;
	
}
