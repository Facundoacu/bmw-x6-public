package ar.com.bmw_x6.api_rest_siuguarani.model;

import java.io.Serializable;

import lombok.EqualsAndHashCode;
import lombok.Getter;
import lombok.Setter;

@EqualsAndHashCode
@Getter @Setter
public class CorrelativaPK implements Serializable {
	private static final long serialVersionUID = 7217654751314783802L;
	
	private Integer idMateria;
    private Integer idMateriaCorrelativa;
}