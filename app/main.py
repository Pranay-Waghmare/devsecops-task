from fastapi import FastAPI, Depends, Request
from app.auth import verify_token

from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from prometheus_fastapi_instrumentator import Instrumentator
app = FastAPI()
Instrumentator().instrument(app).expose(app)
limiter = Limiter(key_func=get_remote_address)

app.state.limiter = limiter

app.add_middleware(SlowAPIMiddleware)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/data")
@limiter.limit("10/minute")
def create_data(request: Request, auth=Depends(verify_token)):
    return {"id": 1}

@app.get("/data/{id}")
def get_data(id: int, auth=Depends(verify_token)):
    return {"id": id}





















