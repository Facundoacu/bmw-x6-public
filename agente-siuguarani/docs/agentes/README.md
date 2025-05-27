# Documentación de la carpeta `docs/agentes`

Esta carpeta contiene documentación sobre los agentes conversacionales implementados en el sistema.

## Agentes principales
- **Agente General**: Orquesta la interacción con el usuario, refina las consultas y gestiona el flujo conversacional. Se encarga de interpretar las intenciones del usuario y confirmar/refinar las consultas antes de delegarlas.
- **Agente Especializado**: Procesa consultas refinadas, especialmente aquellas relacionadas con la historia académica, y realiza llamadas a la API o razonamiento lógico según sea necesario.

Cada agente está diseñado para cumplir un rol específico dentro del flujo de conversación, facilitando la separación de responsabilidades y la extensibilidad del sistema.
