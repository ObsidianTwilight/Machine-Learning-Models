from pydantic import BaseModel, Field, field_validator
from typing import Annotated, Optional, Literal

class UserInput(BaseModel):
    PassengerId: Annotated[int, Field(title='Passenger ID', gt=891, examples=[892, 1040])]
    Name: Annotated[str, Field(title='Name of Passenger')]
    Pclass: Annotated[int, Field(title='Class', ge=1, le=3)]
    Sex: Annotated[str, Field(examples=['male', 'female'])]
    Age: Annotated[Optional[float], Field(ge=0, le=120, default=None)]
    SibSp: Annotated[int, Field(ge=0, le=8)]
    Parch: Annotated[int, Field(ge=0, le=6)]
    Ticket: Annotated[str, Field(default="Unknown")]
    Fare: Annotated[float, Field(ge=0, le=600)]
    Cabin: Annotated[Optional[str], Field(default=None)]
    Embarked: Annotated[Literal['S', 'C', 'Q'], Field(default='S')]

    @field_validator('Fare')
    @classmethod
    def normalize_fare(cls, val: float) -> float:
        return round(val, 2)