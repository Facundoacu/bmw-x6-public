'use client'
import { useParams } from 'next/navigation';
import { ChevronUp, ArrowRight } from 'lucide-react';
import InscripcionesHistoricasChart from '@/components/incidencias/InscripcionesHistoricasChart';
import AnalisisIncidencia from '@/components/incidencias/AnalisisIncidencia';
import BitacoraEventos from '@/components/incidencias/BitacoraEventos';
import TasaRecursantesProfesorChart from '@/components/incidencias/TasaRecursantesProfesorChart';

export default function IncidenciaPage() {
  const params = useParams();
  const { id } = params;

  // Mock data for the incidence
  const incidencia = {
    titulo: 'Alto porcentaje de Recursantes',
    materia: 'Introducción al Machine Learning',
    porcentaje: 45,
    accion: {
      titulo: 'Revisar otras materias del mismo profesor',
      descripcion: 'El estilo de enseñanza del profesor podría ser un factor. La dificultad de los contenidos podría ser elevada en varias de sus materias',
    },
    inscripciones: [
      { anio: '2018', aprobados: 80, recursantes: 15 },
      { anio: '2019', aprobados: 120, recursantes: 30 },
      { anio: '2020', aprobados: 130, recursantes: 40 },
      { anio: '2021', aprobados: 125, recursantes: 45 },
      { anio: '2022', aprobados: 135, recursantes: 35 },
      { anio: '2023', aprobados: 140, recursantes: 50 },
      { anio: '2024', aprobados: 130, recursantes: 60 },
    ],
    analisis: {
      causas: [
        'El estilo de enseñanza del profesor podría ser un factor.',
        'Los prerrequisitos de la materia podrían no ser suficientes para los estudiantes.',
        'El contenido introductorio podría ser demasiado abstracto o avanzado.',
      ],
      recomendaciones: [
        'Revisar los prerrequisitos de Introducción al Machine Learning.',
        'Evaluar la claridad y el nivel de los contenidos introductorios.',
        'Analizar en detalle el contenido y la dificultad de sus otras materias.',
      ],
    },
    eventos: [
        { descripcion: 'Recomendando acción', tiempo: '14 min', actual: true },
        { descripcion: 'Se emite la alerta', tiempo: '2 hours' },
        { descripcion: 'Evaluando encuestas', tiempo: '1 día' },
        { descripcion: 'Detectado 45% Recursantes', tiempo: '1 día' },
        { descripcion: 'Analizando "Introducción al..."', tiempo: '2 días' },
    ],
    materiasProfesor: [
        { nombre: 'Introducción al Machine Learning', tasaRecursantes: 45 },
        { nombre: 'Inteligencia Artificial I', tasaRecursantes: 30 },
        { nombre: 'Minería de Datos', tasaRecursantes: 25 },
        { nombre: 'Visión por Computadora', tasaRecursantes: 20 },
    ]
  };

  return (
    <main className="p-8 flex flex-col gap-8 bg-gray-50">
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Columna Izquierda */}
        <div className="flex flex-col gap-8 lg:col-span-1">
          {/* Card de Incidencia */}
          <div className="bg-[#333] text-white p-6 rounded-2xl shadow-lg">
            <h1 className="text-2xl font-bold">{incidencia.titulo}</h1>
            <p className="text-gray-400">{incidencia.materia}</p>
            <p className="text-5xl font-bold text-right mt-4">{incidencia.porcentaje}%</p>
          </div>

          {/* Card de Acción Recomendada - Coming Soon */}
          <div className="bg-white p-6 rounded-2xl shadow-lg border border-gray-200">
            <div className="flex justify-between items-center">
              <h2 className="text-xl font-bold">Acción recomendada</h2>
              <ChevronUp />
            </div>
            <div className="relative mt-4">
              <div className="blur-sm select-none">
                <p className="text-gray-500">{incidencia.accion.titulo}</p>
                <p className="mt-4 text-gray-700">{incidencia.accion.descripcion}</p>
                <div className="flex justify-between mt-6">
                  <button className="flex items-center gap-2 text-gray-600" disabled>
                    Descartar acción <ArrowRight size={16} />
                  </button>
                  <button className="flex items-center gap-2 text-gray-600" disabled>
                    Realizar acción <ArrowRight size={16} />
                  </button>
                </div>
              </div>
              <div className="absolute inset-0 flex items-center justify-center bg-gray-100 bg-opacity-75 rounded-lg">
                <span className="bg-gray-800 text-white px-4 py-2 rounded-lg text-lg font-bold">Próximamente</span>
              </div>
            </div>
          </div>
        </div>

        {/* Columna Derecha */}
        <div className="bg-white p-6 rounded-2xl shadow-lg border border-gray-200 lg:col-span-2">
          <h2 className="text-xl font-bold mb-4">Inscripciones históricas</h2>
          <div className="h-96">
            <InscripcionesHistoricasChart data={incidencia.inscripciones} />
          </div>
        </div>
      </div>
      <AnalisisIncidencia
        materia={incidencia.materia}
        causas={incidencia.analisis.causas}
        recomendaciones={incidencia.analisis.recomendaciones}
      />
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div className="lg:col-span-1">
          <BitacoraEventos eventos={incidencia.eventos} />
        </div>
        <div className="lg:col-span-2">
          <TasaRecursantesProfesorChart 
              data={incidencia.materiasProfesor} 
              materiaActual={incidencia.materia} 
          />
        </div>
      </div>
    </main>
  );
}
