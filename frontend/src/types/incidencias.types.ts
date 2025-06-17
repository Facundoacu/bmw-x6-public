type TipoIncidencia = 'alerta' | 'sugerencia' | 'satisfactoria';
type EstadoIncidencia = 'Activa' | 'Inactiva'

export type Incidencia = {
  id: number;
  nombre: string;
  tipo: TipoIncidencia;
  target: string;
  comentario: string;
  estado: EstadoIncidencia
};