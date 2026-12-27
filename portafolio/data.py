import json
from pathlib import Path
from typing import List

from pydantic import AliasChoices, BaseModel, Field


class Media(BaseModel):
    email: str = ""
    cv: str = ""
    github: str = ""
    linkedin: str = Field(
        default="", validation_alias=AliasChoices("linkedin", "likedin")
    )


class Technology(BaseModel):
    icon: str = ""
    name: str = ""


class Info(BaseModel):
    icon: str = ""
    title: str = ""
    subtitle: str = ""
    description: str = ""
    date: str = ""
    certificate: str = ""
    technologies: List[Technology] = []
    image: str = ""
    url: str = ""
    github: str = ""
    image_alt: str = ""
    category: str = ""
    challenge: str = ""
    implementation: str = ""
    scope: str = ""
    featured: bool = False
    sources: List[str] = Field(default_factory=list)


class Capability(BaseModel):
    icon: str
    title: str
    description: str
    tools: str
    evidence: str
    url: str


class Extra(BaseModel):
    image: str = ""
    title: str = ""
    description: str = ""
    url: str = ""


class Data(BaseModel):
    title: str = ""
    description: str = ""
    image: str = ""
    avatar: str = ""
    name: str = ""
    skill: str = ""
    location: str = ""
    media: Media = Media()
    about: str = ""
    headline: str = ""
    introduction: str = ""
    now: str = ""
    principles: List[str] = Field(default_factory=list)
    capabilities: List[Capability] = Field(default_factory=list)
    technologies: List[Technology] = []
    experience: List[Info] = []
    projects: List[Info] = []
    training: List[Info] = []
    #extras: List[Extra] = []


DATA_PATH = Path(__file__).resolve().parent.parent / "assets" / "data" / "data.json"

with DATA_PATH.open(encoding="utf-8") as file:
    json_data = json.load(file)

data = Data(**json_data)
