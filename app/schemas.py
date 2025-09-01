from pydantic import BaseModel
#step3

# class Item(BaseModel): #รับ BaseModel มาแบบ extends super class
#     name:str
#     description:str
#     price: float

#interface
class ItemBase(BaseModel):
    name: str
    description: str
    price: float
#request
class ItemCreate(ItemBase):
    pass
#response
class ItemResponse(ItemBase):
    id: int
    class Config:
        from_attributes = True
