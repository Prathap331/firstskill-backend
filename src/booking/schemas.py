from pydantic import BaseModel

class BookingSession(BaseModel):
    HelpWith:str
    about:str
    psychologist:dict[str, str]
    time : dict[str,str]
    psychologist_id : str
    userId : str