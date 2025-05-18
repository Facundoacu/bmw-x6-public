package ar.com.bmw_x6.api_rest_siuguarani.repository;

import java.util.Date;
import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.stereotype.Repository;

import ar.com.bmw_x6.api_rest_siuguarani.model.Estudiante;

@Repository
public interface RepositorioEstudiante extends JpaRepository<Estudiante, Long> {

	@Query("SELECT e " +
	        "FROM Estudiante e " +
	        "JOIN CarreraEstudiante ce ON e.LU = ce.idEstudiante " +
	        "WHERE (:id_carrera IS NULL OR ce.idCarrera = :id_carrera) AND " +
	        "(:LU IS NULL OR e.LU = %:LU%) AND " +
	        "(:nombre IS NULL OR e.nombre LIKE %:nombre%) AND " +
	        "(:apellido IS NULL OR e.apellido LIKE %:apellido%) AND " +
	        "(:e_mail IS NULL OR e.email LIKE %:e_mail%) AND " +
	        "(:fecha_nacimiento IS NULL OR e.fechaNacimiento = :fecha_nacimiento) AND " +
	        "(:loc_origen IS NULL OR e.localidadOrigen LIKE %:loc_origen%)")
	List<Estudiante> findByFilters(Integer LU, Integer id_carrera, String nombre, String apellido, String e_mail,
	        Date fecha_nacimiento, String loc_origen);
}
