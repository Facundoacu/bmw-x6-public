'use client';

import { Doughnut } from 'react-chartjs-2';
import {
  Chart as ChartJS,
  ArcElement,
  Tooltip,
  Legend
} from 'chart.js';

ChartJS.register(ArcElement, Tooltip, Legend);

const data = {
  labels: ['Matemáticas', 'Física', 'Posgrado'],
  datasets: [
    {
      label: 'Inscriptos',
      data: [30, 20, 50],
      backgroundColor: [
        '#1f2937', // Matemáticas - gris oscuro
        '#9ca3af', // Física - gris medio
        '#e5e7eb'  // Posgrado - gris claro
      ],
      borderColor: '#ffffff',
      borderWidth: 2
    }
  ]
};

export default function DonutChart() {
  return (
    <div className="w-72 h-72 ml-auto text-gray-700">
      <h2 className="text-center text-xl mb-4">Inscriptos por área</h2>
      <Doughnut data={data} />
    </div>
  );
}