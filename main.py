from fastapi import FastAPI


app = FastAPI(title="Hello API")


@app.get("/")
async def hello() -> dict[str, str]:
    """Return a simple greeting."""
    return {"message": "Hello"}
