'use client'
import { useParams } from 'next/navigation';
import { ChevronUp, ArrowRight } from 'lucide-react';
import { useEffect, useState } from 'react';
import AnalisisIncidencia from '@/components/incidencias/AnalisisIncidencia';
import BitacoraEventos from '@/components/incidencias/BitacoraEventos';
import DynamicChart from '@/components/incidencias/DynamicChart';

type Grafico = {
  tipo: 'bar' | 'line' | 'doughnut';
  datos: number[];
  labels: string[];
  name: string;
};

type Log = {
  fecha: string;
  texto: string;
};

type Incidencia = {
  id: string;
  nombre: string;
  target: string;
  comentario: string;
  estado: string;
  analisis: string;
  graficos?: Grafico[];
  logs?: Log[];
};

export default function IncidenciaPage() {
  const params = useParams();
  const { id } = params;
  const [incidencia, setIncidencia] = useState<Incidencia | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchIncidencia = async () => {
      try {
        setLoading(true);
        const response = await fetch(`http://localhost:8000/incidencia/${id}`);
        
        if (!response.ok) {
          throw new Error(`Error ${response.status}: ${response.statusText}`);
        }
        
        const data = await response.json();
        setIncidencia(data);
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Error desconocido');
      } finally {
        setLoading(false);
      }
    };

    if (id) {
      fetchIncidencia();
    }
  }, [id]);

  if (loading) {
    return (
      <main className="p-8 flex items-center justify-center bg-gray-50 min-h-screen">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-gray-900 mx-auto"></div>
          <p className="mt-4 text-gray-600">Cargando incidencia...</p>
        </div>
      </main>
    );
  }

  if (error || !incidencia) {
    return (
      <main className="p-8 flex items-center justify-center bg-gray-50 min-h-screen">
        <div className="text-center">
          <p className="text-red-600 text-lg">Error: {error || 'No se pudo cargar la incidencia'}</p>
        </div>
      </main>
    );
  }

  // Convertir logs a formato de eventos para el componente BitacoraEventos
  const eventos = incidencia.logs?.map((log, index) => ({
    descripcion: log.texto,
    tiempo: new Date(log.fecha).toLocaleString('es-ES'),
    actual: index === 0
  })) || [];

  return (
    <main className="p-8 flex flex-col gap-8 bg-gray-50">
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Columna Izquierda */}
        <div className="flex flex-col gap-8 lg:col-span-1">
          {/* Card de Incidencia */}
          <div className="bg-[#333] text-white p-6 rounded-2xl shadow-lg">
            <h1 className="text-2xl font-bold">{incidencia.nombre}</h1>
            <p className="text-gray-400">{incidencia.target}</p>
            <p className="text-lg mt-4">{incidencia.comentario}</p>
            <p className="text-sm text-gray-400 mt-2">Estado: {incidencia.estado}</p>
          </div>

          {/* Card de Acción Recomendada - Coming Soon */}
          <div className="bg-white p-6 rounded-2xl shadow-lg border border-gray-200">
            <div className="flex justify-between items-center">
              <h2 className="text-xl font-bold">Acción recomendada</h2>
              <ChevronUp />
            </div>
            <div className="relative mt-4">
              <div className="blur-sm select-none">
                <p className="text-gray-500">Revisar análisis de la incidencia</p>
                <p className="mt-4 text-gray-700">Analizar los gráficos y logs para determinar la mejor acción a tomar.</p>
                <div className="flex justify-between mt-6">
                  <button className="flex items-center gap-2 text-gray-600" disabled>
                    Descartar acción <ArrowRight size={16} />
                  </button>
                  <button className="flex items-center gap-2 text-gray-600" disabled>
                    Realizar acción <ArrowRight size={16} />
                  </button>
                </div>
              </div>
              <div className="absolute inset-0 flex items-center justify-center bg-gray-100 bg-opacity-75 rounded-lg">
                <span className="bg-gray-800 text-white px-4 py-2 rounded-lg text-lg font-bold">Próximamente</span>
              </div>
            </div>
          </div>
        </div>

        {/* Columna Derecha - Primer Gráfico */}
        <div className="lg:col-span-2">
          {incidencia.graficos && incidencia.graficos.length > 0 ? (
            <DynamicChart grafico={incidencia.graficos[0]} />
          ) : (
            <div className="bg-white p-6 rounded-2xl shadow-lg border border-gray-200 h-96 flex items-center justify-center">
              <p className="text-gray-500">No hay gráficos disponibles</p>
            </div>
          )}
        </div>
      </div>

      {/* Análisis de la Incidencia */}
      <AnalisisIncidencia
        materia={incidencia.target}
        causas={[incidencia.analisis]}
        recomendaciones={['Revisar los datos de la incidencia', 'Analizar los gráficos generados']}
      />

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div className="lg:col-span-1">
          <BitacoraEventos eventos={eventos} />
        </div>
        <div className="lg:col-span-2">
          {incidencia.graficos && incidencia.graficos.length > 1 ? (
            <DynamicChart grafico={incidencia.graficos[1]} />
          ) : (
            <div className="bg-white p-6 rounded-2xl shadow-lg border border-gray-200 h-96 flex items-center justify-center">
              <p className="text-gray-500">No hay segundo gráfico disponible</p>
            </div>
          )}
        </div>
      </div>
    </main>
  );
}
