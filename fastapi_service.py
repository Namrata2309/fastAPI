# fastapi_service.py
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
import shutil
import os
import tempfile

app = FastAPI()


@app.post("/analyze-pdf/")
async def analyze_pdf(file: UploadFile = File(...)):
    # 1) Validate upload
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF allowed")
    
    # 2) Save to a temp file
    tmp_dir = tempfile.mkdtemp()
    tmp_path = os.path.join(tmp_dir, file.filename)
    with open(tmp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        # 3) Your PDF analysis logic here.
        #    For demonstration, we return page count.
        from PyPDF2 import PdfReader
        reader = PdfReader(tmp_path)
        page_count = len(reader.pages)

        # 4) Return structured JSON
        return JSONResponse({
            "patient_report": file.filename,
            "page_count": page_count,
            "notes": f"PDF has {page_count} pages. (Pretend this is AI output.)"
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        # 5) Cleanup
        try:
            os.remove(tmp_path)
            os.rmdir(tmp_dir)
        except:
            pass
