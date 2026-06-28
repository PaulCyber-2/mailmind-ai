import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


def build_prompt(subject, body):
    return f"""
Eres un asistente ejecutivo experto en productividad.

Analiza el siguiente correo y responde ÚNICAMENTE con este formato:

Resumen:
(Resumen en máximo 2 líneas)

Prioridad:
Alta | Media | Baja

Acción:
(Qué debe hacer el usuario)

Asunto:
{subject}

Contenido:
{body}
"""


def summarize_with_groq(prompt):
    from groq import Groq

    client = Groq(api_key=GROQ_API_KEY)

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": "Eres un asistente especializado en analizar correos electrónicos."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_tokens=250
    )

    return response.choices[0].message.content


def summarize_with_gemini(prompt):
    from google import genai

    client = genai.Client(api_key=GEMINI_API_KEY)

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text


def summarize_email(subject, body):
    prompt = build_prompt(subject, body)

    if GROQ_API_KEY:
        try:
            return summarize_with_groq(prompt)
        except Exception as error:
            print("Groq falló, probando Gemini:", error)

    if GEMINI_API_KEY:
        try:
            return summarize_with_gemini(prompt)
        except Exception as error:
            print("Gemini falló:", error)

    return """
Resumen:
No se pudo generar el resumen con IA.

Prioridad:
Baja

Acción:
Revisar manualmente este correo.
"""