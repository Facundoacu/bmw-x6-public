package ar.com.bmw_x6.api_rest_siuguarani.model;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.FetchType;
import jakarta.persistence.Id;
import jakarta.persistence.IdClass;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.ManyToOne;
import jakarta.persistence.Table;
import lombok.Getter;
import lombok.Setter;

@Entity
@Table(name = "correlativa")
@IdClass(CorrelativaPK.class)
@Getter @Setter
public class Correlativa {

    @Id
    @Column(name = "id_materia")
    private Integer idMateria;

    @Id
    @Column(name = "id_materia_correlativa")
    private Integer idMateriaCorrelativa;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "id_materia", insertable = false, updatable = false)
    private Materia materia;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "id_materia_correlativa", insertable = false, updatable = false)
    private Materia correlativa;

	public Integer getIdMateria() {
		return idMateria;
	}

	public Integer getIdMateriaCorrelativa() {
		return idMateriaCorrelativa;
	}

	public Materia getMateria() {
		return materia;
	}

	public Materia getCorrelativa() {
		return correlativa;
	}
    
}
