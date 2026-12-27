from pydantic import BaseModel,Field,field_validator
class RegisterIn(BaseModel):
    name:str=Field(min_length=1,max_length=120)
    plot_number:str=Field(min_length=1,max_length=80)
    password:str=Field(min_length=8,max_length=72)
    language:str="en"
    @field_validator("password")
    @classmethod
    def bcrypt_length(cls,value):
        if len(value.encode("utf-8"))>72: raise ValueError("Password must be at most 72 UTF-8 bytes")
        return value
class LoginIn(BaseModel):
    plot_number:str=Field(min_length=1,max_length=80)
    password:str=Field(min_length=1,max_length=72)
