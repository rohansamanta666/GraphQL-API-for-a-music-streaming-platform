from typing import Optional, List
from datetime import datetime
import strawberry
from database import SessionLocal, User, Artist, Album, Song, Playlist, PlayHistory, playlist_songs_association


# GraphQL Types
@strawberry.type
class ArtistType:
    id: int
    name: str
    bio: Optional[str]
    genre: Optional[str]
    image_url: Optional[str]
    
    @strawberry.field
    def albums(self) -> List["AlbumType"]:
        db = SessionLocal()
        try:
            artist = db.query(Artist).filter(Artist.id == self.id).first()
            return [AlbumType.from_db(album) for album in artist.albums]
        finally:
            db.close()
    
    @strawberry.field
    def songs(self) -> List["SongType"]:
        db = SessionLocal()
        try:
            artist = db.query(Artist).filter(Artist.id == self.id).first()
            return [SongType.from_db(song) for song in artist.songs]
        finally:
            db.close()
    
    @classmethod
    def from_db(cls, artist: Artist):
        return cls(
            id=artist.id,
            name=artist.name,
            bio=artist.bio,
            genre=artist.genre,
            image_url=artist.image_url
        )


@strawberry.type
class SongType:
    id: int
    title: str
    duration: Optional[int]
    track_number: Optional[int]
    album_id: Optional[int]
    artist_id: Optional[int]
    play_count: int
    
    @strawberry.field
    def album(self) -> Optional["AlbumType"]:
        if not self.album_id:
            return None
        db = SessionLocal()
        try:
            album = db.query(Album).filter(Album.id == self.album_id).first()
            return AlbumType.from_db(album) if album else None
        finally:
            db.close()
    
    @strawberry.field
    def artist(self) -> Optional[ArtistType]:
        if not self.artist_id:
            return None
        db = SessionLocal()
        try:
            artist = db.query(Artist).filter(Artist.id == self.artist_id).first()
            return ArtistType.from_db(artist) if artist else None
        finally:
            db.close()
    
    @classmethod
    def from_db(cls, song: Song):
        return cls(
            id=song.id,
            title=song.title,
            duration=song.duration,
            track_number=song.track_number,
            album_id=song.album_id,
            artist_id=song.artist_id,
            play_count=song.play_count
        )


@strawberry.type
class AlbumType:
    id: int
    title: str
    release_date: Optional[str]
    artist_id: int
    cover_url: Optional[str]
    
    @strawberry.field
    def artist(self) -> ArtistType:
        db = SessionLocal()
        try:
            album = db.query(Album).filter(Album.id == self.id).first()
            return ArtistType.from_db(album.artist)
        finally:
            db.close()
    
    @strawberry.field
    def songs(self) -> List[SongType]:
        db = SessionLocal()
        try:
            album = db.query(Album).filter(Album.id == self.id).first()
            return [SongType.from_db(song) for song in sorted(album.songs, key=lambda s: s.track_number or 0)]
        finally:
            db.close()
    
    @classmethod
    def from_db(cls, album: Album):
        return cls(
            id=album.id,
            title=album.title,
            release_date=album.release_date.isoformat() if album.release_date else None,
            artist_id=album.artist_id,
            cover_url=album.cover_url
        )


@strawberry.type
class PlayHistoryType:
    id: int
    user_id: int
    song_id: int
    played_at: str
    completion_percentage: float
    
    @strawberry.field
    def song(self) -> SongType:
        db = SessionLocal()
        try:
            song = db.query(Song).filter(Song.id == self.song_id).first()
            return SongType.from_db(song)
        finally:
            db.close()
    
    @classmethod
    def from_db(cls, history: PlayHistory):
        return cls(
            id=history.id,
            user_id=history.user_id,
            song_id=history.song_id,
            played_at=history.played_at.isoformat(),
            completion_percentage=history.completion_percentage
        )


@strawberry.type
class PlaylistType:
    id: int
    name: str
    user_id: int
    created_at: str
    is_public: bool
    
    @strawberry.field
    def songs(self) -> List[SongType]:
        db = SessionLocal()
        try:
            playlist = db.query(Playlist).filter(Playlist.id == self.id).first()
            return [SongType.from_db(song) for song in playlist.songs]
        finally:
            db.close()
    
    @classmethod
    def from_db(cls, playlist: Playlist):
        return cls(
            id=playlist.id,
            name=playlist.name,
            user_id=playlist.user_id,
            created_at=playlist.created_at.isoformat(),
            is_public=playlist.is_public
        )


@strawberry.type
class UserType:
    id: int
    username: str
    email: str
    
    @strawberry.field
    def playlists(self) -> List[PlaylistType]:
        db = SessionLocal()
        try:
            user = db.query(User).filter(User.id == self.id).first()
            return [PlaylistType.from_db(playlist) for playlist in user.playlists]
        finally:
            db.close()
    
    @strawberry.field
    def play_history(self) -> List[PlayHistoryType]:
        db = SessionLocal()
        try:
            user = db.query(User).filter(User.id == self.id).first()
            return [PlayHistoryType.from_db(history) for history in user.play_history]
        finally:
            db.close()
    
    @classmethod
    def from_db(cls, user: User):
        return cls(
            id=user.id,
            username=user.username,
            email=user.email
        )


# Input types for mutations
@strawberry.input
class CreatePlaylistInput:
    name: str
    user_id: int
    is_public: bool = False


@strawberry.input
class AddSongToPlaylistInput:
    playlist_id: int
    song_id: int


@strawberry.input
class RemoveSongFromPlaylistInput:
    playlist_id: int
    song_id: int


@strawberry.input
class RecordPlayInput:
    user_id: int
    song_id: int
    completion_percentage: float = 100.0


@strawberry.input
class CreateArtistInput:
    name: str
    bio: Optional[str] = None
    genre: Optional[str] = None
    image_url: Optional[str] = None


# Mutation response types
@strawberry.type
class CreatePlaylistPayload:
    playlist: PlaylistType


@strawberry.type
class AddSongToPlaylistPayload:
    playlist: PlaylistType


@strawberry.type
class RemoveSongFromPlaylistPayload:
    playlist: PlaylistType


@strawberry.type
class RecordPlayPayload:
    history: PlayHistoryType


@strawberry.type
class CreateArtistPayload:
    artist: ArtistType


# Query type
@strawberry.type
class Query:
    @strawberry.field
    def album(self, id: int) -> Optional[AlbumType]:
        db = SessionLocal()
        try:
            album = db.query(Album).filter(Album.id == id).first()
            return AlbumType.from_db(album) if album else None
        finally:
            db.close()
    
    @strawberry.field
    def user(self, id: int) -> Optional[UserType]:
        db = SessionLocal()
        try:
            user = db.query(User).filter(User.id == id).first()
            return UserType.from_db(user) if user else None
        finally:
            db.close()
    
    @strawberry.field
    def song(self, id: int) -> Optional[SongType]:
        db = SessionLocal()
        try:
            song = db.query(Song).filter(Song.id == id).first()
            return SongType.from_db(song) if song else None
        finally:
            db.close()
    
    @strawberry.field
    def artist(self, id: int) -> Optional[ArtistType]:
        db = SessionLocal()
        try:
            artist = db.query(Artist).filter(Artist.id == id).first()
            return ArtistType.from_db(artist) if artist else None
        finally:
            db.close()
    
    @strawberry.field
    def popular_songs(self, limit: int = 10) -> List[SongType]:
        db = SessionLocal()
        try:
            songs = db.query(Song).order_by(Song.play_count.desc()).limit(limit).all()
            return [SongType.from_db(song) for song in songs]
        finally:
            db.close()
    
    @strawberry.field
    def playlist(self, id: int) -> Optional[PlaylistType]:
        db = SessionLocal()
        try:
            playlist = db.query(Playlist).filter(Playlist.id == id).first()
            return PlaylistType.from_db(playlist) if playlist else None
        finally:
            db.close()
    
    @strawberry.field
    def public_playlists(self) -> List[PlaylistType]:
        db = SessionLocal()
        try:
            playlists = db.query(Playlist).filter(Playlist.is_public == True).all()
            return [PlaylistType.from_db(p) for p in playlists]
        finally:
            db.close()


# Mutation type
@strawberry.type
class Mutation:
    @strawberry.mutation
    def create_artist(self, input: CreateArtistInput) -> CreateArtistPayload:
        db = SessionLocal()
        try:
            artist = Artist(
                name=input.name,
                bio=input.bio,
                genre=input.genre,
                image_url=input.image_url
            )
            db.add(artist)
            db.commit()
            db.refresh(artist)
            return CreateArtistPayload(artist=ArtistType.from_db(artist))
        finally:
            db.close()

    @strawberry.mutation
    def create_playlist(self, input: CreatePlaylistInput) -> CreatePlaylistPayload:
        db = SessionLocal()
        try:
            playlist = Playlist(
                name=input.name,
                user_id=input.user_id,
                is_public=input.is_public
            )
            db.add(playlist)
            db.commit()
            db.refresh(playlist)
            return CreatePlaylistPayload(playlist=PlaylistType.from_db(playlist))
        finally:
            db.close()
    
    @strawberry.mutation
    def add_song_to_playlist(self, input: AddSongToPlaylistInput) -> AddSongToPlaylistPayload:
        db = SessionLocal()
        try:
            playlist = db.query(Playlist).filter(Playlist.id == input.playlist_id).first()
            song = db.query(Song).filter(Song.id == input.song_id).first()
            
            if playlist and song:
                if song not in playlist.songs:
                    playlist.songs.append(song)
                db.commit()
            
            return AddSongToPlaylistPayload(playlist=PlaylistType.from_db(playlist))
        finally:
            db.close()
    
    @strawberry.mutation
    def remove_song_from_playlist(self, input: RemoveSongFromPlaylistInput) -> RemoveSongFromPlaylistPayload:
        db = SessionLocal()
        try:
            playlist = db.query(Playlist).filter(Playlist.id == input.playlist_id).first()
            song = db.query(Song).filter(Song.id == input.song_id).first()
            
            if playlist and song:
                if song in playlist.songs:
                    playlist.songs.remove(song)
                db.commit()
            
            return RemoveSongFromPlaylistPayload(playlist=PlaylistType.from_db(playlist))
        finally:
            db.close()
    
    @strawberry.mutation
    def record_play(self, input: RecordPlayInput) -> RecordPlayPayload:
        db = SessionLocal()
        try:
            # Increment play count
            song = db.query(Song).filter(Song.id == input.song_id).first()
            if song:
                song.play_count += 1
            
            # Record play history
            history = PlayHistory(
                user_id=input.user_id,
                song_id=input.song_id,
                completion_percentage=input.completion_percentage
            )
            db.add(history)
            db.commit()
            db.refresh(history)
            
            return RecordPlayPayload(history=PlayHistoryType.from_db(history))
        finally:
            db.close()


# Create GraphQL schema
schema = strawberry.Schema(query=Query, mutation=Mutation)
