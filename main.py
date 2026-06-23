from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def about_me():
    # Open the separate HTML file, read its contents, and send it back!
    with open("index.html", "r") as file:
        return file.read()