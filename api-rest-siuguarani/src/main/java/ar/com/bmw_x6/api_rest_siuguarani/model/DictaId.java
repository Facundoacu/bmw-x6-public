package ar.com.bmw_x6.api_rest_siuguarani.model;
import java.io.Serializable;
import jakarta.persistence.Column;
import jakarta.persistence.Embeddable;
import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.ManyToOne;
import jakarta.persistence.OneToMany;
import jakarta.persistence.Table;
import lombok.AllArgsConstructor;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;
import java.util.Objects;
@Embeddable
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
public class DictaId implements Serializable {

    private static final long serialVersionUID = 1L;

    @Column(name = "id_profesor")
    private Integer profesorId;

    @Column(name = "id_materia")
    private Integer materiaId;

    // Constructores (necesario uno sin argumentos y uno con ambos campos)
    public DictaId() {
    }

    public DictaId(Integer profesorId, Integer materiaId) {
        this.profesorId = profesorId;
        this.materiaId = materiaId;
    }

    // Getters y setters

    public Integer getProfesorId() {
        return profesorId;
    }

    public void setProfesorId(Integer profesorId) {
        this.profesorId = profesorId;
    }

    public Integer getMateriaId() {
        return materiaId;
    }

    public void setMateriaId(Integer materiaId) {
        this.materiaId = materiaId;
    }

    // Métodos equals y hashCode (importantes para claves primarias compuestas)
    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (o == null || getClass() != o.getClass()) return false;
        DictaId dictaId = (DictaId) o;
        return Objects.equals(profesorId, dictaId.profesorId) && Objects.equals(materiaId, dictaId.materiaId);
    }

    @Override
    public int hashCode() {
        return Objects.hash(profesorId, materiaId);
    }
}