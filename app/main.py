import os

from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI(
    title="FastAPI DevOps Pipeline Demo",
    version=os.getenv("APP_VERSION", "1.0.0"),
)

Instrumentator().instrument(app).expose(app)

@app.get("/")
def read_root():
    return {
        "message": "FastAPI DevOps Pipeline is running!",
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "environment": os.getenv("ENVIRONMENT", "development"),
    }


@app.get("/health")
def health_check():
    """
    Endpoint สำหรับให้ Docker Healthcheck และ CI/CD ตรวจสอบสถานะแอป
    ในอนาคตหากต่อ Database ก็จะมาเช็กการเชื่อมต่อ DB ที่ตรงนี้
    """
    return {"status": "healthy"}