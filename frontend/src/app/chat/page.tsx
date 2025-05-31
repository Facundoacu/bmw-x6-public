'use client';

import { Send } from 'lucide-react';
import { useState } from 'react';
import { sendMessage, sendMessageConfirm } from '@/services/chat/chat';

export default function Chat() {
  const [message, setMessage] = useState('');
  const [chatId,setChatId] = useState<string>('2')
  const [messages, setMessages] = useState<string[]>([]);
  const [loading, setLoading] = useState(false);
  const [requireConfirmation,setRequireConfirmation] = useState(false) 

  const handleSend = () => {
    console.log(chatId)
    if(requireConfirmation){
      handleSendConfirm()
    } else {
      handleSendNormal()
    }
  }

  const handleSendConfirm = async () => {
    if (message.trim() === '' || loading) return;

    const userMessage = message;
    setMessages((prev) => [...prev, `🧑‍💬 ${userMessage}`]);
    setMessage('');
    setLoading(true);

    try {
      const response = await sendMessageConfirm({
        chat_id: chatId,
        mensaje: userMessage,
      });


      setMessages((prev) => [...prev, `🤖 ${response.respuesta.respuesta}`]);
    } catch (error) {
      console.error('Error al enviar el mensaje:', error);
      setMessages((prev) => [...prev, '❌ Error al obtener respuesta.']);
    } finally {
      setRequireConfirmation(false)
      setLoading(false);
      setChatId((Number(chatId) + 1).toFixed())
    }
  };

  const handleSendNormal = async () => {
    if (message.trim() === '' || loading) return;

    const userMessage = message;
    setMessages((prev) => [...prev, `🧑‍💬 ${userMessage}`]);
    setMessage('');
    setLoading(true);

    try {
      const response = await sendMessage({
        chat_id: chatId,
        mensaje: userMessage,
      });


      setRequireConfirmation(response.respuesta.requiere_confirmacion)
      setMessages((prev) => [...prev, `🤖 ${response.respuesta.respuesta}`]);
    } catch (error) {
      console.error('Error al enviar el mensaje:', error);
      setMessages((prev) => [...prev, '❌ Error al obtener respuesta.']);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex items-center justify-center w-full h-full bg-gray-100">
      <div className="flex flex-col w-[90%] h-[90%] border rounded-lg shadow-md overflow-hidden">
        {/* Mensajes */}
        <div className="flex-1 p-4 overflow-y-auto space-y-2 bg-gray-50">
          {messages.length === 0 && !loading ? (
            <p className="text-gray-500 text-sm">Todavía no hay mensajes.</p>
          ) : (
            <>
              {messages.map((msg, idx) => (
                <div
                  key={idx}
                  className={`px-4 py-2 rounded-lg w-[100%] ${msg.startsWith('🧑‍💬')
                    ? 'bg-violet-100 self-end text-right'
                    : msg.startsWith('🤖')
                      ? 'bg-gray-200 self-start'
                      : 'bg-red-100 text-red-600'
                    }`}
                >
                  {msg.replace(/^🧑‍💬 |^🤖 /, '')}
                </div>
              ))}
                {loading && (
                  <div className="px-4 py-2 rounded-lg w-fit bg-gray-200 self-start text-gray-600 font-medium">
                    <span className="typing-dots flex gap-1">
                      <span className="animate-bounce [animation-delay:.0s]">.</span>
                      <span className="animate-bounce [animation-delay:.2s]">.</span>
                      <span className="animate-bounce [animation-delay:.4s]">.</span>
                    </span>
                  </div>
                )}
            </>
          )}

        </div>

        {/* Input + Botón */}
        <div className="flex items-center border-t p-4 bg-white">
          <div className="relative w-full">
            <input
              type="text"
              className="w-full border border-gray-300 rounded-full px-4 py-2 pr-28 focus:outline-none focus:ring-2 focus:ring-black-200"
              placeholder="Escribe tu mensaje..."
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              onKeyDown={(e) => e.key === 'Enter' && handleSend()}
            />
            <button
              onClick={handleSend}
              disabled={loading}
              className="absolute right-1 top-1 bottom-1 bg-black text-white px-4 rounded-full flex items-center gap-2 transition-all disabled:opacity-50"
            >
              {loading ? '...' : <Send className="w-4 h-4" />}
            </button>
          </div>
        </div>
      </div>
    </div>

  );
}
