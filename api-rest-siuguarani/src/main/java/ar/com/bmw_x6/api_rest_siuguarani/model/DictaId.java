package ar.com.bmw_x6.api_rest_siuguarani.model;
import jakarta.persistence.Column;
import jakarta.persistence.Embeddable;
import java.io.Serializable;
import java.util.Objects;
import lombok.Getter;
import lombok.Setter;
@Embeddable
@Getter
@Setter
public class DictaId implements Serializable {

    private static final long serialVersionUID = 1L;

    @Column(name = "id_profesor")
    private Integer profesorId;

    @Column(name = "id_materia")
    private Integer materiaId;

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