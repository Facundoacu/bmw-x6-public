'use client';
import {
  Chart as ChartJS,
  LineElement,
  CategoryScale,
  LinearScale,
  PointElement,
  Legend,
  Tooltip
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

const data = {
  labels: ['2021', '2022', '2023', '2024', '2025'],
  datasets: [
    {
      label: 'IS',
      data: [80, 60, 90, 70, 65],
      borderColor: '#f4d03f',
      backgroundColor: '#f4d03f',
    },
    {
      label: 'TUDAI',
      data: [60, 100, 70, 95, 70],
      borderColor: '#5499c7',
      backgroundColor: '#5499c7',
    },
    {
      label: 'TUARI',
      data: [20, 25, 35, 30, 40],
      borderColor: '#af7ac5',
      backgroundColor: '#af7ac5',
    },
    {
      label: 'MATEMATICAS',
      data: [15, 17, 20, 18, 60],
      borderColor: '#c0392b',
      backgroundColor: '#c0392b',
    },
  ],
};

export default function Grafico() {
  return (
    <div className="p-4 bg-white rounded-xl shadow-md">
      <h2 className="text-lg font-semibold mb-4 text-gray-700">Inscriptos por año</h2>
      <Line data={data} options={options} />
    </div>
  );
}