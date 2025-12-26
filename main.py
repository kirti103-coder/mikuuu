from fastapi import FastAPI
from tasks.router import router as task_router

app = FastAPI(title="Task Management API")

# include routes
app.include_router(task_router)

@app.get("/health")
def health_check():
    return {"status": "OK"}
