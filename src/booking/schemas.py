from pydantic import BaseModel, ConfigDict

class About(BaseModel):
    model_config = ConfigDict(extra="allow")
    name:str|None = None
    symptoms : list[str] | None = None
    duration : str | None = None
    concern_note : str | None = None
    seenBefore : bool | None = None

class Psychologist(BaseModel):
    model_config = ConfigDict(extra="allow")
    name: str | None = None
    psychologistId: str | None = None


class SlotTime(BaseModel):
    model_config = ConfigDict(extra="allow")
    from_time : str | None = None
    to_time : str | None = None


class BookingSession(BaseModel):
    HelpWith: str
    about: str
    psychologist: Psychologist
    time: SlotTime
    psychologist_id: str
    userId: str
