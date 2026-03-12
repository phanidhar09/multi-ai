import os
import sys

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import  List,Optional

from app.core.ai_agent import get_response_from_AI
from app.config.settings import settings
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

from dotenv import load_dotenv

load_dotenv()

logger= get_logger(__name__)

app= FastAPI(title="MULTI AI AGENT")

class QueryRequest(BaseModel):
    query: str
    llm_id: str
    messages: Optional[List[str]]
    allow_search: bool 
    system_prompt: str= " "

@app.post("/chat")
def chat_endpoint(query_request: QueryRequest):

    logger.info(f"Received query: {query_request.query} for model: {query_request.llm_id}")
    if query_request.llm_id not in settings.ALLOWED_MODELS:
        logger.error(f"Model {query_request.llm_id} is not allowed.")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Model not allowed")
    try:
        response = get_response_from_AI(
            llm_id= query_request.llm_id,
            query=query_request.query,
            messages=query_request.messages,
            allow_search=query_request.allow_search,
            system_prompt=query_request.system_prompt
        )
        logger.info(f"Response generated successfully for model: {query_request.llm_id}")
        return {"response": response}
    except Exception as e:
        logger.error(f"An error occurred: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                             detail=str(CustomException("Failed to generate response", str(e))))