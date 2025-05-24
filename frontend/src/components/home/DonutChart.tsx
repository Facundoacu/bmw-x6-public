'use client';

import { useEffect, useState } from 'react';
import { Doughnut } from 'react-chartjs-2';
import {
  Chart as ChartJS,
  ArcElement,
  Tooltip,
  Legend,
} from 'chart.js';

ChartJS.register(ArcElement, Tooltip, Legend);

export default function DonutChart() {
  const [labels, setLabels] = useState<string[]>([]);
  const [dataValues, setDataValues] = useState<number[]>([]);

  useEffect(() => {
    async function fetchMaterias() {
      try {
        const res = await fetch(`${process.env.NEXT_PUBLIC_API_GUARANI}/v1/materias`);
        const materias = await res.json();

        // Agrupar materias por nombre
        const countMap: Record<string, number> = {};

        for (const materia of materias) {
          const nombre = materia.nombre;
          countMap[nombre] = (countMap[nombre] || 0) + 1;
        }

        const labelsTmp = Object.keys(countMap);
        const dataTmp = Object.values(countMap);

        setLabels(labelsTmp.slice(0,4));
        setDataValues(dataTmp.slice(0,4));
      } catch (error) {
        console.error('Error cargando materias:', error);
      }
    }

    fetchMaterias();
  }, []);

  const generateColors = (length: number) =>
    Array.from({ length }, () =>
      `hsl(${Math.floor(Math.random() * 360)}, 70%, 60%)`
    );

  const data = {
    labels,
    datasets: [
      {
        label: 'Cantidad de Inscriptos',
        data: dataValues,
         //backgroundColor: generateColors(dataValues.length),

        backgroundColor: generateColors(5),
        borderWidth: 1,
      },
    ],
  };

  return (
    <div className="w-full max-w-md">
      {dataValues.length > 0 ? (
        <Doughnut data={data} />
      ) : (
        <p>Cargando datos...</p>
      )}
    </div>
  );
}
