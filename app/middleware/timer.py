import time
from fastapi import Request

async def timing_middleware(request: Request, call_next): # Call next calls the next function just like the next function in JS
    start = time.perf_counter() # High resolution counter to mesure the elapse time 
    response = await call_next(request)
    response.headers["X-Process-Time"] = f"{time.perf_counter() - start: .4f}s"
    return response
