package ar.com.bmw_x6.api_rest_siuguarani.controller;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

import ar.com.bmw_x6.api_rest_siuguarani.model.Student;
import ar.com.bmw_x6.api_rest_siuguarani.service.StudentService;

@RestController()
public class TestController {
	
	@Autowired
    private StudentService studentService;

    @GetMapping("/estudiantes")
    public List<Student> obtenerTodosLosEstudiantes() {
    	for(Student s : studentService.getAllStudents()) {
    		System.out.println(s.getLU());
    	}
        return studentService.getAllStudents();
    }

}