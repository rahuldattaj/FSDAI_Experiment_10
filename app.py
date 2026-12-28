from flask import Flask
app=Flask(__name__)
@app.get("/")
def home(): return "FSDAI CI/CD demo is running"
