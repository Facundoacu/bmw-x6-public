package ar.com.bmw_x6.api_rest_siuguarani.dto;
import lombok.Data;

@Data
public class ExamenDTO {
    private Integer idExamen;
    private Integer nota;
    private String turnoMesa;
    private String fecha;
    // Agrega más campos si lo necesitas
	public Integer getIdExamen() {
		return idExamen;
	}
	public void setIdExamen(Integer idExamen) {
		this.idExamen = idExamen;
	}
	public Integer getNota() {
		return nota;
	}
	public void setNota(Integer nota) {
		this.nota = nota;
	}
	public String getTurnoMesa() {
		return turnoMesa;
	}
	public void setTurnoMesa(String turnoMesa) {
		this.turnoMesa = turnoMesa;
	}
	public String getFecha() {
		return fecha;
	}
	public void setFecha(String fecha) {
		this.fecha = fecha;
	}
    
    
}
