package ar.com.bmw_x6.api_rest_siuguarani.service;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import ar.com.bmw_x6.api_rest_siuguarani.model.Student;
import ar.com.bmw_x6.api_rest_siuguarani.repository.StudentRepository;

@Service
public class StudentService {

    @Autowired
    private StudentRepository studentRepository;

    public List<Student> getAllStudents() {
        return studentRepository.findAll();
    }
}