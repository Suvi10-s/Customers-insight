from pydantic import BaseModel

class Data(BaseModel):
    Recency:int
    Frequency:int
    Monetary:int