from pydantic import BaseModel


class MindMirrorResponse(BaseModel):
    original_thought: str
    thinking_pattern: str
    reflection: str
    question: str