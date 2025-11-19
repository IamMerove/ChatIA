from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import os

app = FastAPI(
    title="AI Learning Arena API",
    description= "API pour Chat Educatif avec IA",
    version = "1.0.0"
)

# ========== CONFIGURATION CORS ==========
# TRÈS IMPORTANT : Permet à React (port 5173) de communiquer avec FastAPI

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# ========== MODÈLES PYDANTIC ==========
# Définit la structure des données que l'API accepte

class Message(BaseModel):
    """Modele pour un message individuel"""
    role :str  # "user" ou "assistant"
    content:str # Contenu du message

class ChatRequest(BaseModel):
    """Modèle pour la requête de chat"""
    messages: List[Message]  # Liste de tous les messages de la conversation

class ChatResponse(BaseModel):
    """Modèle pour la réponse de chat"""
    response: str # Reponse de l'IA

# ========== ROUTES ==========

@app.get("/")
async def root():
    """Route de test pour verifier que l'API fonctionne"""
    return{
        "message":"AI Lerning Arena API",
        "status" : "online",
        "version":"1.0.0"
    }

@app.get("/health")
async def health_check():
    """Route de health check"""
    return {"status":"healthy"}

@app.post("/chat",response_model=ChatResponse )
async def chat_endpoint(request:ChatRequest):
    """
    Endpoint principal pour le chat
    
    Pour l'instant, retourne une réponse simulée.
    Nous intégrerons Groq à la prochaine étape.
    """

  # Vérifier qu'il y a au moins un message
    if not request.messages:
        raise HTTPException(status_code=400, detail="Aucun message fourni")
    # Récupérer le dernier message de l'utilisateur
    last_message = request.messages[-1]

    # Réponse simulée (pour tester que tout fonctionne)

    simulated_response = f"✅ API FastAPI opérationnelle ! Tu as dit : '{last_message.content}'. Bientôt, ce sera Groq qui répondra !"
    
    return ChatResponse(response=simulated_response)

# ========== POINT D'ENTRÉE ==========

if __name__== "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)