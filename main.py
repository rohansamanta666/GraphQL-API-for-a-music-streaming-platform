from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from strawberry.fastapi import GraphQLRouter
from datetime import datetime
from contextlib import asynccontextmanager
from schema import schema
from database import create_tables, SessionLocal, User, Artist, Album, Song, Playlist, PlayHistory


def create_sample_data():
    """Create sample data for testing"""
    db = SessionLocal()
    
    try:
        # Check if data already exists
        if db.query(Artist).first():
            return
        
        # Create artists
        artist1 = Artist(
            name="The Beatles",
            bio="British rock band",
            genre="Rock",
            image_url="https://example.com/beatles.jpg"
        )
        artist2 = Artist(
            name="Taylor Swift",
            bio="American singer-songwriter",
            genre="Pop",
            image_url="https://example.com/taylor.jpg"
        )
        
        db.add_all([artist1, artist2])
        db.flush()
        
        # Create albums
        album1 = Album(
            title="Abbey Road",
            release_date=datetime(1969, 9, 26),
            artist_id=artist1.id,
            cover_url="https://example.com/abbey_road.jpg"
        )
        album2 = Album(
            title="1989",
            release_date=datetime(2014, 10, 27),
            artist_id=artist2.id,
            cover_url="https://example.com/1989.jpg"
        )
        
        db.add_all([album1, album2])
        db.flush()
        
        # Create songs for album 1
        song1 = Song(
            title="Come Together",
            duration=259,
            track_number=1,
            album_id=album1.id,
            artist_id=artist1.id,
            play_count=150
        )
        song2 = Song(
            title="Something",
            duration=183,
            track_number=2,
            album_id=album1.id,
            artist_id=artist1.id,
            play_count=120
        )
        song3 = Song(
            title="Oh! Darling",
            duration=207,
            track_number=3,
            album_id=album1.id,
            artist_id=artist1.id,
            play_count=80
        )
        
        # Create songs for album 2
        song4 = Song(
            title="Shake It Off",
            duration=211,
            track_number=1,
            album_id=album2.id,
            artist_id=artist2.id,
            play_count=250
        )
        song5 = Song(
            title="Blank Space",
            duration=231,
            track_number=2,
            album_id=album2.id,
            artist_id=artist2.id,
            play_count=200
        )
        song6 = Song(
            title="Style",
            duration=219,
            track_number=3,
            album_id=album2.id,
            artist_id=artist2.id,
            play_count=180
        )
        
        db.add_all([song1, song2, song3, song4, song5, song6])
        db.flush()
        
        # Create users
        user1 = User(
            username="john_doe",
            email="john@example.com"
        )
        user2 = User(
            username="jane_smith",
            email="jane@example.com"
        )
        
        db.add_all([user1, user2])
        db.flush()
        
        # Create playlists
        playlist1 = Playlist(
            name="My Favorites",
            user_id=user1.id,
            is_public=False
        )
        playlist2 = Playlist(
            name="Chill Vibes",
            user_id=user1.id,
            is_public=True
        )
        playlist3 = Playlist(
            name="Workout Mix",
            user_id=user2.id,
            is_public=True
        )
        
        db.add_all([playlist1, playlist2, playlist3])
        db.flush()
        
        # Add songs to playlists
        playlist1.songs.extend([song1, song4, song5])
        playlist2.songs.extend([song2, song3, song6])
        playlist3.songs.extend([song4, song1])
        
        # Create play history
        history1 = PlayHistory(
            user_id=user1.id,
            song_id=song1.id,
            completion_percentage=100.0
        )
        history2 = PlayHistory(
            user_id=user1.id,
            song_id=song4.id,
            completion_percentage=85.5
        )
        history3 = PlayHistory(
            user_id=user2.id,
            song_id=song5.id,
            completion_percentage=100.0
        )
        
        db.add_all([history1, history2, history3])
        
        db.commit()
        print("Sample data created successfully!")
        
    except Exception as e:
        print(f"Error creating sample data: {e}")
        db.rollback()
    finally:
        db.close()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    create_tables()
    create_sample_data()
    yield
    # Shutdown (if needed)

app = FastAPI(title="Music Streaming GraphQL API", lifespan=lifespan)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# GraphQL endpoint with GraphiQL
graphql_app = GraphQLRouter(schema)
app.include_router(graphql_app, prefix="/graphql")


@app.get("/")
def read_root():
    return {
        "message": "Music Streaming GraphQL API",
        "graphql_endpoint": "/graphql",
        "docs": "Visit http://localhost:8000/graphql to access GraphiQL"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
