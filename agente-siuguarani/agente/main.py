# Punto de entrada principal

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agente.agentes.agente_general import crear_agente_general
from agente.agentes.agente_especializado import crear_agente_especializado, generar_prompt
from agente.contexto.agente_general_system_message import AGENTE_GENERAL_SYSTEM_MESSAGE

if __name__ == "__main__":
    agente_general = crear_agente_general()
    agente_especializado = crear_agente_especializado()
    
    estado = "refinamiento"
    consulta_refinada_para_especialista = None 


    while True:

        if estado == "refinamiento":

            current_user_input = input("Usuario: ")
            agent_input_str = f"{AGENTE_GENERAL_SYSTEM_MESSAGE}\\nUsuario: {current_user_input}"

            respuesta_general_dict = agente_general.invoke({"input": agent_input_str})

            agent_output = respuesta_general_dict.get("output", "")

            if agent_output and not ("<consulta-refinada>" in agent_output):
                print(f"Agente General: {agent_output}")

            if "<consulta-refinada>" in agent_output:
                try:
                    consulta_refinada_para_especialista = agent_output.split("<consulta-refinada>:", 1)[1].strip()
                    if not consulta_refinada_para_especialista: 
                         print("Agente General: Parece que la consulta refinada está vacía. ¿Podrías intentarlo de nuevo o ser más específico?")
                         continue 

                    user_confirmation_text = input(f"Agente General: He entendido que tu consulta es: '{consulta_refinada_para_especialista}'. ¿Confirmas que quieres procesar esto? (Responde sí, no, o indica los cambios)\\nUsuario: ")
                    
                    # Enviar la confirmación del usuario al agente general para interpretación
                    prompt_for_confirmation_interpretation = (
                        f"Instrucción Especial: El usuario ha respondido a una solicitud de confirmación sobre una consulta previamente refinada. Tu tarea es interpretar su respuesta y determinar si es una aceptación para proceder o un rechazo/modificación.\\n"
                        f"Consulta Refinada Propuesta: '{consulta_refinada_para_especialista}'\\n"
                        f"Respuesta del Usuario a la Confirmación: '{user_confirmation_text}'\\n"
                        f"Analiza la 'Respuesta del Usuario a la Confirmación'.\\n"
                        f"- Si la respuesta indica una aceptación clara (ej. 'sí', 'dale', 'procede', 'correcto'), responde ÚNICAMENTE con la etiqueta '<confirmacion-positiva>'.\\n"
                        f"- Si la respuesta indica un rechazo (ej. 'no', 'cancela') o una solicitud de modificación (ej. 'no, mejor busca X', 'casi, pero cambia Y por Z'), responde con la etiqueta '<confirmacion-negativa>' seguida de una breve explicación o la nueva información proporcionada por el usuario para el siguiente ciclo de refinamiento. Ejemplo: '<confirmacion-negativa> El usuario quiere cambiar el año a 2023.'\\n"
                        f"No intentes refinar la consulta de nuevo en este paso, solo interpreta la confirmación y emite la etiqueta correspondiente."
            
                    )
                    
                    respuesta_confirmacion_dict = agente_general.invoke({"input": prompt_for_confirmation_interpretation})
                    confirmation_agent_output = respuesta_confirmacion_dict.get("output", "")

                    print(f"Agente General (Interpretación): {confirmation_agent_output}") # Mostrar la interpretación del agente

                    if "<confirmacion-positiva>" in confirmation_agent_output:
                        estado = "procesamiento"
                        # consulta_refinada_para_especialista ya está lista
                    elif "<confirmacion-negativa>" in confirmation_agent_output:
                        # El agente ya debería haber impreso la razón o la nueva info a través de su output.
                        # Si la respuesta del agente contiene la razón de la negativa, ya se imprimió.
                        # Si no, podemos añadir un mensaje genérico.
                        # (No es necesario imprimir "Entendido. Sigamos refinando..." aquí si el agente ya lo hizo)
                        consulta_refinada_para_especialista = None # Resetear para el siguiente ciclo de refinamiento
                        # El estado ya es "refinamiento" o se mantendrá así.
                    else:
                        print("Agente General: No pude obtener una confirmación clara. Sigamos refinando tu consulta.")
                        consulta_refinada_para_especialista = None
                        # El estado ya es "refinamiento" o se mantendrá así

                except IndexError:
                    print("Agente General: Hubo un problema al extraer la consulta refinada. Intentemos de nuevo.")

        elif estado == "procesamiento":

            print(f"""
                    Agente General: Entendido.
                    Procesando la consulta: '{consulta_refinada_para_especialista}'
                    con el agente especializado..."""
            
            )
            respuesta_especializada_dict = agente_especializado.invoke({"input": generar_prompt(consulta_refinada_para_especialista)})

            salida_especializada = respuesta_especializada_dict.get("output", "No se pudo obtener una respuesta del agente especializado.")
            print(f"Agente Especializado: {salida_especializada}")

            agent_output = agente_general.invoke({"input": """
                                   {SYSTEM_MESSAGE}
                                   Agente especializado respondio: {salida_especializada} 
                                   PREGUNTAR al usuario si esta conforme, con los resultados, proponer por ideas.
                                """}).get("output", "")
            
            print(f"Agente General: {agent_output}")

            estado = "refinamiento" 
            consulta_refinada_para_especialista = None

