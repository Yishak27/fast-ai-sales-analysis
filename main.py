import utils.transport
import utils.session
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os
from services.excel_service import process_excel
from services.ai_service import analyze_data

app = FastAPI(title="Excel AI Processing API", description="Upload Excel files and process them with AI")
port = os.getenv("PORT", 8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Welcome to the Excel AI Processing API."}

@app.post("/process")
async def process_excel_endpoint(file: UploadFile = File(...), prompt: str = "Analyze this data and provide insights."):
    print("uploaded file is, ", file)
    if not file.filename.endswith(('.xlsx', '.xls')):
        raise HTTPException(status_code=400, detail="Invalid file format. Please upload an Excel file.")
    temp_file_path = f"temp_{file.filename}"
    try:
        with open(temp_file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        data_summary = process_excel(temp_file_path)
        ai_response = analyze_data(data_summary, prompt)
        return {
            "filename": file.filename,
            "data_summary_preview": data_summary[:500] + "..." if len(data_summary) > 500 else data_summary,
            "ai_analysis": ai_response
        }        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
