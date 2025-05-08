package ar.com.bmw_x6.api_rest_siuguarani.model;

import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.Table;
import lombok.Getter;
import lombok.Setter;

@Entity
@Table(name = "estudiante")

public class Student {
	@Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer LU;
	
	public Integer getLU() {
		return LU;
	}
}
