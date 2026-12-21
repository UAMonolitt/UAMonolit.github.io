from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pathlib import Path

web_path = Path(__file__).parent / "web"

app = FastAPI()

@app.get("/api/test")
async def test_hello():
    return {"msg": "Hello world!"}

app.mount(path="/", app=StaticFiles(directory=web_path, html=True, check_dir=True), name="main_page")