package ar.com.bmw_x6.api_rest_siuguarani.dto;
import lombok.Data;

@Data
public class ExamenDTO {
    private Integer idExamen;
    private Integer nota;
    private String turnoMesa;
    private String fecha;
    // Agrega más campos si lo necesitas
}
