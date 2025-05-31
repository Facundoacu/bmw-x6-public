package ar.com.bmw_x6.api_rest_siuguarani.model;

import java.util.ArrayList;
import java.util.List;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.FetchType;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.OneToMany;
import jakarta.persistence.Table;
import lombok.Getter;
import lombok.Setter;

@Entity
@Table(name = "facultad")
@Getter
@Setter
public class Facultad {

  @Id
  @GeneratedValue(strategy = GenerationType.IDENTITY)
  @Column(name = "id_facultad")
  private Integer idFacultad;

  @Column(name = "nombre", nullable = false, length = 100)
  private String nombre;

  @Column(name = "dir_sede", length = 100)
  private String dirSede;
  
  @OneToMany(mappedBy = "facultad", fetch = FetchType.LAZY)
  private List<Carrera> carreras = new ArrayList<>();

public Integer getIdFacultad() {
	return idFacultad;
}

public String getNombre() {
	return nombre;
}

public String getDirSede() {
	return dirSede;
}

public List<Carrera> getCarreras() {
	return carreras;
}
  
  

}
