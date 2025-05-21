import DonutChart from './DonutChart';
import Grafico from './Grafico';
{/*ml-20, mt-10, mb-10, etc. te permiten mover cada gráfico a donde quieras:

ml = margin left

mt = margin top

mb = margin bottom
Cuál usar?
Para ajustes simples: usa ml, mt, mb, mr, etc.
Para colocar en cualquier lugar exacto de un panel: usa relative + absolute.*/
 }
export default function Home() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center bg-gray-100 p-10">
      <h1 className="text-3xl font-bold mb-20">Dashboard</h1>
      
      {/* Contenedor horizontal */}
      <div className="flex flex-row gap-20"> {/*esto lo separa en longitud entre estos*/ }
        <div className="w-[700px]"> 
          <Grafico />
        </div>
        <div className="w-[300px]">
          <DonutChart />
        </div>
      </div>
    </main>
  );
}