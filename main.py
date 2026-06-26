import numpy
import torch
import transformers
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {
        "msg": "py-ml-heavy",
        "numpy": numpy.__version__,
        "torch": torch.__version__,
        "transformers": transformers.__version__,
    }
