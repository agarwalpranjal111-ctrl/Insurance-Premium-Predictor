from pydantic import BaseModel, Field
from typing import Dict

class PredictionResponse(BaseModel):
    predicted_class: str = Field(..., description="The predicted insurance premium category based on the input features.", example="medium")
    confidence: float = Field(..., description="The confidence score of the prediction, ranging from 0 to 1.", example=0.85)
    class_probabilities: Dict[str, float] = Field(..., description="A dictionary containing the probabilities for each insurance premium category.", example={"low": 0.01, "medium": 0.85, "high": 0.84})
