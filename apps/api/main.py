from fastapi import FastAPI
from apps.worker.worker import clean_inbox_task

app = FastAPI()


@app.post("/clean-inbox")
def clean_inbox():
    clean_inbox_task.delay()
    return {"status": "started"}