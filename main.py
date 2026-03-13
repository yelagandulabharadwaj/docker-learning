from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def root():
    return {"hello captioan hold on for lighht in the darkness"}