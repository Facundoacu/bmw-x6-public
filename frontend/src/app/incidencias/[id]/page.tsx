'use client'
import { useParams } from 'next/navigation';

export default function IncidenciaPage() {
  const params = useParams();
  const { id } = params;

  return (
    <main className="flex flex-col items-center justify-center min-h-screen bg-gray-50 px-4">
      <h1 className="text-3xl font-bold mb-4">Incidencia #{id}</h1>
      <p>Detalles de la incidencia {id} en construcción.</p>
    </main>
  );
}
