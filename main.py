from fastapi import FastAPI, HTTPException
from typing import Optional, List, Dict
from pydantic import BaseModel


app = FastAPI()


class User(BaseModel):
    id: int
    name: str
    age: int


class Post(BaseModel):
    id:int
    title:str
    body:str
    author: User 

users = [
    {"id":1, "name": "Ali", "age":24},
    {"id":2, "name": "Abu", "age":33}, 
    {"id":3, "name": "Alik", "age":14},
]
posts = [
    {"id":1, "title": "news1", "body":"Text1", "author":users[1]},
    {"id":2, "title": "news2", "body":"Text2", "author":users[0]},
    {"id":3, "title": "news3", "body":"Text3", "author":users[2]},
]


# @app.get("/items")
# async def items() -> List[Post]:
#     post_objects = []
#     for post in posts:
#         post_objects.append(Post(id=post['id'], title=post['title'], body=post['body']))
#     return post_objects   


@app.get("/items")
async def items() -> List[Post]:
    return [Post(**post) for post in posts]
         

# @app.get("/items")
# async def items() -> list:
#     return posts


@app.get("/items/{id}")
async def items(id: int) -> Post :
    for post in posts:
        if post['id'] == id:
            return Post(**post)  
    raise HTTPException(status_code=404, detail="Post not found")


@app.get("/search")
async def search(post_id: Optional[int] = None) -> Dict[str, Optional[Post]]:
    if post_id:
        for post in posts:
            if post['id'] == post_id:
                return {"data": Post(**post) } 
        raise HTTPException(status_code=404, detail="Post not found")
    else:
        return {"data": None}