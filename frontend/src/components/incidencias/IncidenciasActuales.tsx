import React from 'react'
import { Incidencia } from '@/types/incidencias.types'
import IncidenciaComponent from './Incidencia'

//Por ahora, hardcode
const incidencias: Incidencia[] = [
  {
    id: 213,
    nombre: 'Alto porcentaje de recursantes',
    tipo: 'alerta',
    materia: 'Introducción al Machine Learning',
    comentario: '45% recursantes'
  },
  {
    id: 11,
    nombre: 'Alumnos demorados',
    tipo: 'sugerencia',
    materia: 'Ingeniería de Sistemas',
    comentario: 'Hay alumnos con más de 7 años cursando'
  }
]

export default function IncidenciasActuales(){
  return (
    <React.Fragment>
      {incidencias.map((inc: Incidencia, index: number) => {
        return(
          <IncidenciaComponent incidencia={inc} index={index} key={inc.id}/>
        )
      })}
    </React.Fragment>
  )
}