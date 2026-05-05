from pydantic import BaseModel

class PostSchema(BaseModel):
    id: int
    post_by: str
    post_dt: str
    post_details: str