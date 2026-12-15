import asyncio
import tornado.web
import tornado.escape
import json
from bson import ObjectId
from pymongo import AsyncMongoClient

client = AsyncMongoClient("mongodb://localhost:27017")
db = client["media_db"]
media_collection = db["media"]

class MediaHandler(tornado.web.RequestHandler):

    async def get(self):
        pass
    async def post(self):
        pass

    
class BaseHandler(tornado.web.RequestHandler):
    async def get(self):
            filtro = {}
            title = self.get_query_argument("title", None)
            category = self.get_query_argument("category", None)
            genre = self.get_query_argument("genre", None)
            min_rating=self.get_query_argument("min_rating",None)
            if title:
                filtro["title"] = title
            if category and category=="film" or category=="serie":
                filtro["category"] = category
            if genre:
                filtro["genre"] = genre
            if min_rating:
                filtro["rating"]={"$gte":int(min_rating)}
            films = await media_collection.find(filtro).to_list()
            for film in films:
                film["_id"] = str(film["_id"])
            print(films)
            self.write({"films": films})
            
    async def put(self):
            pass
    
    async def delete(self):
            pass
def make_app():
    return tornado.web.Application([
        (r"/media", BaseHandler),
        (r"/media/([0-9a-fA-F]{24})", MediaHandler)
    ])


async def main():
    app = make_app()
    app.listen(8888)
    print("Server avviato su http://localhost:8888/media")
    await asyncio.Event().wait()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nServer arrestato.")
    except Exception as e:
        print(f"Errore critico: {e}")
