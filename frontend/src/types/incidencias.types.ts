type TipoIncidencia = 'alerta' | 'sugerencia' | 'satisfactoria';
type EstadoIncidencia = 'Activa' | 'Inactiva'

export type Incidencia = {
  _id: string;
  id: number;
  nombre: string;
  tipo: TipoIncidencia;
  target: string;
  comentario: string;
  estado: EstadoIncidencia
};