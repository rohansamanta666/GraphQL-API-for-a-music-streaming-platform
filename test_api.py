"""
Simple test script to verify the GraphQL API is working
Run this script while the server is running to test the 5 basic operations
"""

import requests
import json

# API endpoint
GRAPHQL_URL = "http://localhost:8000/graphql"

def run_query(query, variables=None):
    """Execute a GraphQL query"""
    response = requests.post(
        GRAPHQL_URL,
        json={"query": query, "variables": variables}
    )
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"Query failed with status {response.status_code}: {response.text}")

def test_1_popular_songs():
    """Test 1: Get Popular Songs"""
    print("\n=== Test 1: Get Popular Songs ===")
    query = """
    query GetPopularSongs {
      popularSongs(limit: 5) {
        id
        title
        playCount
        artist {
          name
        }
      }
    }
    """
    result = run_query(query)
    print(json.dumps(result, indent=2))
    return result

def test_2_get_artist():
    """Test 2: Get Artist with Albums and Songs"""
    print("\n=== Test 2: Get Artist Details ===")
    query = """
    query GetArtist {
      artist(id: 1) {
        id
        name
        genre
        albums {
          title
          songs {
            title
            duration
          }
        }
      }
    }
    """
    result = run_query(query)
    print(json.dumps(result, indent=2))
    return result

def test_3_user_playlists():
    """Test 3: Get User Playlists"""
    print("\n=== Test 3: Get User Playlists ===")
    query = """
    query GetUserPlaylists {
      user(id: 1) {
        username
        playlists {
          name
          isPublic
          songs {
            title
          }
        }
      }
    }
    """
    result = run_query(query)
    print(json.dumps(result, indent=2))
    return result

def test_4_create_playlist():
    """Test 4: Create a New Playlist"""
    print("\n=== Test 4: Create New Playlist ===")
    query = """
    mutation CreatePlaylist($input: CreatePlaylistInput!) {
      createPlaylist(input: $input) {
        playlist {
          id
          name
          isPublic
        }
      }
    }
    """
    variables = {
        "input": {
            "name": "Test Playlist from Script",
            "userId": 1,
            "isPublic": True
        }
    }
    result = run_query(query, variables)
    print(json.dumps(result, indent=2))
    return result

def test_5_add_song_and_record_play():
    """Test 5: Add Song to Playlist and Record Play"""
    print("\n=== Test 5: Add Song to Playlist & Record Play ===")
    query = """
    mutation AddAndRecord {
      addSongToPlaylist(input: {
        playlistId: 1
        songId: 5
      }) {
        playlist {
          name
          songs {
            title
          }
        }
      }
      
      recordPlay(input: {
        userId: 1
        songId: 5
        completionPercentage: 85.5
      }) {
        history {
          completionPercentage
          song {
            title
            playCount
          }
        }
      }
    }
    """
    result = run_query(query)
    print(json.dumps(result, indent=2))
    return result

def main():
    """Run all tests"""
    print("🎵 Music Streaming GraphQL API - Test Suite 🎵")
    print("=" * 50)
    
    try:
        # Test if server is running
        response = requests.get("http://localhost:8000")
        if response.status_code != 200:
            print("❌ Server is not responding. Make sure it's running on http://localhost:8000")
            return
        
        print("✅ Server is running!")
        
        # Run all tests
        test_1_popular_songs()
        test_2_get_artist()
        test_3_user_playlists()
        test_4_create_playlist()
        test_5_add_song_and_record_play()
        
        print("\n" + "=" * 50)
        print("✅ All tests completed successfully!")
        
    except requests.exceptions.ConnectionError:
        print("❌ Error: Cannot connect to the server.")
        print("Make sure the server is running: python main.py")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
