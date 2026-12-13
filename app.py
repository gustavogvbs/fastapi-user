
import uvicorn
from fastapi import FastAPI

app = FastAPI()

@app.get("/saudar/{name}")
async def saudar(name: str):
    return { "message": f"Olá {name}, tudo bem?" }


if __name__ == "__main__":
    uvicorn.run(
        "app:app",
        host="0.0.0.0",
        port=3001,
        reload=True
    )
