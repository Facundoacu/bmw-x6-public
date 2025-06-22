import React from 'react'
import Link from 'next/link';
import { TriangleAlert, ArrowRight } from 'lucide-react';
import { Incidencia } from '@/types/incidencias.types'

type Props = {
  incidencia: Incidencia;
  index: number
};


export default function IncidenciaComponent({ incidencia, index }: Props) {
  const esActiva = incidencia.estado === 'Activa'
  console.log(incidencia)
  console.log(esActiva)
  return (
    <div className={`p-2 w-full rounded-xl flex flex-col gap-4 border-gray-300`}>
      <div className='flex items-center'>
        <TriangleAlert/>
        <h2 className="text-lg font-semibold ml-2">{incidencia.nombre}</h2>
      </div>
      <div className='flex justify-between'>
        <div className='flex flex-col w-3/5'>
          <p className="text-2xl font-bold truncate">{incidencia.id} - {incidencia.target}</p>
          <p className="text-sm text-gray-400 line-clamp-2">{incidencia.comentario}</p>
        </div>
        <div className='flex flex-col justify-end'>
          <Link
            href={`/incidencias/${incidencia._id}`}
            className={`flex items-center gap-1 text-sm font-medium rounded-2xl p-4 h-8 ${esActiva? 'bg-white text-[#444]' : 'bg-[#444] text-white'}`}
          >
            Detalles
            <ArrowRight size={16} />
          </Link>
        </div>
      </div>
    </div>
  );
}