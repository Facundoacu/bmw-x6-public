package ar.com.bmw_x6.api_rest_siuguarani.model;
import jakarta.persistence.Column;
import jakarta.persistence.EmbeddedId;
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
@Table(name = "dicta")
public class Dicta {

    @EmbeddedId
    private DictaId id;

    @ManyToOne
    @JoinColumn(name = "id_profesor", insertable = false, updatable = false)
    private Profesor profesor;

    @ManyToOne
    @JoinColumn(name = "id_materia", insertable = false, updatable = false)
    private Materia materia;

    @Column(columnDefinition = "TEXT")
    private String rol;

    @Column(columnDefinition = "TEXT", name = "antiguedad_materia")
    private String antiguedadMateria;

    // Getters y setters

    public DictaId getId() {
        return id;
    }

    public void setId(DictaId id) {
        this.id = id;
    }

    public Profesor getProfesor() {
        return profesor;
    }

    public void setProfesor(Profesor profesor) {
        this.profesor = profesor;
        if (this.id != null) {
            this.id.setProfesorId(profesor.getIdProfesor());
        } else {
            this.id = new DictaId(profesor.getIdProfesor(), null); // El id de materia se seteará luego
        }
    }

    public Materia getMateria() {
        return materia;
    }

    public void setMateria(Materia materia) {
        this.materia = materia;
        if (this.id != null) {
            this.id.setMateriaId(materia.getIdMateria());
        } else {
            this.id = new DictaId(null, materia.getIdMateria()); // El id de profesor se seteará luego
        }
    }

    public String getRol() {
        return rol;
    }

    public void setRol(String rol) {
        this.rol = rol;
    }

    public String getAntiguedadMateria() {
        return antiguedadMateria;
    }

    public void setAntiguedadMateria(String antiguedadMateria) {
        this.antiguedadMateria = antiguedadMateria;
    }
}