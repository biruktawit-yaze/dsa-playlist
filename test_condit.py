from playlist_engine import (
    Song,
    SinglyLinkedPlaylist,
    DoublyLinkedPlaylist,
    CircularSinglyLinkedPlaylist,
)


def run_playlist(playlist):
    a = Song(1, "Cranes in the Sky", "Solange", "A Seat at the Table", 180)
    b = Song(2, "Formation", "Beyonce", "Lemonade", 240)
    c = Song(3, "Almeda", "Solange", "When I Get Home", 200)
    d = Song(4, "Love on Top", "Beyonce", "4", 100)

    playlist.add_song(a)
    playlist.add_song(b)
    playlist.add_song(c)
    print("Total duration:", playlist.total_duration())
    print("Current:", playlist.current_song().title)

    playlist.insert_song(0, d)
    playlist.remove_song(4)

    print("Search formation:", [s.title for s in playlist.search_song("formation")])

    print("Next:", playlist.next_song().title)
    print("Next:", playlist.next_song().title)

    if isinstance(playlist, DoublyLinkedPlaylist):
        print("Previous:", playlist.previous_song().title)
    elif isinstance(playlist, CircularSinglyLinkedPlaylist):
        print("Wrap next:", playlist.next_song().title)
        playlist.next_song()
    else:
        playlist.reverse_playlist()
        playlist.next_song()
        playlist.reverse_playlist()

    playlist.remove_song(2)
    print("After deleting Formation, current:", playlist.current_song().title)
    print("New duration:", playlist.total_duration())

    playlist.reverse_playlist()
    print("After reverse:")
    playlist.display_playlist()
    print("Current after reverse:", playlist.current_song().title)

    playlist.remove_song(3)
    playlist.remove_song(1)
    print("Empty current:", playlist.current_song())


for cls in (SinglyLinkedPlaylist, DoublyLinkedPlaylist, CircularSinglyLinkedPlaylist):
    print("---", cls.__name__, "---")
    run_playlist(cls())
