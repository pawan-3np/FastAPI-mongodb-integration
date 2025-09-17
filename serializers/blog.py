

def DecodeBlog(doc)-> dict:
    return {
        "_id": str(doc["_id"]),
        "title": doc["title"],  
        "sub_title": doc["sub_title"],
        "content": doc["content"],
        "author": doc["author"],
        "tags": doc["tags"],
        "date": doc["date"]
    }
#all blogs
def DecodeBlogs(docs) -> list:
    return [DecodeBlog(blog) for blog in docs]




