package ar.com.bmw_x6.api_rest_siuguarani.dto;

import lombok.Data;

@Data
public class DictaMateriaDTO {
    private Integer idMateria;
    private String nombre;
    private String rol;
    private Integer antiguedadMateria;

    public DictaMateriaDTO(Integer idMateria, String nombre, String rol, Integer antiguedadMateria) {
        this.idMateria = idMateria;
        this.nombre = nombre;
        this.rol = rol;
        this.antiguedadMateria = antiguedadMateria;
    }
}