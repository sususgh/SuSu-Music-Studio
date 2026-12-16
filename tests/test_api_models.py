import pytest
from pydantic import ValidationError
from susu_music_studio.main import GenerateRequest

def test_generation_request_defaults():
    request = GenerateRequest(prompt="A warm Chinese piano ballad")
    assert request.duration == 180
    assert request.instrumental is False
    assert request.lyrics == ""

def test_generation_request_rejects_out_of_range_duration():
    with pytest.raises(ValidationError):
        GenerateRequest(prompt="A song", duration=900)

def test_generation_request_rejects_empty_prompt():
    with pytest.raises(ValidationError):
        GenerateRequest(prompt="")
