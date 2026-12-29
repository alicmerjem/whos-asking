from collections.abc import Callable
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.ai import AIUnavailableError, ask_gemini
from app.detectors import ALL_DETECTORS
from app.gateway import Gateway, Reply
from app.masker import Masker

app = FastAPI(title="whos-asking")


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)


def get_ai() -> Callable[[str], str]:
    return ask_gemini


@app.post("/api/chat")
def chat(
    request: ChatRequest, ask_ai: Annotated[Callable[[str], str], Depends(get_ai)]
) -> Reply:
    gateway = Gateway(Masker(ALL_DETECTORS), ask_ai)
    try:
        return gateway.send(request.message)
    except AIUnavailableError as error:
        raise HTTPException(503, "The AI is not available, try again later") from error
