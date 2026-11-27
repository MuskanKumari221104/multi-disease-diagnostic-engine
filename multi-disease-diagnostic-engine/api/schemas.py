from pydantic import BaseModel, ConfigDict, Field

class StrictInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

class DiabetesInput(StrictInput):
    pregnancies: int = Field(ge=0, le=20)
    glucose: float = Field(gt=0, le=400)
    blood_pressure: float = Field(ge=0, le=250)
    skin_thickness: float = Field(ge=0, le=100)
    insulin: float = Field(ge=0, le=1000)
    bmi: float = Field(gt=0, le=100)
    diabetes_pedigree: float = Field(ge=0, le=3)
    age: int = Field(ge=1, le=120)

class HeartInput(StrictInput):
    age: int = Field(ge=1, le=120)
    resting_blood_pressure: float = Field(gt=0, le=300)
    cholesterol: float = Field(ge=0, le=700)
    max_heart_rate: float = Field(gt=0, le=250)
    oldpeak: float = Field(ge=0, le=10)
    sex: int = Field(ge=0, le=1)
    chest_pain_type: int = Field(ge=0, le=3)
    fasting_blood_sugar: int = Field(ge=0, le=1)

class BreastCancerInput(StrictInput):
    mean_radius: float = Field(gt=0, le=50)
    mean_texture: float = Field(gt=0, le=50)
    mean_perimeter: float = Field(gt=0, le=300)
    mean_area: float = Field(gt=0, le=3000)
    mean_smoothness: float = Field(gt=0, le=1)
    mean_compactness: float = Field(gt=0, le=1)
