package ar.com.bmw_x6.api_rest_siuguarani.controller;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import ar.com.bmw_x6.api_rest_siuguarani.dto.ProfesorDTO;
import ar.com.bmw_x6.api_rest_siuguarani.service.ServicioProfesor;
import ar.com.bmw_x6.api_rest_siuguarani.util.ApiResponse;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;

@RestController
@RequestMapping("v1/profesor")
@Tag(name = "Profesores", description = "Operaciones relacionadas con los profesores.")
public class ControladorProfesor {

    @Autowired
    private ServicioProfesor servicio;

    @Operation(summary = "Listar todos los profesores con sus materias")
    @GetMapping("/profesores")
    public ResponseEntity<ApiResponse<List<ProfesorDTO>>> getProfesores(
            @RequestParam(required = false) String nombre,
            @RequestParam(required = false) Integer idMateria,
            @RequestParam(required = false) Integer antiguedad) {
        
        try {
            List<ProfesorDTO> lista = servicio.getProfesores(nombre, idMateria, antiguedad);
            return ResponseEntity
                    .ok(new ApiResponse<>(lista));
        } catch (Exception ex) {
            ApiResponse<List<ProfesorDTO>> errorResp = new ApiResponse<>(
                "Error al listar los profesores: " + ex.getMessage(),
                "PROFESOR_LIST_ERROR",
                null
            );
            return ResponseEntity
                    .status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(errorResp);
        }
    }
}