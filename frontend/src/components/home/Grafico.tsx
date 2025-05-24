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

const inscriptosPorAnio: CarreraInscriptos[] = [
  {
    anio: 2020,
    carreras: [
      { nombre: 'Ingeniería en Sistemas', inscriptos: 28 },
      { nombre: 'TUDAI', inscriptos: 18 },
      { nombre: 'Matemáticas', inscriptos: 2 },
      { nombre: 'Física', inscriptos: 2 },
    ],
  },
  {
    anio: 2021,
    carreras: [
      { nombre: 'Ingeniería en Sistemas', inscriptos: 30 },
      { nombre: 'TUDAI', inscriptos: 25 },
      { nombre: 'Matemáticas', inscriptos: 3 },
      { nombre: 'Física', inscriptos: 1 },
    ],
  },
  {
    anio: 2022,
    carreras: [
      { nombre: 'Ingeniería en Sistemas', inscriptos: 34 },
      { nombre: 'TUDAI', inscriptos: 22 },
      { nombre: 'Matemáticas', inscriptos: 4 },
      { nombre: 'Física', inscriptos: 2 },
    ],
  },
  {
    anio: 2023,
    carreras: [
      { nombre: 'Ingeniería en Sistemas', inscriptos: 12 },
      { nombre: 'TUDAI', inscriptos: 22 },
      { nombre: 'Matemáticas', inscriptos: 4 },
      { nombre: 'Física', inscriptos: 2 },
    ],
  },
  {
    anio: 2024,
    carreras: [
      { nombre: 'Ingeniería en Sistemas', inscriptos: 15 },
      { nombre: 'TUDAI', inscriptos: 22 },
      { nombre: 'Matemáticas', inscriptos: 4 },
      { nombre: 'Física', inscriptos: 2 },
    ],
  },
  {
    anio: 2025,
    carreras: [
      { nombre: 'Ingeniería en Sistemas', inscriptos: 17 },
      { nombre: 'TUDAI', inscriptos: 22 },
      { nombre: 'Matemáticas', inscriptos: 4 },
      { nombre: 'Física', inscriptos: 2 },
    ],
  },
];


const getColor = (materia: string) => {
  const colorMap: Record<string, string> = {
    'Ingeniería en Sistemas': '#f4d03f',
    'TUDAI': '#5499c7',
    'Matemáticas': '#c0392b',
    'Física': '#7d3c98',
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
  // 1. Labels (años)
  const labels = inscriptosPorAnio.map((e) => e.anio.toString());

  // 2. Obtener nombres únicos de carreras
  const nombresCarreras = Array.from(
    new Set(inscriptosPorAnio.flatMap((e) => e.carreras.map((c) => c.nombre)))
  );

  // 3. Generar datasets por carrera
  const datasets = nombresCarreras.map((nombreCarrera) => ({
    label: nombreCarrera,
    data: inscriptosPorAnio.map((e) => {
      const carrera = e.carreras.find((c) => c.nombre === nombreCarrera);
      return carrera ? carrera.inscriptos : 0;
    }),
    borderColor: getColor(nombreCarrera),
    backgroundColor: getColor(nombreCarrera),
  }));

  const data = {
    labels,
    datasets,
  };

  return (
    <div className="p-4 bg-white h-100">
      <h2 className="text-lg font-semibold text-gray-700">
        Inscriptos por año
      </h2>
      <Line className='h-full' data={data} options={options} />
    </div>
  );
}
