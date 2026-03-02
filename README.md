# Music Streaming GraphQL Application

A simple GraphQL API for a music streaming platform built with Python, Strawberry GraphQL, and FastAPI.

## Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Server
```bash
python main.py
```

The server will start at `http://localhost:8000`

### 3. Access GraphiQL
Open your browser and navigate to:
```
http://localhost:8000/graphql
```

You'll see the GraphiQL interface where you can test queries and mutations.

---

## Example Queries

### Get Album with Songs
```graphql
query {
  album(id: 1) {
    title
    releaseDate
    artist { name }
    songs {
      title
      trackNumber
      duration
    }
  }
}
```

### Get User's Playlists
```graphql
query {
  user(id: 1) {
    username
    playlists {
      name
      songs { title artist { name } }
    }
    playHistory {
      song { title }
      playedAt
    }
  }
}
```

### Get Popular Songs
```graphql
query {
  popularSongs(limit: 10) {
    title
    artist { name }
    playCount
  }
}
```

### Get Playlist Details
```graphql
query {
  playlist(id: 1) {
    name
    isPublic
    songs {
      title
      duration
      artist { name }
    }
  }
}
```

### Get Artist with All Albums and Songs
```graphql
query {
  artist(id: 1) {
    name
    bio
    genre
    albums {
      title
      releaseDate
    }
    songs {
      title
      playCount
    }
  }
}
```

---

## Example Mutations

### Create a Playlist
```graphql
mutation {
  createPlaylist(input: {
    name: "My Favorites"
    userId: 1
    isPublic: false
  }) {
    playlist {
      id
      name
      createdAt
    }
  }
}
```

### Add Song to Playlist
```graphql
mutation {
  addSongToPlaylist(input: {
    playlistId: 1
    songId: 1
  }) {
    playlist {
      name
      songs { 
        title 
        artist { name }
      }
    }
  }
}
```

### Remove Song from Playlist
```graphql
mutation {
  removeSongFromPlaylist(input: {
    playlistId: 1
    songId: 1
  }) {
    playlist {
      name
      songs { title }
    }
  }
}
```

### Record a Play/Listen
```graphql
mutation {
  recordPlay(input: {
    userId: 1
    songId: 1
    completionPercentage: 100.0
  }) {
    history {
      id
      playedAt
      completionPercentage
    }
  }
}
```

---

## Database Models

- **User**: username, email
- **Artist**: name, bio, genre, image_url
- **Album**: title, release_date, artist_id, cover_url
- **Song**: title, duration (seconds), track_number, album_id, artist_id, play_count
- **Playlist**: name, user_id, created_at, is_public
- **PlaylistSong**: junction table for many-to-many relationship
- **PlayHistory**: user_id, song_id, played_at, completion_percentage

---

## Sample Data

The application automatically creates sample data on startup with:
- 2 Artists (The Beatles, Taylor Swift)
- 2 Albums with 3 songs each
- 2 Users with sample playlists and play history

---

## Features

✓ Album shows all songs in track order  
✓ Playlist songs can be added/removed  
✓ Play history records each play  
✓ Play count increments correctly  
✓ Public playlists visible to all  
✓ Artist shows all albums  
✓ Duration formatting (in seconds)  
✓ GraphiQL interface for easy testing  

---

## Project Structure

```
music_streaming_GraphQL/
├── requirements.txt      # Python dependencies
├── database.py          # Database models and setup
├── schema.py            # GraphQL types and resolvers
├── main.py              # FastAPI server entry point
└── README.md            # This file
```
