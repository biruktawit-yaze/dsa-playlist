from playlist_engine import (
    Song,
    SinglyLinkedPlaylist,
    DoublyLinkedPlaylist,
    CircularSinglyLinkedPlaylist,
)


def test(p):
    a = Song(1, "Cranes in the Sky", "Solange", "A Seat at the Table", 180)
    b = Song(2, "Formation", "Beyonce", "Lemonade", 240)
    c = Song(3, "Almeda", "Solange", "When I Get Home", 200)
    d = Song(4, "Love on Top", "Beyonce", "4", 100)

    p.add_song(a)
    p.add_song(b)
    p.add_song(c)
    print(p.total_duration())
    print(p.current_song().title)

    p.insert_song(0, d)
    p.remove_song(4)
    print(p.search_song("formation")[0].title)

    print(p.next_song().title)
    print(p.next_song().title)

    p.remove_song(2)
    print(p.current_song().title)
    print(p.total_duration())

    p.reverse_playlist()
    p.display_playlist()
    print(p.current_song().title)


print("--- SinglyLinkedPlaylist ---")
s = SinglyLinkedPlaylist()
test(s)

print("--- DoublyLinkedPlaylist ---")
d = DoublyLinkedPlaylist()
test(d)
print(d.previous_song().title)

print("--- CircularSinglyLinkedPlaylist ---")
c = CircularSinglyLinkedPlaylist()
test(c)
print(c.next_song().title)
