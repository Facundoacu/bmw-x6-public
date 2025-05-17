# 📘 API REST - SIU Guarani

Este proyecto está desarrollado en **Spring Boot** y conectado a una base de datos **SQL**. Expone endpoints REST para gestionar carreras universitarias, utilizando una arquitectura en capas:

---

## 🧩 Módulos Principales

### 📦 MODEL

Contiene las clases que representan las entidades persistentes del sistema, anotadas con **JPA** para mapearlas a tablas en la base de datos.

```java
@Entity
@Table(name = "carrera")
public class Carrera {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer idCarrera;

    @Column(name = "nombre")
    private String nombre;

    @ManyToOne
    @JoinColumn(name = "id_facultad")
    private Facultad facultad;
}
```
🗄️ REPOSITORY
Interfaces que extienden JpaRepository para facilitar el acceso a la base de datos sin necesidad de escribir consultas SQL manualmente (select, find, etc.).
El método findByFacultad_IdFacultad permite obtener todas las carreras asociadas a una facultad dada su ID.
```java
public interface RepositorioCarrera extends JpaRepository<Carrera, Integer> {
    List<Carrera> findByFacultad_IdFacultad(Integer idFacultad);
}
```
⚙️ SERVICE
Clases donde se implementa la lógica de negocio. Se encargan de orquestar las operaciones entre los repositorios y los controladores.
```java
@Service
public class ServicioCarrera {

    @Autowired
    private RepositorioCarrera repositorioCarrera;

    public List<Carrera> getCarreras() {
        return repositorioCarrera.findAll();
    }

    public List<Carrera> getCarrerasByFacultad(Integer idFacultad) {
        return repositorioCarrera.findByFacultad_IdFacultad(idFacultad);
    }
}
```
🌐 CONTROLLER
Expone los endpoints REST que pueden ser consumidos por el frontend o por otros sistemas. Usa anotaciones de Spring para el mapeo, y Swagger (OpenAPI) para documentar la API.

```java
@RestController
@RequestMapping("/carreras")
@Tag(name = "Carreras", description = "Operaciones relacionadas a las carreras universitarias")
public class ControladorCarrera {

    @Autowired
    private ServicioCarrera servicioCarrera;

    @GetMapping()
    public List<Carrera> getAllCarreras() {
        return servicioCarrera.getCarreras();
    }

    @GetMapping("/{idFacultad}")
    public List<Carrera> getCarrerasByFacultad(@PathVariable Integer idFacultad) {
        return servicioCarrera.getCarrerasByFacultad(idFacultad);
    }
}
```
🛠️ Tecnologías Utilizadas
Spring Boot

Spring Data JPA

Swagger (OpenAPI) para documentación automática de la API

Base de datos (MySQL)

```CSS
[ Cliente HTTP ] 
       ↓
[ Controller ] → recibe solicitudes HTTP
       ↓
[ Service ] → aplica la lógica del negocio
       ↓
[ Repository ] → accede a la base de datos
       ↓
[ Model ] → representa las entidades JPA
```





