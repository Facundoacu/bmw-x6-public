'use client';

type Evento = {
  descripcion: string;
  tiempo: string;
  actual?: boolean;
};

type Props = {
  eventos: Evento[];
};

export default function BitacoraEventos({ eventos }: Props) {
  return (
    <div className="bg-white p-6 rounded-2xl shadow-lg border border-gray-200 h-full">
      <h2 className="text-xl font-bold mb-6">Bitácora de Eventos</h2>
      <div className="relative pl-4">
        {/* Vertical line */}
        <div className="absolute left-6 top-2 bottom-8 w-0.5 bg-gray-200"></div>

        <div className="space-y-6">
            {eventos.map((evento, index) => (
            <div key={index} className="flex items-center gap-4 relative">
                <div className={`w-4 h-4 rounded-full z-10 ${evento.actual ? 'bg-gray-800 ring-4 ring-gray-200' : 'bg-gray-300'}`}></div>
                <div className="flex justify-between w-full items-center">
                <p className="text-gray-700 truncate">{evento.descripcion}</p>
                <p className="text-gray-500 text-sm flex-shrink-0 ml-4">{evento.tiempo}</p>
                </div>
            </div>
            ))}
            
            {/* View all link */}
            <div className="flex items-center gap-4 relative">
                <div className="w-4 h-4 rounded-full border-2 border-gray-400 bg-white z-10"></div>
                <a href="#" className="text-blue-600 hover:underline">view all</a>
            </div>
        </div>
      </div>
    </div>
  );
} 