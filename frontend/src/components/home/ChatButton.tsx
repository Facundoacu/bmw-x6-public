import { MessageCircle } from 'lucide-react';
import Link from 'next/link';

export default function ChatButton() {
  return (
    <Link href="/chat" className="fixed bottom-6 right-6 z-50 group">
      <div className="flex items-center bg-violet-600 text-white h-16 w-16 group-hover:w-64 rounded-full shadow-xl overflow-hidden transition-all duration-300 ease-in-out cursor-pointer">
        {/* Ícono siempre visible */}
        <div className="w-16 h-16 flex items-center justify-center shrink-0">
          <MessageCircle className="w-8 h-8" />
        </div>

        {/* Texto visible solo en hover */}
        <span className="opacity-0 group-hover:opacity-100 transition-opacity duration-300 text-lg whitespace-nowrap">
          Hablar con el agente
        </span>
      </div>
    </Link>
  );
}
