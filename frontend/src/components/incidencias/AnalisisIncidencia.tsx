'use client';

import { Sparkles, MessageSquareText } from 'lucide-react';

type Props = {
  materia: string;
  causas: string[];
  recomendaciones: string[];
};

export default function AnalisisIncidencia({ materia, causas, recomendaciones }: Props) {
  return (
    <div className="bg-white p-6 rounded-2xl shadow-lg border border-gray-200 w-full">
      <div className="flex justify-between items-center mb-4">
        <div className="flex items-center gap-2">
          <Sparkles className="text-gray-700" />
          <h2 className="text-xl font-bold">Análisis para "{materia}"</h2>
        </div>
        <button className="bg-gray-800 text-white px-4 py-2 rounded-lg flex items-center gap-2 text-sm hover:bg-gray-700 transition-colors">
          Abrir en el chat <MessageSquareText size={16} />
        </button>
      </div>

      <div className="mb-6">
        <h3 className="font-bold text-lg mb-2">Posibles Causas</h3>
        <ul className="list-disc list-inside text-gray-700 space-y-1">
          {causas.map((causa, index) => (
            <li key={index}>{causa}</li>
          ))}
        </ul>
      </div>

      <div>
        <h3 className="font-bold text-lg mb-2">Recomendaciones</h3>
        <ul className="list-disc list-inside text-gray-700 space-y-1">
          {recomendaciones.map((rec, index) => (
            <li key={index}>{rec}</li>
          ))}
        </ul>
      </div>

      <div className="text-center text-gray-500 text-xs mt-8">
        <p>El Agente puede cometer errores, asi que verifica las respuestas</p>
      </div>
    </div>
  );
} 