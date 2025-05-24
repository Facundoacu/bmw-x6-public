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
import { useEffect, useState } from 'react';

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

export default function Grafico() {
  const [labels, setLabels] = useState<string[]>([]);
  const [datasets, setDatasets] = useState<any[]>([]);

  useEffect(() => {
    async function fetchData() {
      try {
        const res = await fetch(`${process.env.NEXT_PUBLIC_API_GUARANI}/v1/profesor/profesores`);
        const data = await res.json();
        console.log(data?.data)

        const counts: Record<string, Record<number, number>> = {};
        const yearsSet = new Set<number>();

        for (const profesor of data?.data) {
          for (const materia of profesor.dictaMaterias) {
            const nombre = materia.nombre;
            const anio = materia.anioAcademico;

            if (!counts[nombre]) counts[nombre] = {};
            counts[nombre][anio] = (counts[nombre][anio] || 0) + 1;

            yearsSet.add(anio);
          }
        }
        console.log(yearsSet)
        const sortedYears = Array.from(yearsSet).sort((a, b) => a - b);
        const labelsTmp = sortedYears.map((y) => y.toString());

        const datasetsTmp = Object.keys(counts).map((nombreMateria) => ({
          label: nombreMateria,
          data: sortedYears.map((anio) => counts[nombreMateria][anio] || 0),
          borderColor: getColor(nombreMateria),
          backgroundColor: getColor(nombreMateria),
        }));

        setLabels(labelsTmp);
        setDatasets(datasetsTmp);
      } catch (error) {
        console.error('Error cargando datos:', error);
      }
    }

    fetchData();
  }, []);

  const getColor = (materia: string) => {
    const colorMap: Record<string, string> = {
      IS: '#f4d03f',
      TUDAI: '#5499c7',
      TUARI: '#af7ac5',
      MATEMATICAS: '#c0392b',
    };
    return colorMap[materia.toUpperCase()] || '#' + Math.floor(Math.random() * 16777215).toString(16);
  };

  const data = {
    labels,
    datasets,
  };

  return (
    <div className="p-4 bg-white">
      <h2 className="text-lg font-semibold mb-4 text-gray-700">
        Inscriptos por año
      </h2>
      {labels.length > 0 ? <Line data={data} options={options} /> : <p>Cargando datos...</p>}
    </div>
  );
}
