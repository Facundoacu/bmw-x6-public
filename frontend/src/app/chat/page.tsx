'use client';

import { Send } from 'lucide-react';
import { useState, useEffect } from 'react';
import { sendMessage, sendMessageConfirm, getRecomendations, crearIncidencias } from '@/services/chat/chat';

export default function Chat() {
  const [message, setMessage] = useState('');
  const [chatId,setChatId] = useState<string>(new Date().getTime().toString());
  const [messages, setMessages] = useState<string[]>([]);
  const [loading, setLoading] = useState(false);
  const [chatStep, setChatStep] = useState<'normal' | 'confirm' | 'final' | 'closed'>('normal');
  const [loadingRec,setLoadingRec] = useState<boolean>(true);
  const [initialRecomendations, setInitialRecomendations] = useState<any[]>([])

  const handleSend = (mensaje: string | null) => {
    if (chatStep === 'confirm') {
      handleSendConfirm();
    } else if (chatStep === 'final') {
      handleCrearIncidencia();
    } else {
      handleSendNormal(mensaje);
    }
  };

  const handleCrearIncidencia = async () => {
    if (message.trim() === '' || loading) return;

    const userMessage = message;
    setMessages((prev) => [...prev, `🧑‍💬 ${userMessage}`]);
    setMessage('');
    setLoading(true);

    try {
      const data = await crearIncidencias({
        chat_id: chatId,
        mensaje: userMessage,
      });

      if(data.respuesta.creoIncidencia){
        setMessages((prev) => [...prev, `🤖 Incidencia nro ${chatId} creada correctamente `]);
        setChatStep('closed')
        return;
      } else  {
        setMessages((prev) => [...prev, `🤖 No hemos creado la incidencia, en que te gustaria profundizar?`]);
        setChatStep('normal')
        return;
      }

    } catch (error) {
      console.error('Error al enviar el mensaje:', error);
      setMessages((prev) => [...prev, '❌ Error al obtener respuesta.']);
    } finally {
      setLoading(false);
    }
  };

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
      setChatStep("final")
      setLoading(false);
    }
  };

  const handleSendNormal = async (mensaje: string | null) => {
    if ((message.trim() === '' || loading) && !mensaje) return;

    const userMessage = !mensaje ?message: mensaje;
    setMessages((prev) => [...prev, `🧑‍💬 ${userMessage}`]);
    setMessage('');
    setLoading(true);

    try {
      const response = await sendMessage({
        chat_id: chatId,
        mensaje: userMessage,
      });
      console.log('Respuesta del backend:', response);

      if (response.respuesta.requiere_confirmacion){
        setChatStep('confirm')
      }
      setMessages((prev) => [...prev, `🤖 ${response.respuesta.respuesta}`]);
    } catch (error) {
      console.error('Error al enviar el mensaje:', error);
      setMessages((prev) => [...prev, '❌ Error al obtener respuesta.']);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    const fetchRecomendations = async () => {
      try {
        const response = await getRecomendations({ chat_id: chatId, mensaje: ''});
        console.log(response)
        setInitialRecomendations(response.respuesta || []);
      } catch (err) {
        console.error('Error al obtener recomendaciones', err);
      } finally {
        setLoadingRec(false)
      }
    };

    fetchRecomendations();
  }, []);

  return (
    <div className="flex items-center justify-center w-full h-full bg-gray-100">
      <div className="flex flex-col w-[90%] h-[90%] border rounded-lg shadow-md overflow-hidden">

        {/* Mensajes */}
        <div className="flex-1 flex-col p-4 overflow-y-auto space-y-2 bg-gray-50">
          {messages.length === 0 && !loading ? (
            <p className="text-gray-500 text-sm text-center">Todavía no hay mensajes.</p>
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

        {/* Sugerencias (sólo si no hay mensajes y no está cargando mensajes) */}
        {messages.length === 0 && !loading && (
          <>
            {loadingRec ? (
              // Loader para recomendaciones
              <div className="p-4 bg-white border-t text-gray-600 flex items-center gap-2">
                <svg className="animate-spin h-5 w-5 text-gray-500" viewBox="0 0 24 24">
                  <circle
                    className="opacity-25"
                    cx="12"
                    cy="12"
                    r="10"
                    stroke="currentColor"
                    strokeWidth="4"
                    fill="none"
                  />
                  <path
                    className="opacity-75"
                    fill="currentColor"
                    d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"
                  />
                </svg>
                <span>Cargando sugerencias...</span>
              </div>
            ) : (
              initialRecomendations.length > 0 && (
                <div className="p-4 bg-white border-t space-y-2">
                  <p className="text-gray-600 font-medium">
                    ¡Hola! Soy tu asistente para analizar los datos académicos. Estoy aqui para ayudarte a entender mejor la información y encontrar oportunidades para mejorar. 
                    No dudes en consultarme lo que necesites.
                    <br/>
                    <br/>
                    A continuación, te presento acciones rápidas que puedes realizar:
                  </p>
                    <div className="grid gap-2 sm:grid-cols-2">
                      {initialRecomendations.map((rec, index) => (
                        <button
                          key={index}
                          onClick={() => {
                            const cleanTitle = rec.titulo.replaceAll('*', '');
                            setMessage(cleanTitle);
                            handleSend(cleanTitle);
                          }}
                          className="group text-left px-3 py-2 rounded-lg bg-white border border-gray-200 shadow-sm hover:shadow-md transition-all hover:-translate-y-0.5 hover:bg-violet-50 active:scale-95 cursor-pointer"
                        >
                          <div className="flex items-center gap-2">
                            <div className="flex-shrink-0 w-6 h-6 rounded-full bg-violet-100 text-violet-700 flex items-center justify-center text-xs font-bold">
                              {index + 1}
                            </div>
                            <p className="font-medium text-gray-700 group-hover:text-violet-700 text-sm leading-tight">
                              {rec.titulo.replace(/\*/g, '')}
                            </p>
                          </div>
                        </button>
                      ))}
                    </div>


                </div>
              )
            )}
          </>
        )}


        {/* Input + Botón */}
        {chatStep === 'closed' ? (
          <div className="flex items-center justify-center border-t p-6 bg-gray-50">
            <div className="text-center">
              <div className="text-gray-500 text-lg font-medium mb-2">Chat finalizado</div>
              <div className="text-gray-400 text-sm">La incidencia ha sido creada exitosamente</div>
            </div>
          </div>
        ) : (
          <div className="flex items-center border-t p-4 bg-white">
            <div className="relative w-full">
              <input
                type="text"
                className="w-full border border-gray-300 rounded-full px-4 py-2 pr-28 focus:outline-none focus:ring-2 focus:ring-black-200"
                placeholder="Escribe tu mensaje..."
                value={message}
                onChange={(e) => setMessage(e.target.value)}
                onKeyDown={(e) => e.key === 'Enter' && handleSend(null)}
              />
              <button
                onClick={() => handleSend(null)}
                disabled={loading}
                className="absolute right-1 top-1 bottom-1 bg-black text-white px-4 rounded-full flex items-center gap-2 transition-all disabled:opacity-50"
              >
                {loading ? '...' : <Send className="w-4 h-4" />}
              </button>
            </div>
          </div>
        )}

      </div>
    </div>

  );
}
