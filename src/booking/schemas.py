from pydantic import BaseModel

class About(BaseModel):
    name:str|None = None
    symptoms : list[str] | None = None
    duration : str | None = None
    concern_note : str | None = None
    seenBefore : bool | None = None

class Psychologist(BaseModel):
    name: str | None = None
    psychologistId: str | None = None

class SlotTime(BaseModel):
    id : str | None = None
    day : str | None = None
    from_time : str | None = None
    to_time : str | None = None

class BookingSession(BaseModel):
    HelpWith: str
    about: About
    psychologist: Psychologist
    time: SlotTime
    psychologist_id: str
    user_id: str
