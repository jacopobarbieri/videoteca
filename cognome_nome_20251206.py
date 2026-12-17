import asyncio
import tornado.web
import tornado.escape
import json
from bson import ObjectId
from pymongo import AsyncMongoClient

client = AsyncMongoClient("mongodb://localhost:27017")
db = client["media_db"]
media_collection = db["media"]

class BaseHandler(tornado.web.RequestHandler):
    async def get(self):
        filtro = {}
        title = self.get_query_argument("title", None)
        category = self.get_query_argument("category", None)
        genre = self.get_query_argument("genre", None)
        min_rating=self.get_query_argument("min_rating",None)
        if title:
            filtro["title"] = {"$regex": title, "$options": "i"}
        if category and category in ["film", "serie"]:
            filtro["category"] = category
        if genre:
            filtro["genre"] = {"$regex": genre, "$options": "i"}
        if min_rating:
            filtro["rating"]={"$gte":int(min_rating)}
        films = await media_collection.find(filtro).to_list()
        for film in films:
            film["_id"] = str(film["_id"])
        print(films)
        self.write({"films": films})
    

    async def post(self):
        dati = json.loads(self.request.body)

        if "title" not in dati or "category" not in dati or "genre" not in dati or "rating" not in dati:
            self.set_status(400)
            self.write({"error": "servono title, category, genre e rating"})
            return
        if dati["category"] not in ["film", "serie"]:
            self.set_status(400)
            self.write({"error": "Categoria diversa da ‘film’ o ‘serie’"})
            return
        if not isinstance(dati["rating"], int):
            self.set_status(400)
            self.write({"error": "Rating deve essere un numero intero"})
            return
        if dati["rating"] < 1 or dati["rating"] > 10:
            self.set_status(400)
            self.write({"error": "Rating deve essere compreso tra 1 e 10"})
            return

        risultato = await media_collection.insert_one(dati)
        dati["_id"] = str(risultato.inserted_id)

        self.set_status(201)
        self.set_header("Location", "/media/" + dati["_id"])
        self.write(dati)

    
class MediaHandler(tornado.web.RequestHandler):
    async def get(self,id):
        if not ObjectId.is_valid(id):
            self.set_status(404)
            self.write({"error": "Categoria diversa da ‘film’ o ‘serie’"})
            return
        film = await media_collection.find_one({"_id": ObjectId(id)})
        if film is None:
            self.set_status(404)
            self.write({"error": "Media non trovata"})
            return

        film["_id"] = id
        self.write(film)
            
    async def put(self,id):
        dati = json.loads(self.request.body)

        if "title" not in dati or "category" not in dati or "genre" not in dati or "rating" not in dati:
            self.set_status(400)
            self.write({"error": "servono title, category, genre e rating"})
            return

        if dati["category"] not in ["film", "serie"]:
            self.set_status(400)
            self.write({"error": "Categoria diversa da ‘film’ o ‘serie’"})
            return
        if not isinstance(dati["rating"], int):
            self.set_status(400)
            self.write({"error": "Rating deve essere un numero intero"})
            return
        if dati["rating"] < 1 or dati["rating"] > 10:
            self.set_status(400)
            self.write({"error": "Rating deve essere compreso tra 1 e 10"})
            return
        if not ObjectId.is_valid(id):
            self.set_status(404)
            self.write({"error": "media non trovata"})
            return

        # replace_one sostituisce l'intero documento (i campi non inviati spariscono)
        risultato = await media_collection.replace_one({"_id": ObjectId(id)}, dati)
        if risultato.matched_count == 0:
            self.set_status(404)
            self.write({"error": "media non trovata"})
            return

        dati["_id"] = id
        self.write(dati)
    
    async def delete(self,id):
        if not ObjectId.is_valid(id):
            self.set_status(404)
            self.write({"error": "media non trovata"})
            return

        risultato = await media_collection.delete_one({"_id": ObjectId(id)})
        if risultato.deleted_count == 0:
            self.set_status(404)
            self.write({"error": "media non trovata"})
            return

        self.set_status(204)
        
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
