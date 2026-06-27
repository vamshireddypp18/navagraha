from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import player, game, oracle

app = FastAPI(title="Navagraha API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(player.router, prefix="/api/player", tags=["player"])
app.include_router(game.router,   prefix="/api/game",   tags=["game"])
app.include_router(oracle.router, prefix="/api/oracle", tags=["oracle"])

@app.get("/")
def root():
    return {"message": "Navagraha API — your journey is written in the stars"}

@app.get("/health")
def health():
    return {"status": "alive"}
