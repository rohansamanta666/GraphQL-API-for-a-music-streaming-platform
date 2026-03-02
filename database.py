from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Boolean, Table, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, sessionmaker
from datetime import datetime

Base = declarative_base()

# Junction table for many-to-many relationship between Playlists and Songs
playlist_songs_association = Table(
    'playlist_songs',
    Base.metadata,
    Column('playlist_id', Integer, ForeignKey('playlist.id'), primary_key=True),
    Column('song_id', Integer, ForeignKey('song.id'), primary_key=True),
    Column('added_at', DateTime, default=datetime.utcnow)
)


class User(Base):
    __tablename__ = 'user'
    
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    
    playlists = relationship('Playlist', back_populates='user')
    play_history = relationship('PlayHistory', back_populates='user')


class Artist(Base):
    __tablename__ = 'artist'
    
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    bio = Column(String)
    genre = Column(String)
    image_url = Column(String)
    
    albums = relationship('Album', back_populates='artist')
    songs = relationship('Song', back_populates='artist')


class Album(Base):
    __tablename__ = 'album'
    
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    release_date = Column(DateTime)
    artist_id = Column(Integer, ForeignKey('artist.id'), nullable=False)
    cover_url = Column(String)
    
    artist = relationship('Artist', back_populates='albums')
    songs = relationship('Song', back_populates='album')


class Song(Base):
    __tablename__ = 'song'
    
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    duration = Column(Integer)  # in seconds
    track_number = Column(Integer)
    album_id = Column(Integer, ForeignKey('album.id'))
    artist_id = Column(Integer, ForeignKey('artist.id'))
    play_count = Column(Integer, default=0)
    
    album = relationship('Album', back_populates='songs')
    artist = relationship('Artist', back_populates='songs')
    play_history = relationship('PlayHistory', back_populates='song')
    playlists = relationship('Playlist', secondary=playlist_songs_association)


class Playlist(Base):
    __tablename__ = 'playlist'
    
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    user_id = Column(Integer, ForeignKey('user.id'))
    created_at = Column(DateTime, default=datetime.utcnow)
    is_public = Column(Boolean, default=False)
    
    user = relationship('User', back_populates='playlists')
    songs = relationship('Song', secondary=playlist_songs_association, overlaps="playlists")


class PlayHistory(Base):
    __tablename__ = 'play_history'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('user.id'))
    song_id = Column(Integer, ForeignKey('song.id'))
    played_at = Column(DateTime, default=datetime.utcnow)
    completion_percentage = Column(Float, default=0.0)
    
    user = relationship('User', back_populates='play_history')
    song = relationship('Song', back_populates='play_history')


# Database setup
DATABASE_URL = "sqlite:///./music_streaming.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def create_tables():
    Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
