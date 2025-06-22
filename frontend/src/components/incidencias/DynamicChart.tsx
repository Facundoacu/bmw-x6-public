'use client';
import { Chart as ChartJS, CategoryScale, LinearScale, BarElement, LineElement, PointElement, Title, Tooltip, Legend, ArcElement } from 'chart.js';
import { Bar, Line, Doughnut } from 'react-chartjs-2';

ChartJS.register(
  CategoryScale, 
  LinearScale, 
  BarElement, 
  LineElement, 
  PointElement, 
  Title, 
  Tooltip, 
  Legend, 
  ArcElement
);

type GraficoData = {
  tipo: 'bar' | 'line' | 'doughnut';
  datos: number[];
  labels: string[];
  name: string;
};

type Props = {
  grafico: GraficoData;
};

export default function DynamicChart({ grafico }: Props) {
  // Paleta de colores dinámica
  const colors = [
    '#FF6384', '#36A2EB', '#FFCE56', '#4BC0C0', '#9966FF', 
    '#FF9F40', '#FF6384', '#C9CBCF', '#4BC0C0', '#FF6384',
    '#FF6384', '#36A2EB', '#FFCE56', '#4BC0C0', '#9966FF'
  ];

  const baseOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: 'bottom' as const,
        labels: {
          padding: 20,
          usePointStyle: true,
        }
      },
      title: {
        display: true,
        text: grafico.name,
        font: {
          size: 18,
          weight: 'bold' as const
        },
        padding: {
          top: 10,
          bottom: 20
        }
      },
    },
  };

  const chartData = {
    labels: grafico.labels,
    datasets: [
      {
        label: grafico.name,
        data: grafico.datos,
        backgroundColor: grafico.tipo === 'doughnut' 
          ? colors.slice(0, grafico.datos.length)
          : grafico.tipo === 'bar'
          ? colors.slice(0, grafico.datos.length)
          : colors[0],
        borderColor: grafico.tipo === 'doughnut' 
          ? colors.slice(0, grafico.datos.length)
          : grafico.tipo === 'bar'
          ? colors.slice(0, grafico.datos.length)
          : colors[0],
        borderWidth: grafico.tipo === 'doughnut' ? 2 : 2,
        tension: grafico.tipo === 'line' ? 0.4 : undefined,
        pointBackgroundColor: grafico.tipo === 'line' ? colors[0] : undefined,
        pointBorderColor: grafico.tipo === 'line' ? colors[0] : undefined,
        pointRadius: grafico.tipo === 'line' ? 6 : undefined,
        pointHoverRadius: grafico.tipo === 'line' ? 8 : undefined,
      },
    ],
  };

  const renderChart = () => {
    switch (grafico.tipo) {
      case 'bar':
        return <Bar options={baseOptions} data={chartData} />;
      case 'line':
        return <Line options={baseOptions} data={chartData} />;
      case 'doughnut':
        return <Doughnut options={baseOptions} data={chartData} />;
      default:
        return <div>Tipo de gráfico no soportado</div>;
    }
  };

  return (
    <div className="bg-white p-6 rounded-2xl shadow-lg border border-gray-200 w-full">
      <div className="h-96">
        {renderChart()}
      </div>
    </div>
  );
} 