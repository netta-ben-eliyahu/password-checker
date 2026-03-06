from pydantic import BaseModel
from fastapi import FastAPI, Response


from checker import check_strength


app = FastAPI()


class PasswordRequest(BaseModel):
    password: str

@app.post("/check")
def check_password(request: PasswordRequest, response: Response):
    result = check_strength(request.password)
    if len(result["suggestions"]) !=0:
        response.status_code=400
    return  result
