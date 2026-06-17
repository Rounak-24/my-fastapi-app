from fastapi import FastAPI
import uvicorn

port = 3000
app = FastAPI()

@app.get("/")
def health_check_handler():
    return {
        "status":"ok",
        "code":200,
        "message": f"server is up and running on port: {port}"
    }

def main():
    uvicorn.run(
        app = app,
        host = "0.0.0.0",
        port = port
    )

if __name__ == "__main__":
    main()