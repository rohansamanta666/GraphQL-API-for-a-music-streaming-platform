# Music Streaming GraphQL API - Testing Guide

## 🚀 Server Running
Your GraphQL API is running at: **http://localhost:8000/graphql**

## 📝 5 Basic Test Operations

### 1. **Get All Popular Songs**
Get the top 10 most played songs with artist and album information.

```graphql
query GetPopularSongs {
  popularSongs(limit: 10) {
    id
    title
    duration
    playCount
    artist {
      id
      name
      genre
    }
    album {
      id
      title
      releaseDate
    }
  }
}
```

### 2. **Get Artist with Albums and Songs**
Retrieve a specific artist (The Beatles - ID: 1) with all their albums and songs.

```graphql
query GetArtist {
  artist(id: 1) {
    id
    name
    bio
    genre
    albums {
      id
      title
      releaseDate
      songs {
        id
        title
        duration
        trackNumber
        playCount
      }
    }
  }
}
```

### 3. **Get User Playlists with Songs**
Get a user's playlists and all songs in each playlist.

```graphql
query GetUserPlaylists {
  user(id: 1) {
    id
    username
    email
    playlists {
      id
      name
      isPublic
      createdAt
      songs {
        id
        title
        artist {
          name
        }
      }
    }
  }
}
```

### 4. **Create a New Playlist (Mutation)**
Create a new playlist for a user.

```graphql
mutation CreatePlaylist {
  createPlaylist(input: {
    name: "My Awesome Playlist"
    userId: 1
    isPublic: true
  }) {
    playlist {
      id
      name
      isPublic
      createdAt
    }
  }
}
```

### 5. **Add Song to Playlist and Record Play (Mutations)**
Add a song to a playlist and record that a user played it.

```graphql
mutation AddSongAndRecordPlay {
  addSongToPlaylist(input: {
    playlistId: 1
    songId: 4
  }) {
    playlist {
      id
      name
      songs {
        id
        title
      }
    }
  }
  
  recordPlay(input: {
    userId: 1
    songId: 4
    completionPercentage: 100.0
  }) {
    history {
      id
      playedAt
      completionPercentage
      song {
        title
        playCount
      }
    }
  }
}
```

## 🔍 Additional Test Queries

### Get Album Details
```graphql
query GetAlbum {
  album(id: 2) {
    id
    title
    releaseDate
    coverUrl
    artist {
      name
    }
    songs {
      id
      title
      duration
      trackNumber
    }
  }
}
```

### Get Public Playlists
```graphql
query GetPublicPlaylists {
  publicPlaylists {
    id
    name
    createdAt
    songs {
      id
      title
      artist {
        name
      }
    }
  }
}
```

### Get User Play History
```graphql
query GetUserHistory {
  user(id: 1) {
    id
    username
    playHistory {
      id
      playedAt
      completionPercentage
      song {
        title
        artist {
          name
        }
      }
    }
  }
}
```

### Remove Song from Playlist
```graphql
mutation RemoveSongFromPlaylist {
  removeSongFromPlaylist(input: {
    playlistId: 1
    songId: 1
  }) {
    playlist {
      id
      name
      songs {
        id
        title
      }
    }
  }
}
```

## 📊 Sample Data Available

### Artists
- **ID 1**: The Beatles (Rock)
- **ID 2**: Taylor Swift (Pop)

### Albums
- **ID 1**: Abbey Road (The Beatles, 1969)
- **ID 2**: 1989 (Taylor Swift, 2014)

### Songs
- **IDs 1-3**: The Beatles songs (Come Together, Something, Oh! Darling)
- **IDs 4-6**: Taylor Swift songs (Shake It Off, Blank Space, Style)

### Users
- **ID 1**: john_doe (john@example.com)
- **ID 2**: jane_smith (jane@example.com)

### Playlists
- **ID 1**: My Favorites (john_doe, private)
- **ID 2**: Chill Vibes (john_doe, public)
- **ID 3**: Workout Mix (jane_smith, public)

## 🌐 Access Points

- **GraphiQL Interactive UI**: http://localhost:8000/graphql
- **API Endpoint**: http://localhost:8000/graphql
- **REST Root**: http://localhost:8000/

## 💡 Tips

1. Use the GraphiQL interface at http://localhost:8000/graphql for auto-completion and documentation
2. Press `Ctrl+Space` in GraphiQL for field suggestions
3. Click "Docs" in GraphiQL to see the full schema
4. All mutations return the modified data for verification
5. The database is SQLite and stored in `music_streaming.db`
