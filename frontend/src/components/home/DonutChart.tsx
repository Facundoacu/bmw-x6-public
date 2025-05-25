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
        const res = await fetch(`${process.env.NEXT_PUBLIC_API_GUARANI}/v1/carrera/inscriptos-por-carrera`);
        const materias = await res.json();

        // Agrupar materias por nombre
        const countMap: Record<string, number> = {};

        for (const materia of materias) {
          const nombre = materia.nombre;
          countMap[nombre] = materia.cantidadInscriptos;
        }

        const labelsTmp = Object.keys(countMap);
        const dataTmp = Object.values(countMap);

        setLabels(labelsTmp);
        setDataValues(dataTmp);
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
        backgroundColor: generateColors(dataValues.length),
        borderWidth: 1,
      },
    ],
  };

  return (
    <div className="w-full max-w-md">
      <h2 className="text-lg font-semibold text-gray-700">
        Inscriptos por Area
      </h2>
      {dataValues.length > 0 ? (
        <Doughnut data={data} />
      ) : (
        <p>Cargando datos...</p>
      )}
    </div>
  );
}
