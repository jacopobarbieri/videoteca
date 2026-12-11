# --- LISTA COMPLETA ---
curl http://localhost:8888/media

# --- FILTRI ---
curl "http://localhost:8888/media?category=film"
curl "http://localhost:8888/media?genre=fantasy"
curl "http://localhost:8888/media?min_rating=8"
curl "http://localhost:8888/media?category=serie&genre=crime&min_rating=8"

# --- GET DI UN SINGOLO DOCUMENTO ---

curl http://localhost:8888/media/{id}

# --- CREAZIONE (POST) ---

curl -X POST http://localhost:8888/media \
     -H "Content-Type: application/json" \
     -d '{"title":"Nuovo titolo","category":"film","genre":"thriller","rating":9}'

# --- AGGIORNAMENTO (PUT) ---
curl -X PUT http://localhost:8888/media/69298c9c355f4d2578af015f \
     -H "Content-Type: application/json" \
     -d '{"title":"Nuovo titolo","category":"film","genre":"animazione","rating":8}'

# --- ELIMINAZIONE (DELETE) ---
curl -X DELETE http://localhost:8888/media/{id}

