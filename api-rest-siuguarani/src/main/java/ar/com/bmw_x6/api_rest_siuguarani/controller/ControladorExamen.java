package ar.com.bmw_x6.api_rest_siuguarani.controller;

import java.time.LocalDateTime;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.data.domain.Sort;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import ar.com.bmw_x6.api_rest_siuguarani.dto.EvaluacionDTO;
import ar.com.bmw_x6.api_rest_siuguarani.service.ServicioExamen;
import ar.com.bmw_x6.api_rest_siuguarani.util.ApiResponse;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;

@RestController
@RequestMapping("v1/examen")
@Tag(name = "Examenes", description = "Operaciones relacionadas con los examenes.")
public class ControladorExamen {

    @Autowired
    private ServicioExamen servicioExamen;

    @Operation(summary = "Obtener la próxima fecha de examen de una materia")
    @GetMapping("/prox-fecha-examen")
    public ResponseEntity<ApiResponse<LocalDateTime>> getNextFechaExamen(
            @RequestParam() Integer idMateria) {
        try {
        	LocalDateTime fecha = servicioExamen.getNextFechaExamen(idMateria);
            if (fecha == null) {
                return ResponseEntity.ok(new ApiResponse<>("No hay exámenes programados para esta materia", "NO_EXAMENES", null));
            }
            return ResponseEntity.ok(new ApiResponse<>(fecha));
        } catch (Exception ex) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(new ApiResponse<>("Error al obtener la próxima fecha de examen: " + ex.getMessage(), 
                            "FECHA_EXAMEN_ERROR", null));
        }
    }

    @Operation(summary = "Obtener la última fecha de examen de una materia que pasó")
    @GetMapping("/ultima-fecha-examen")
    public ResponseEntity<ApiResponse<LocalDateTime>> getLastFechaExamen(
            @RequestParam() Integer idMateria) {
        
        if (idMateria == null || idMateria <= 0) {
            return ResponseEntity.badRequest()
                    .body(new ApiResponse<>("El id de la materia debe ser obligatorio", "INVALID_MATERIA", null));
        }

        try {
        	LocalDateTime fecha = servicioExamen.getLastFechaExamen(idMateria);
            if (fecha == null) {
                return ResponseEntity.ok(new ApiResponse<>("No hay exámenes pasados para esta materia", "NO_EXAMENES", null));
            }
            return ResponseEntity.ok(new ApiResponse<>(fecha));
        } catch (Exception ex) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR)
                    .body(new ApiResponse<>("Error al obtener la última fecha de examen: " + ex.getMessage(), 
                            "FECHA_EXAMEN_ERROR", null));
        }
    }
    
    @Operation(summary = "Obtener evaluaciones recientes paginadas")
    @GetMapping("/evaluaciones-recientes")
    public ResponseEntity<Page<EvaluacionDTO>> getEvaluacionesRecientes(
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "10") int size) {

        Pageable pageable = PageRequest.of(page, size, Sort.by("fecha").descending());
        Page<EvaluacionDTO> evaluaciones = servicioExamen.getEvaluacionesRecientes(pageable);
        return ResponseEntity.ok(evaluaciones);
    }

}
