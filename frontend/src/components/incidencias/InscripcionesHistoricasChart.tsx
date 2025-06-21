'use client';
import { Chart as ChartJS, CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend } from 'chart.js';
import { Bar } from 'react-chartjs-2';

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend);

type Inscripcion = {
  anio: string;
  aprobados: number;
  recursantes: number;
};

type Props = {
  data: Inscripcion[];
};

export default function InscripcionesHistoricasChart({ data: inscripciones }: Props) {
  const options = {
    responsive: true,
    plugins: {
      legend: {
        position: 'bottom' as const,
      },
      title: {
        display: false,
      },
    },
    scales: {
      x: {
        stacked: true,
      },
      y: {
        stacked: true,
      },
    },
  };

  const labels = inscripciones.map((item) => item.anio);

  const data = {
    labels,
    datasets: [
      {
        label: 'Aprobados',
        data: inscripciones.map((item) => item.aprobados),
        backgroundColor: '#6b7280', // gray-500
      },
      {
        label: 'Recursantes',
        data: inscripciones.map((item) => item.recursantes),
        backgroundColor: '#d1d5db', // gray-300
      },
    ],
  };

  return <Bar options={options} data={data} />;
} 