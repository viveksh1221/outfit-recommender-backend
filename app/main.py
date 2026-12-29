from fastapi import FastAPI
app=FastAPI(
    title="Outfit Recommender Backend",
    version="1.0.0"

)
@app.get("/health")
async def check_health():
    return{
        "status":"healthy"
    }