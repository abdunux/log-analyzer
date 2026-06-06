import os
from groq import Groq
from dotenv import load_dotenv
from parser import parse_file

# Charger la clé API depuis .env
load_dotenv()

# Initialiser le client Groq (gratuit)
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def analyze_logs(filepath):
    # 1. Parser les logs
    # Parser = lire le fichier texte et extraire les informations importantes de façon structurée.
    logs = parse_file(filepath)

    # 2. Préparer le résumé pour le LLM : Large Language Model
    logs_text = ""
    for log in logs:
        logs_text += f"- [{log['severity']}] {log.get('date', '?')} | {log['event']} | IP: {log.get('ip', 'N/A')} | User: {log.get('user', 'N/A')}\n"
        logs_text += f"  RAW: {log['raw']}\n\n"

    # 3. Construire le prompt
    prompt = f"""Tu es un expert en cybersécurité. 
Voici des logs système à analyser :
{logs_text}
Réponds en français avec :
1. 📋 RÉSUMÉ : Ce qui s'est passé en 2-3 phrases simples
2. ⚠️ ALERTES : Les événements dangereux détectés
3. 🔍 ANALYSE : Explication détaillée (attaques détectées, IPs suspectes...)
4. ✅ RECOMMANDATIONS : Actions concrètes à faire
"""

    # 4. Appeler le LLM via Groq
    print("🔄 Analyse en cours avec Groq (Llama 3)...\n")

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",  # Modèle gratuit et puissant
        messages=[
            {"role": "user", "content": prompt}
        ],
        max_tokens=1024
    )

    return response.choices[0].message.content


# TEST
if __name__ == '__main__':
    rapport = analyze_logs('data/sample.log')
    print(rapport)