import pytest
from pydantic import ValidationError
from api.schemas import DiabetesInput

def test_valid_payload():
    x=DiabetesInput(pregnancies=2,glucose=120,blood_pressure=70,skin_thickness=20,insulin=80,bmi=27.5,diabetes_pedigree=.4,age=30)
    assert x.age==30

def test_invalid_age_rejected():
    with pytest.raises(ValidationError):
        DiabetesInput(pregnancies=2,glucose=120,blood_pressure=70,skin_thickness=20,insulin=80,bmi=27.5,diabetes_pedigree=.4,age=0)
