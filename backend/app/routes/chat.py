"""
Chat routes for handling resume Q&A
"""
from fastapi import APIRouter, HTTPException, Request
from typing import Optional
import logging
from datetime import datetime
import os
import httpx

# Define router FIRST - this is what main.py imports
router = APIRouter()
logger = logging.getLogger(__name__)

# Simple request/response models (if schemas.py is missing)
from pydantic import BaseModel

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    session_id: str
    timestamp: datetime

class ChatHistoryResponse(BaseModel):
    session_id: str
    messages: list = []
    total_messages: int = 0

# Simple in-memory storage for demo
chat_history_store = {}

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: Request, chat_request: ChatRequest):
    """
    Main chat endpoint for resume Q&A
    """
    client_ip = request.client.host
    logger.info(f"Chat request from IP: {client_ip}")
    
    try:
        # Load resume content
        resume_path = os.getenv("RESUME_PATH", "./resume/resume.txt")
        
        # Check if resume exists, create default if not
        if not os.path.exists(resume_path):
            os.makedirs(os.path.dirname(resume_path), exist_ok=True)
            with open(resume_path, "w") as f:
                f.write("""
# John Doe - Full Stack Developer

## Skills
- React, TypeScript, Python, FastAPI
- SQLite, PostgreSQL, MongoDB
- Git, Docker

## Experience
- Software Engineer Intern at Tech Corp (2024-Present)
- Teaching Assistant at University (2023-2024)

## Projects
- AI Resume Chat Portfolio
- E-commerce Platform
- Task Management App

## Education
- B.Tech in Computer Science (2022-2026)
""")
        
        with open(resume_path, "r") as f:
            resume_content = f.read()
        
        # Generate or use existing session ID
        session_id = chat_request.session_id or f"session_{datetime.now().timestamp()}"
        
        # Initialize chat history for session if not exists
        if session_id not in chat_history_store:
            chat_history_store[session_id] = []
        
        # Get OpenRouter API key
        api_key = os.getenv("OPENROUTER_API_KEY")
        if not api_key:
            return ChatResponse(
                response="OpenRouter API key not configured. Please set OPENROUTER_API_KEY in .env file.",
                session_id=session_id,
                timestamp=datetime.now()
            )
        
        # Query OpenRouter
        response = await query_openrouter(
            resume_content=resume_content,
            user_question=chat_request.message,
            api_key=api_key
        )
        
        # Store in history
        chat_history_store[session_id].append({
            "role": "user",
            "content": chat_request.message,
            "timestamp": datetime.now().isoformat()
        })
        chat_history_store[session_id].append({
            "role": "assistant",
            "content": response,
            "timestamp": datetime.now().isoformat()
        })
        
        logger.info(f"Successfully processed chat request for session: {session_id}")
        
        return ChatResponse(
            response=response,
            session_id=session_id,
            timestamp=datetime.now()
        )
        
    except FileNotFoundError:
        logger.error("Resume file not found")
        raise HTTPException(
            status_code=500,
            detail="Resume file not found. Please ensure resume.txt exists in the resume folder."
        )
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred: {str(e)}"
        )

@router.get("/chat/history/{session_id}", response_model=ChatHistoryResponse)
async def get_chat_history_endpoint(session_id: str):
    """
    Retrieve chat history for a specific session
    """
    try:
        history = chat_history_store.get(session_id, [])
        
        return ChatHistoryResponse(
            session_id=session_id,
            messages=history,
            total_messages=len(history)
        )
        
    except Exception as e:
        logger.error(f"Error retrieving chat history: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Error retrieving chat history"
        )

@router.delete("/chat/session/{session_id}")
async def clear_chat_session(session_id: str):
    """
    Clear chat session history
    """
    try:
        if session_id in chat_history_store:
            chat_history_store[session_id] = []
        return {"message": f"Session {session_id} cleared successfully"}
    except Exception as e:
        logger.error(f"Error clearing session: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Error clearing session"
        )

async def query_openrouter(resume_content: str, user_question: str, api_key: str):
    """
    OpenRouter query with working free models
    """
    system_prompt = f"""You are a helpful assistant answering questions ONLY from this resume:
    
{resume_content}

If information is not in resume, say "Not found in resume"."""

    # Working free models from your test
    models_to_try = [
        os.getenv("OPENROUTER_MODEL", "stepfun/step-3.5-flash:free"),
        "stepfun/step-3.5-flash:free",          # ✅ Working
        "arcee-ai/trinity-large-preview:free",  # ✅ Working  
        "z-ai/glm-4.5-air:free",                # ✅ Working
        "google/gemma-3-27b-it:free",           # ✅ Working (may be rate limited)
    ]
    
    async with httpx.AsyncClient() as client:
        for model in models_to_try:
            try:
                logger.info(f"Trying model: {model}")
                response = await client.post(
                    "https://openrouter.ai/api/v1/chat/completions",
                    headers={
                        "Authorization": f"Bearer {api_key}",
                        "Content-Type": "application/json",
                        "HTTP-Referer": "http://localhost:8000",
                        "X-Title": "Portfolio Resume Chat"
                    },
                    json={
                        "model": model,
                        "messages": [
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": user_question}
                        ],
                        "temperature": 0.7,
                        "max_tokens": 500
                    },
                    timeout=30.0
                )
                
                if response.status_code == 200:
                    data = response.json()
                    logger.info(f"✅ Success with model: {model}")
                    return data["choices"][0]["message"]["content"]
                elif response.status_code == 429:
                    logger.warning(f"⏳ Rate limited on {model}, trying next...")
                    continue
                else:
                    logger.warning(f"❌ Model {model} failed: {response.status_code}")
                    continue
                    
            except Exception as e:
                logger.warning(f"⚠️ Model error on {model}: {str(e)[:50]}")
                continue
        
        # If all models fail
        return "I'm having trouble connecting to the AI service. Please try again later. (All free models currently unavailable)"