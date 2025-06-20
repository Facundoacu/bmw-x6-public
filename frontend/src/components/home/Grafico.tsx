'use client';

import {
  Chart as ChartJS,
  LineElement,
  CategoryScale,
  LinearScale,
  PointElement,
  Legend,
  Tooltip,
} from 'chart.js';
import { useState, useEffect } from 'react';
import { Line } from 'react-chartjs-2';

ChartJS.register(
  LineElement,
  CategoryScale,
  LinearScale,
  PointElement,
  Legend,
  Tooltip
);

type CarreraInscriptos = {
  anio: number;
  carreras: {
    nombre: string;
    inscriptos: number;
  }[];
};


const getColor = (materia: string) => {
  const colorMap: Record<string, string> = {
    'Ingeniería en Sistemas': '#f4d03f',
    'TUDAI': '#5499c7',
    'Matematicas': '#c0392b',
    'Fisica': '#7d3c98',
  };
  return colorMap[materia] || '#' + Math.floor(Math.random() * 16777215).toString(16);
};
const options = {
  responsive: true,
  plugins: {
    legend: {
      position: 'top' as const,
    },
    tooltip: {
      mode: 'index' as const,
      intersect: false,
    },
  },
  interaction: {
    mode: 'nearest' as const,
    axis: 'x' as const,
    intersect: false,
  },
  scales: {
    y: {
      beginAtZero: true,
    },
  },
};

export default function Grafico() {
  const [labels, setLabels] = useState([])
  const [datasets, setDatasets] = useState<any[]>([]);

  useEffect(() => {
    async function fetchAnios() {
      try {
        const res = await fetch(`${process.env.NEXT_PUBLIC_API_GUARANI}/v1/carrera/inscriptos-por-anio`);
        const inscripciones = await res.json();

        setLabels(inscripciones.map((insc: any) => insc?.anio ))
        const aniosOrdenados = inscripciones
          .map((insc: any) => insc.anio)
          .sort((a: number, b: number) => a - b);
        // Obtener todas las carreras únicas
        const nombresCarreras = Array.from(
          new Set(
            inscripciones.flatMap((anio: any) =>
              anio.carreras.map((carrera: any) => carrera.nombre)
            )
          )
        );

        const datasetsGenerados = nombresCarreras.map((nombreCarrera: any) => {
          const data = aniosOrdenados.map((anio: number) => {
            const anioEncontrado = inscripciones.find((e: any) => e.anio === anio);
            const carrera = anioEncontrado?.carreras.find(
              (c: any) => c.nombre === nombreCarrera
            );
            return carrera ? carrera.cantidadInscriptos : 0;
          });

          return {
            label: nombreCarrera,
            data,
            borderColor: getColor(nombreCarrera),
            backgroundColor: getColor(nombreCarrera),
          };
        });

        setDatasets(datasetsGenerados);
      } catch (error) {
        console.error('Error cargando materias:', error);
      }
    }

    fetchAnios();
  }, []);

  const data = {
    labels,
    datasets,
  };

  return (
    <div className="p-4 bg-white h-100">
      <h2 className="text-lg font-semibold text-gray-700">
        Inscriptos por año
      </h2>
      <Line className='h-full w-full' data={data} options={options} />
    </div>
  );
}
