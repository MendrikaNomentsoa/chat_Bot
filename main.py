from fastapi import FastAPI
from pydantic import BaseModel
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Charge les variables du fichier .env
load_dotenv()

# Configure Gemini avec ta clé API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Initialise le modèle Gemini
model = genai.GenerativeModel("gemini-2.5-flash")

# Crée l'application FastAPI
app = FastAPI()

# Le modèle de données — ce que l'utilisateur envoie
class Message(BaseModel):
    texte: str

# Route GET — juste pour vérifier que l'API fonctionne
@app.get("/")
def accueil():
    return {"message": "Chatbot Gemini est en ligne !"}

# Route POST — envoie un message et reçoit une réponse de Gemini
@app.post("/chat")
def chat(message: Message):
    reponse = model.generate_content(message.texte)
    return {
        "question": message.texte,
        "reponse": reponse.text
    }

