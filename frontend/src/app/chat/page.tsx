'use client';

import { Send } from 'lucide-react';
import { useState } from 'react';

export default function Chat() {
  const [message, setMessage] = useState('');
  const [messages, setMessages] = useState<string[]>([]);

  const handleSend = () => {
    if (message.trim() === '') return;
    setMessages([...messages, message]);
    setMessage('');
  };

  return (
    <div className="flex flex-col h-100 max-w-xl mx-auto border rounded-lg shadow-md overflow-hidden">
      {/* Encabezado del chat */}
      <div className="bg-violet-600 text-white px-4 py-3 text-lg font-semibold">
        Chat con el agente
      </div>

      {/* Mensajes */}
      <div className="flex-1 p-4 overflow-y-auto space-y-2 bg-gray-50">
        {messages.length === 0 ? (
          <p className="text-gray-500 text-sm">Todavía no hay mensajes.</p>
        ) : (
          messages.map((msg, idx) => (
            <div key={idx} className="bg-violet-100 px-4 py-2 rounded-lg self-start max-w-[80%]">
              {msg}
            </div>
          ))
        )}
      </div>

      {/* Input + Botón */}
      <div className="flex items-center border-t p-4 bg-white">
        <input
          type="text"
          className="flex-1 border border-gray-300 rounded-full px-4 py-2 mr-2 focus:outline-none focus:ring-2 focus:ring-violet-500"
          placeholder="Escribe tu mensaje..."
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && handleSend()}
        />
        <button
          onClick={handleSend}
          className="flex items-center gap-2 bg-violet-600 text-white px-4 py-2 rounded-full hover:bg-violet-700 transition-all"
        >
          Preguntar al agente
          <Send className="w-4 h-4" />
        </button>
      </div>
    </div>
  );
}
