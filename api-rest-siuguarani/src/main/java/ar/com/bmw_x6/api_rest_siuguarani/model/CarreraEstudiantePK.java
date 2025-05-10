package ar.com.bmw_x6.api_rest_siuguarani.model;

import java.io.Serializable;
import java.util.Objects;

public class CarreraEstudiantePK implements Serializable {
	private static final long serialVersionUID = 8857043119318849201L;
	private Integer idCarrera;
    private Integer idEstudiante;

    public CarreraEstudiantePK() {}

    public CarreraEstudiantePK(Integer idCarrera, Integer idEstudiante) {
        this.idCarrera = idCarrera;
        this.idEstudiante = idEstudiante;
    }

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (o == null || getClass() != o.getClass()) return false;
        CarreraEstudiantePK that = (CarreraEstudiantePK) o;
        return Objects.equals(idCarrera, that.idCarrera) &&
               Objects.equals(idEstudiante, that.idEstudiante);
    }

    @Override
    public int hashCode() {
        return Objects.hash(idCarrera, idEstudiante);
    }
}