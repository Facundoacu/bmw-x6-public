import React from 'react'
import Link from 'next/link';
import { TriangleAlert, Lightbulb, CheckCircle, ArrowRight } from 'lucide-react';
import { Incidencia } from '@/types/incidencias.types'

type Props = {
  incidencia: Incidencia;
  index: number
};


export default function IncidenciaComponent({ incidencia }: Props) {
  const esActiva = incidencia.estado === 'Activa';

  return (
    <div
      className={`px-8 py-4 w-full rounded-xl shadow-sm flex flex-col gap-6 border-gray-300
        ${esActiva ? 'bg-[#444] text-white' : 'bg-gray-100 text-black'}`}
    >
      <div className="flex items-center">
        <TriangleAlert />
        <h2 className="text-lg font-semibold ml-2">{incidencia.nombre}</h2>
      </div>

      <div className="flex justify-between">
        <div className="flex flex-col w-3/4">
          <p className="text-2xl font-bold truncate">
            {incidencia.id} - {incidencia.target}
          </p>
          <p className="text-sm text-gray-400">{incidencia.comentario}</p>
        </div>

        <div className="flex flex-col justify-end">
          <Link
            href={`/incidencias/${incidencia.id}`}
            className={`flex items-center gap-1 text-sm font-medium rounded-2xl p-4 h-8
              ${esActiva ? 'bg-white text-[#444]' : 'bg-[#444] text-white'}`}
          >
            Detalles
            <ArrowRight size={16} />
          </Link>
        </div>
      </div>
    </div>
  );
}
