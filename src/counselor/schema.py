from pydantic import BaseModel
from typing import Any, Literal


class CounselorUpdateRequest(BaseModel):
    psychologistId: str
    col_name: Literal[
        "metrics",
        "specialist_programs",
        "languages",
        "qualifications_training",
        "name",  
        "bio",
    ]
    data: dict[str, Any] | list[str] | str | int | float | bool

