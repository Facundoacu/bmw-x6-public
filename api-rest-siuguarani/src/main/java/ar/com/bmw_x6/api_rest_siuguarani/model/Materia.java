package ar.com.bmw_x6.api_rest_siuguarani.model;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.ManyToOne;
import jakarta.persistence.OneToOne;
import jakarta.persistence.Table;
import lombok.Getter;
import lombok.Setter;

@Entity
@Table(name = "materia")
@Getter
@Setter
public class Materia {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_materia")
    private Integer idMateria;

    @Column(name = "anio_academico", nullable = false)
    private Integer anioAcademico;

    @Column(name = "cuatrimestre")
    private Integer cuatrimestre;

    @Column(name = "nomb_materia", length = 100)
    private String nombMateria;

    @ManyToOne
    @JoinColumn(name = "id_carrera", referencedColumnName = "id_carrera")
    private Carrera carrera;
    
    @OneToOne
    @JoinColumn(name = "id_profesor")
    private Profesor profesor;

    public Integer getIdMateria() { return idMateria; }
    public String getNombMateria() { return nombMateria; }
    public Integer getAnioAcademico() { return anioAcademico; }
    public Integer getCuatrimestre() { return cuatrimestre; }
    public Profesor getProfesorMateria() { return profesor; }
    
    
}
