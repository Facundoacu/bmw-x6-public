package ar.com.bmw_x6.api_rest_siuguarani.dto;

import java.util.List;

import lombok.Data;

@Data
public class InscriptosPorAnioDTO {
    private Integer anio;
    private List<CarreraInscriptosDTO> carreras;
}