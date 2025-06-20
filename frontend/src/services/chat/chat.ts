const NEXT_PUBLIC_API_AGENTE = process.env.NEXT_PUBLIC_API_AGENTE

interface chatInput {
  chat_id: string;
  mensaje: string
}

interface ChatResponse {
  respuesta: {
    respuesta: string;
    requiere_confirmacion: boolean;
  };
}

interface ChatResponseConfirm {
  respuesta: {
    respuesta: string;
  };
}

export interface ResponseRecomendations {
  respuesta: {
    titulo: string;
    descripcion: string;
  }[];
}


const sendMessage = async (body: chatInput): Promise<ChatResponse> => {
  const response = await fetch(`${NEXT_PUBLIC_API_AGENTE}/chat`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(body),
  });

  if (!response.ok) {
    throw new Error(`HTTP error! status: ${response.status}`);
  }

  const data: ChatResponse = await response.json();
  return data;
}

const sendMessageConfirm = async (body: chatInput): Promise<ChatResponseConfirm> => {
  const response = await fetch(`${NEXT_PUBLIC_API_AGENTE}/confirmacion`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(body),
  });

  if (!response.ok) {
    throw new Error(`HTTP error! status: ${response.status}`);
  }

  const data: ChatResponseConfirm = await response.json();
  return data;
}

const getRecomendations = async (body: chatInput): Promise<ResponseRecomendations> => {
  const response = await fetch(`${NEXT_PUBLIC_API_AGENTE}/recomendar`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(body),
  });

  if (!response.ok) {
    throw new Error(`HTTP error! status: ${response.status}`);
  }

  const data: ResponseRecomendations = await response.json();
  return data;
}

const crearIncidencias = async (body: chatInput): Promise<any> => {
  const response = await fetch(`${NEXT_PUBLIC_API_AGENTE}/crear_incidencia`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(body),
  });

  if(!response.ok){
    throw new Error(`HTTP error! status: ${response.status}`);
  }

  const data = response.json()
  return data
}


export { sendMessage, sendMessageConfirm, getRecomendations, crearIncidencias }