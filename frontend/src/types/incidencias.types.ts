type TipoIncidencia = 'alerta' | 'sugerencia' | 'satisfactoria';


export type Incidencia = {
  id: number;
  nombre: string;
  tipo: TipoIncidencia;
  materia: string;
  comentario: string;
};

