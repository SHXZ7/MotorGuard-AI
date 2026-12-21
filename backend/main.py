from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import router

import utils.transport
import utils.session
app = FastAPI(title="Motor Sensor API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)