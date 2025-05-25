'use client';

import React, { useEffect, useState } from 'react';

type Evaluacion = {
  materia: string;
  fecha: string;
  inscriptos: number;
  mesaEvaluadora: string;
  acta: string;
};

const EvaluacionesRecientesGrid: React.FC = () => {
  const [evaluaciones, setEvaluaciones] = useState<Evaluacion[]>([]);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);
  const [page, setPage] = useState<number>(0);
  const [totalPages, setTotalPages] = useState<number>(1);

  const size = 5;

  const fetchEvaluaciones = async (page: number) => {
    setLoading(true);
    setError(null);

    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_GUARANI}/v1/examen/evaluaciones-recientes?page=${page}&size=${size}`);
      if (!response.ok) {
        throw new Error('Error al obtener datos');
      }
      const data = await response.json();
      setEvaluaciones(data.content);
      setTotalPages(data.totalPages || 1);
    } catch (err) {
      setError('Error al cargar las evaluaciones');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchEvaluaciones(page);
  }, [page]);

  const handlePrevious = () => {
    if (page > 0) setPage(page - 1);
  };

  const handleNext = () => {
    if (page < totalPages - 1) setPage(page + 1);
  };

  if (loading) return <div className="p-6">Cargando evaluaciones...</div>;
  if (error) return <div className="p-6 text-red-500">{error}</div>;

  return (
    <div className="p-6 rounded-2xl shadow-md bg-white text-black w-full">
      <h2 className="text-2xl font-semibold mb-4">Evaluaciones Recientes</h2>
      <div className="overflow-x-auto">
        <table className="min-w-full table-auto border border-black">
          <thead className="bg-gray-200">
            <tr>
              <th className="px-4 py-2 text-left border-b border-black">Materia</th>
              <th className="px-4 py-2 text-left border-b border-black">Fecha</th>
              <th className="px-4 py-2 text-left border-b border-black">Inscriptos</th>
              <th className="px-4 py-2 text-left border-b border-black">Mesa Evaluadora</th>
              <th className="px-4 py-2 text-left border-b border-black">Acta</th>
            </tr>
          </thead>
          <tbody>
            {evaluaciones.map((ev, index) => (
              <tr key={index} className="border-t border-black">
                <td className="px-4 py-2 border-b border-black">{ev.materia}</td>
                <td className="px-4 py-2 border-b border-black">{ev.fecha}</td>
                <td className="px-4 py-2 border-b border-black">{ev.inscriptos}</td>
                <td className="px-4 py-2 border-b border-black">{ev.mesaEvaluadora}</td>
                <td className="px-4 py-2 border-b border-black">{ev.acta}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {/* Paginación */}
      <div className="mt-4 flex justify-between items-center">
        <button
          className="px-4 py-2 bg-gray-300 rounded disabled:opacity-50"
          onClick={handlePrevious}
          disabled={page === 0}
        >
          Anterior
        </button>
        <span className="text-sm">
          Página {page + 1} de {totalPages}
        </span>
        <button
          className="px-4 py-2 bg-gray-300 rounded disabled:opacity-50"
          onClick={handleNext}
          disabled={page >= totalPages - 1}
        >
          Siguiente
        </button>
      </div>
    </div>
  );
};

export default EvaluacionesRecientesGrid;