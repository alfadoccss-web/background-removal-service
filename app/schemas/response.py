from pydantic import BaseModel


class RemoveBackgroundResponse(BaseModel):
    processed_files: list[str]
