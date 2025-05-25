import React from 'react'
import Link from 'next/link';
import { TriangleAlert, Lightbulb, CheckCircle, ArrowRight } from 'lucide-react';
import { Incidencia } from '@/types/incidencias.types'

type Props = {
  incidencia: Incidencia;
  index: number
};


export default function IncidenciaComponent({ incidencia, index }: Props) {
  const getIcon = () => {
    switch (incidencia.tipo) {
      case 'alerta':
        return <TriangleAlert className="w-5 h-5 mr-2" />;
      case 'sugerencia':
        return <Lightbulb className="w-5 h-5 mr-2" />;
      case 'satisfactoria':
        return <CheckCircle className="w-5 h-5 mr-2" />;
      default:
        return null;
    }
  };
  return (
    <div className={`px-8 py-4 w-full md:w-1/2 rounded-xl shadow-sm border flex flex-col gap-6 border-gray-300 ${index === 0? 'bg-[#444] text-white': ''}`}>
      <div className='flex items-center'>
        {getIcon()}
        <h2 className="text-lg font-semibold ml-2">{incidencia.nombre}</h2>
      </div>
      <div className='flex justify-between'>
        <div className='flex flex-col w-3/4'>
          <p className="text-2xl font-bold truncate">{incidencia.id} - {incidencia.materia}</p>
          <p className="text-sm text-gray-400">{incidencia.comentario}</p>
        </div>
        <div className='flex flex-col justify-end'>
          <Link
            href={`/incidencias/${incidencia.id}`}
            className={`flex items-center gap-1 text-sm font-medium rounded-2xl p-4 h-8 ${index === 0 ? 'bg-white text-[#444]' : 'bg-[#444] text-white'}`}
          >
            Detalles
            <ArrowRight size={16} />
          </Link>
        </div>
      </div>
    </div>
  );
}