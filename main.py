class Song:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist

class Playlist:
    def __init__(self):
        self.songs = []

    def add_song(self, song):
        self.songs.append(song)

    def play_all(self):
        for s in self.songs:
            print("Playing:", s.title, "-", s.artist)

def music_demo():
    s1 = Song("Song1", "Artist1")
    s2 = Song("Song2", "Artist2")
    playlist = Playlist()
    playlist.add_song(s1)
    playlist.add_song(s2)
    playlist.play_all()

music_demo()
