from typing import Dict

def responder_pregunta(pregunta: str) -> Dict[str, str]:
    if "Hii" in pregunta.lower():
        return {"respuesta": "¡Hola! ¿En qué puedo ayudarte? Soy tu agente Ia personal. Puedes preguntarme cualquier cosa."}
    else:
        return {"respuesta": f"Recibí tu pregunta: '{pregunta}'"}