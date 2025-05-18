package ar.com.bmw_x6.api_rest_siuguarani.controller;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import ar.com.bmw_x6.api_rest_siuguarani.dto.FacultadDTO;
import ar.com.bmw_x6.api_rest_siuguarani.service.ServicioFacultad;
import ar.com.bmw_x6.api_rest_siuguarani.util.ApiResponse;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;

@RestController
@RequestMapping("v1/facultad")
@Tag(name = "Facultades", description = "Operaciones relacionadas con las facultades.")
public class ControladorFacultad {

    @Autowired
    private ServicioFacultad servicioFacultad;

    @Operation(summary = "Listar todas las facultades con sus carreras y materias")
    @GetMapping("/facultades")
    public ResponseEntity<ApiResponse<List<FacultadDTO>>> getTodasFacultades(
            @RequestParam(required = false) Integer idFacultad,
            @RequestParam(required = false) String nombre) {
    	
        try {
            List<FacultadDTO> lista = servicioFacultad.getFacultades(idFacultad, nombre);
            return ResponseEntity
                    .ok(new ApiResponse<>(lista));
        } catch (Exception ex) {
            ApiResponse<List<FacultadDTO>> errorResp = new ApiResponse<>(
                "Error al listar facultades: " + ex.getMessage(),
                "FACULTAD_LIST_ERROR",
                null
            );
            return ResponseEntity
                    .status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(errorResp);
        }
    }
}