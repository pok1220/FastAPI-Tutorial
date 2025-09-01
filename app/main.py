from typing import Union,List
from fastapi import Depends, FastAPI, HTTPException, Request
from sqlalchemy.orm import   Session
from .database import engine,Base,get_db
from .schemas import ItemCreate, ItemResponse
from .models import ItemDB 
import uvicorn
#doc ดูผ่าน sql alchemy

 
Base.metadata.create_all(bind=engine) #orm bind กับ db
  
app= FastAPI()

@app.get("/")
def hello_world():
    return {"message":"hello world"}

 
# @app.get("/items/{itemid}")
# def read_items(itemid:int,q: Union[str,None]=None): #if not have be None 
#     return {"item_id":itemid,"q":q}
@app.get("/items/{itemid}",response_model=ItemResponse)
def read_item(itemid:int,db:Session=Depends(get_db)): #if not have be None 
    db_items= db.query(ItemDB).filter(ItemDB.id==itemid).first()
    if db_items is None:
        raise HTTPException(status_code=404,detail="Item not found")
    return db_items

@app.get("/items",response_model=List[ItemResponse])
def read_items(db:Session=Depends(get_db)): #if not have be None 
    db_items= db.query(ItemDB).all()
    return db_items

# @app.post("/items")
# async def create_item(request:Request):
#    body = await request.json() #แปลงเป็น dictionary
#    print(body["name"])
#    return {"request body":body}

@app.post("/items")
async def create_item(item: ItemCreate, db:Session=Depends(get_db)): #มันใส่ item มาให้ใช้้ได้เลย ผ่าน body mapping field มาให้เลย
   db_items = ItemDB(**item.model_dump()) #ไปสู่ dict ให้ตามหน้าตา DB เลย
   db.add(db_items)
   db.commit()
   db.refresh(db_items)
   return {"request body":item}

# @app.put("/items/{itemid}")
# def update_items(itemid:int,item: ItemBase):  
#     return {"item_id":itemid,"request body":item}
@app.put("/items/{itemid}",response_model=ItemResponse)
def update_items(itemid:int,itemUpdate:ItemCreate,db:Session=Depends(get_db)):  
    db_items= db.query(ItemDB).filter(ItemDB.id==itemid).first() #get มาก่อน
    if db_items is None:
        raise HTTPException(status_code=404,detail="Item not found")
    for key,value in itemUpdate.model_dump().items():
        setattr(db_items,key,value) #update ตาม field ที่แจ้งมา
    db.commit()
    db.refresh(db_items)
    return  db_items

# @app.delete("/items/{itemid}")
# def update_items(itemid:int ): 
#     return {"item_id":itemid }
@app.delete("/items/{itemid}")
def update_items(itemid:int,db: Session=Depends(get_db)): 
    db_items= db.query(ItemDB).filter(ItemDB.id==itemid).first() #get มาก่อน
    if db_items is None:
        raise HTTPException(status_code=404,detail="Item not found")
    db.delete(db_items)
    db.commit()
    return {"message":"Item deleted","item_id":itemid }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)