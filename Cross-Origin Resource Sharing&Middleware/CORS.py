from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import time

app = FastAPI()

origins = [
    "http://localhost.tiangolo.com",
    "https://localhost.tiangolo.com",
    "http://localhost",
    "http://localhost:8080",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
)

@app.middleware("http")
async def traffic_monitor(request: Request, call_next):
    start = time.perf_counter()
    # 2. Capture Request Info (Method, Path, User-Agent)
    method = request.method
    path = request.url.path
    user_agent = request.headers.get("user-agent", "Unknown Device")

    response = await call_next(request)

    process_time = time.perf_counter() - start
    
    print(f"--- LOG: {method}{path}")
    print(f'Device: {user_agent}')

    if process_time > 0.01:
        print(f"⚠️ SLOW PROCESS TIME: {process_time:.4f}s")
    else:
        print(f"✅ Fast Response: {process_time:.4f}s")
    return response
    # Middleware and CORS origins