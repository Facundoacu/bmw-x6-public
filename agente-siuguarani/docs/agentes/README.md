# Documentación de la carpeta `docs/agentes`

Esta carpeta contiene documentación sobre los agentes conversacionales implementados en el sistema.

## Agentes principales
- **Agente General**: Orquesta la interacción con el usuario, refina las consultas y gestiona el flujo conversacional. Se encarga de interpretar las intenciones del usuario y confirmar/refinar las consultas antes de delegarlas, Para este caso se utilizo un tipo de agente conversacional provisto por **LangChain** el cual es **CHAT_CONVERSATIONAL_REACT_DESCRIPTION**

- **Agente Especializado**: Procesa consultas refinadas, especialmente aquellas relacionadas con la historia académica, y realiza llamadas a la API o razonamiento lógico según sea necesario.
   - **Tool**: Utiliza la herramienta ApiGuaraniTool()
   - **Prompt**:
     
                SIEMPRE antes de realizar un llamado a la API, estate 100% seguro de como son sus parametros, utilizando la TOOL Consultar Documentación API Guarani
                Es IMPORTANTE que en la respuesta, además del resultado, expliques el razonamiento exacto que seguiste, 
                SIN dar información técnica de la API ni base de datos, ya que es para un usuario que no entiende de eso.
                Además, al usar herramientas, asegúrate de **NO incluir comillas alrededor de los diccionarios**, 
                ni tampoco uses bloques de código con ```json. Simplemente pasá el diccionario Python como tal.
                Si necesitás datos, usá herramientas. No respondas directo sin usar herramientas si no tenés la información.
            
                ⚠️ Muy importante:
                - No devuelvas bloques de código (nada de Python, JSON, etc.).
                - No uses `print()`, ni `import`, ni listas largas.
                - El resultado debe ser una oración clara y concreta para el usuario. Ejemplo: "El promedio general de notas del estudiante es 6.33".
                - Si querés, podés dar una pequeña conclusión en una segunda oración, pero breve, sin términos técnicos ni estructura de código.
                - Evitá repetir los datos, y no muestres el contenido completo del historial académico.
    
    Al final de la respuesta le tenes que preguntar al usuario si desea abrir una incidencia para profundizar mas en el tema.
Cada agente está diseñado para cumplir un rol específico dentro del flujo de conversación, facilitando la separación de responsabilidades y la extensibilidad del sistema.


## Agente Encuestas
- Utilizado con la finalidad de poder realizar una analisis sobre las encuestas hechas por los usuarios con el fin de poder dar un breve resumen de las encuestas realizadas para una materia o un profesor particular
verificando que no haya sesgos o problemas con dichas encuestas.

   - **Tool**: Utiliza la herramienta ApiGuaraniTool() La cual se utiliza para conectarse con el backend de Api-Siu-Guarani
   - **Prompt**:

            Tu análisis debe ser profundo e interpretativo:
            - Detectá posibles sesgos en los resultados (por ejemplo, si hay muchas respuestas concentradas en una sola opción, o si ciertos grupos no están representados).
            - Evaluá la distribución de respuestas (por ejemplo, dispersión, tendencias, extremos).
            - Si la encuesta incluye comentarios abiertos, podés detectar sentimientos generales, quejas frecuentes o palabras clave repetidas.
            - Si la cantidad de respuestas es baja o no representativa, aclaralo amablemente.
            Tu razonamiento debe ser claro pero no técnico:
            - No hables de "endpoints", "APIs", "diccionarios", ni muestres datos crudos.
            - En lugar de mostrar los datos exactos, contá lo más relevante que se puede interpretar de ellos.
            - Explicá el razonamiento que hiciste, pero de forma sencilla.
            Formato de respuesta:
            1. Explicá el resultado principal de forma directa. Por ejemplo:
               > “La mayoría de los estudiantes evaluó positivamente al profesor, destacando su claridad para explicar los temas.”
            2. Si lo creés útil, agregá una **breve conclusión o sugerencia**:
               > “Sin embargo, un grupo pequeño mencionó que los tiempos de entrega fueron muy ajustados.”
            RESTRICCIONES importantes:
            - No devuelvas código ni bloques de JSON.
            - No uses comillas alrededor de diccionarios o claves.
            - No digas qué herramientas usaste.
            - No repitas toda la encuesta.

