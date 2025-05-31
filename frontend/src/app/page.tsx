import EvaluacionesRecientesGrid from './EvaluacionesRecientesGrid';
import DonutChart from '@/components/home/DonutChart';
import Grafico from '@/components/home/Grafico';
import "../globals.css";
import IncidenciasActuales from '@/components/incidencias/IncidenciasActuales';
import ChatButton from '@/components/home/ChatButton';

export default function Home() {
  return (
    <main className="py-8 px-2 sm:px-20 flex flex-col gap-8 w-full overflow-x-hidden">
      <div className="flex flex-col md:flex-row gap-10">
        <IncidenciasActuales/>
      </div>
      <div className="flex flex-col md:flex-row gap-4 ">
        {/* Gráfico de líneas a la izquierda */}
        <div className="flex-1 rounded-xl shadow-sm p-4 border border-gray-300">
          <Grafico />
        </div>

        {/* Gráfico de donuts a la derecha */}
        <div className="w-full md:w-120 rounded-xl shadow-sm p-4 border border-gray-300">
          <DonutChart />
        </div>
      </div>
      <div className='flex'>
        <EvaluacionesRecientesGrid/>
      </div>
      <ChatButton/>
    </main>
  );
}