from fastapi import APIRouter
from models.blog import BlogModel, UpdateBlogModel
from config.config import blogs_collection
from datetime import datetime
from serializers.blog import DecodeBlog, DecodeBlogs  
from bson import ObjectId  

blog_root = APIRouter()

# post endpoint
@blog_root.post("/new/blogs")
def Newblog(doc: BlogModel):
    doc = dict(doc)
    current_time = datetime.now()
    doc["date"] = str(current_time)

    res = blogs_collection.insert_one(doc)

    doc_id = res.inserted_id
    return {
        "status": "ok",
        "message": "Blog created successfully",
        "id": str(doc_id)
    }
    

#getting all blogs
@blog_root.get("/all/blogs")
def AllBlogs():
    res = blogs_collection.find()
    decoded_blogs = DecodeBlogs(res)

    return {
        "status": "ok",
        "data": decoded_blogs
    }  

#getting single blog
@blog_root.get("/blog/{_id}")
def singleBlog(id: str):
    res = blogs_collection.find_one({"_id": ObjectId(id)})
    decoded_blog = DecodeBlog(res)

    return{
        "status": "ok",
        "data": decoded_blog
    }

#update 
@blog_root.patch("/update/{_id}")
def UpdateBlog(_id: str , doc:UpdateBlogModel):
    req = dict(doc.model_dump(exclude_unset=True))
    req["updated_time"] = str(datetime.now())
    blogs_collection.find_one_and_update(
        {"_id": ObjectId(_id)},
        {"$set": req}
    )
    
    return {
        "status": "ok",
        "message": "Blog updated successfully"
    }

@blog_root.delete("/blog/{_id}")
def deleteBlog(_id: str):
    blogs_collection.find_one_and_delete({"_id": ObjectId(_id)})

    return {
        "status": "ok",
        "meassage":"Blog deleted Successfully"
    }