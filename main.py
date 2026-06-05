from fastapi import FastAPI
from pydantic import BaseModel
from subprocess import run

from pipeline.designer import design_system

from schemas.ui import generate_ui
from schemas.api import generate_api
from schemas.db import generate_db
from schemas.auth import generate_auth

from validator.validate import validate_all
from repair.repair import repair_result


app = FastAPI()


class PromptRequest(BaseModel):
    prompt: str


@app.get("/")
def home():

    return {
        "message": "Compiler Running"
    }


@app.post("/compile")
def compile(data: PromptRequest):

    intent = {
        "pages": [
            "dashboard"
        ],
        "features": [
            "payments"
        ]
    }

    architecture = design_system(intent)

    ui = generate_ui()

    api = generate_api()

    db = generate_db()

    auth = generate_auth()

    result = {

        "architecture": architecture,

        "ui": ui,

        "api": api,

        "db": db,

        "auth": auth
    }

    errors = validate_all(result)

    if errors:

        result = repair_result(
            result,
            errors
        )

        errors = validate_all(
            result
        )

    try:

        run(
            [
                "python",
                "runtime/generator.py"
            ],
            check=False
        )

        generated = True

    except Exception:

        generated = False

    return {

        "result": result,

        "validation_errors": errors,

        "generated": generated
    }