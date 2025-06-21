'use client';
import { Chart as ChartJS, CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend } from 'chart.js';
import { Bar } from 'react-chartjs-2';

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend);

type MateriaData = {
  nombre: string;
  tasaRecursantes: number;
};

type Props = {
  data: MateriaData[];
  materiaActual: string;
};

export default function TasaRecursantesProfesorChart({ data, materiaActual }: Props) {
  const options = {
    indexAxis: 'y' as const,
    responsive: true,
    plugins: {
      legend: {
        display: false,
      },
      title: {
        display: false,
      },
    },
    scales: {
      x: {
        beginAtZero: true,
        max: 100,
        ticks: {
            callback: function(value: string | number) {
                return value + '%'
            }
        }
      },
    },
  };

  const labels = data.map(item => item.nombre);
  const chartData = {
    labels,
    datasets: [
      {
        label: 'Tasa de Recursantes',
        data: data.map(item => item.tasaRecursantes),
        backgroundColor: data.map(item => item.nombre === materiaActual ? '#333' : '#d1d5db'),
        borderColor: data.map(item => item.nombre === materiaActual ? '#333' : '#d1d5db'),
        borderWidth: 1,
        barThickness: 20,
      },
    ],
  };

  return (
    <div className="bg-white p-6 rounded-2xl shadow-lg border border-gray-200 h-full">
        <h2 className="text-xl font-bold mb-4">Tasa de recursantes por materia del profesor</h2>
        <Bar options={options} data={chartData} />
        <p className="text-center text-gray-500 text-xs mt-4">
            Comparativa con otras materias dictadas por el mismo profesor.
        </p>
    </div>
  )
} 