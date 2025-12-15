from fastapi import FastAPI



from app.api.routers import router

app = FastAPI(title = "GreenService")
app.include_router(router)





