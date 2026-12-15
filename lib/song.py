class Song:
    """A song in the music library, with class-level stats about every song created."""

    # Class attributes shared by every Song
    count = 0          # total number of songs created
    genres = []        # unique genres
    artists = []       # unique artists
    genre_count = {}   # number of songs per genre, e.g. {"Rap": 5}
    artist_count = {}  # number of songs per artist, e.g. {"Beyonce": 17}

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre

        # Update the class-level stats every time a song is created
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artists_count(artist)

    @classmethod
    def add_song_to_count(cls):
        """Increase the total song count by one."""
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        """Add the genre if it isn't already listed."""
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        """Add the artist if it isn't already listed."""
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        """Add one to the genre's song count, starting it at 1 for a new genre."""
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artists_count(cls, artist):
        """Add one to the artist's song count, starting it at 1 for a new artist."""
        cls.artist_count[artist] = cls.artist_count.get(artist, 0) + 1
