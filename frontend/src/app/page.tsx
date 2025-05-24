import EvaluacionesRecientesGrid from './EvaluacionesRecientesGrid';
import DonutChart from './DonutChart';
import Grafico from './Grafico';

export default function Home() {
  return (
    <main className="flex flex-col items-center justify-center bg-gray-100 p-10 min-h-screen">
      <h1 className="text-3xl font-bold mb-10">Dashboard</h1>
        <div className="max-w-5xl mx-auto mt-10">
          <EvaluacionesRecientesGrid />
        </div>
      <div className="flex flex-row gap-10 w-full max-w-6xl">
        {/* Gráfico de líneas a la izquierda */}
        <div className="flex-1 bg-white rounded-xl shadow-md p-4">
          <Grafico />
        </div>

        {/* Gráfico de donuts a la derecha */}
        <div className="w-80 bg-white rounded-xl shadow-md p-4">
          <DonutChart />
        </div>
      </div>
    </main>
  );
}