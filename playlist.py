class Song:
    def __init__(self,id,title,artist,album,duration):
        self.id=id
        self.title=title
        self.artist=artist
        self.album=album
        self.duration=duration
        if type(duration) is not int or duration <= 0:
            raise ValueError("Duration must be a positive integer (seconds)")
class SNode:
    def __init__(self,data,next=None):
        self.data=data
        self.next=next
class DNode:
    def __init__(self,data,next=None,prev=None):
        self.data=data
        self.prev=prev
        self.next=next
class SinglyLinkedPlaylist:
    def __init__(self):
        self.head=None
        self.tail=None
        self.current=None
        self.size=0
    def id_check(self,song_id):
        cur = self.head
        while cur is not None:
            if cur.data.id == song_id:
                return True
            cur = cur.next
        return False
    
    def add_song(self, song):
        if self.id_check(song.id):
            raise ValueError(f"Duplicate song ID: {song.id}")
        node = SNode(song)
        if self.head is None:
            self.head = node
            self.tail = node
            self.current = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1
    def insert_song(self, position, song):
        if position < 0 or position > self.size:
            raise IndexError("Position out of range")

        if position == self.size:
            self.add_song(song)
            return

        if self.id_check(song.id):
            raise ValueError(f"Duplicate song ID: {song.id}")

        new_node = SNode(song)
        if position == 0:
            new_node.next = self.head
            self.head = new_node
        else:
            cur = self.head
            p = 0
            while p < position - 1:
                cur = cur.next
                p += 1
            new_node.next = cur.next
            cur.next = new_node

        self.size += 1
    def remove_song(self, song_id):
        prev, cur = None, self.head
        while cur is not None and cur.data.id != song_id:
            prev, cur = cur, cur.next

        if cur is None:
            print(f"Song ID {song_id} not found.")
            return False

        if cur == self.current:
            if cur.next is not None:
                self.current = cur.next
            else:
                self.current = prev

        if cur == self.tail:
            self.tail = prev

        if prev is None:
            self.head = cur.next
        else:
            prev.next = cur.next

        self.size -= 1
        return True
    def search_song(self, title):
        matches = []
        cur = self.head
        while cur is not None:
            if cur.data.title.lower() == title.lower():
                matches.append(cur.data)
            cur = cur.next
        return matches
    def current_song(self):
        if self.current is None:
            return None
        return self.current.data
    def next_song(self):
        if self.current is None:
            print("Playlist is empty.")
            return None

        if self.current.next is None:
            print("End of playlist reached.")
            return self.current.data

        self.current = self.current.next
        return self.current.data
    def display_playlist(self):
        if self.head is None:
            print("Playlist is empty.")
            return

        song_play = self.head

        while song_play is not None:
            song = song_play.data
            print(f"[{song.id}] {song.title} - {song.artist} ({song.album}, {song.duration}s)")
            song_play = song_play.next
    def total_duration(self):
        t= 0
        current_node = self.head

        while current_node is not None:
            t += current_node.data.duration
            current_node = current_node.next

        return t
    def reverse_playlist(self):
        previous_node = None
        current_node = self.head
        self.tail = self.head

        while current_node is not None:
            next_node = current_node.next   
            current_node.next = previous_node 
            previous_node = current_node      
            current_node = next_node         
        self.head = previous_node
class DoublyLinkedPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def id_check(self, song_id):
        current_node = self.head
        while current_node is not None:
            if current_node.data.id == song_id:
                return True
            current_node = current_node.next
        return False

    def add_song(self, song):
        if self.id_check(song.id):
            raise ValueError(f"Duplicate song ID: {song.id}")

        new_node = DNode(song)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def insert_song(self, position, song):
        if position < 0 or position > self.size:
            raise IndexError("Position out of range")

        if position == self.size:
            self.add_song(song)
            return

        if self.id_check(song.id):
            raise ValueError(f"Duplicate song ID: {song.id}")

        new_node = DNode(song)
        if position == 0:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        else:
            current_node = self.head
            index = 0
            while index < position - 1:
                current_node = current_node.next
                index += 1
            new_node.next = current_node.next
            new_node.prev = current_node
            current_node.next.prev = new_node
            current_node.next = new_node

        self.size += 1

    def remove_song(self, song_id):
        current_node = self.head
        while current_node is not None and current_node.data.id != song_id:
            current_node = current_node.next

        if current_node is None:
            print(f"Song ID {song_id} not found.")
            return False

        if current_node == self.current:
            if current_node.next is not None:
                self.current = current_node.next
            else:
                self.current = current_node.prev

        if current_node.prev is not None:
            current_node.prev.next = current_node.next
        else:
            self.head = current_node.next

        if current_node.next is not None:
            current_node.next.prev = current_node.prev
        else:
            self.tail = current_node.prev

        self.size -= 1
        return True

    def search_song(self, title):
        matches = []
        current_node = self.head
        while current_node is not None:
            if current_node.data.title.lower() == title.lower():
                matches.append(current_node.data)
            current_node = current_node.next
        return matches

    def current_song(self):
        if self.current is None:
            return None
        return self.current.data
    def next_song(self):
        if self.current is None:
            print("Playlist is empty.")
            return None
        if self.current.next is None:
            print("End of playlist reached.")
            return self.current.data
        self.current = self.current.next
        return self.current.data

    def previous_song(self):
        if self.current is None:
            print("Playlist is empty.")
            return None
        if self.current.prev is None:
            print("Start of playlist reached.")
            return self.current.data
        self.current = self.current.prev
        return self.current.data
    def display_playlist(self):
        if self.head is None:
            print("Playlist is empty.")
            return

        current_node = self.head
        while current_node is not None:
            song = current_node.data
            print(f"[{song.id}] {song.title} - {song.artist} ({song.album}, {song.duration}s)")
            current_node = current_node.next

    def total_duration(self):
        total = 0
        current_node = self.head
        while current_node is not None:
            total += current_node.data.duration
            current_node = current_node.next
        return total

    def reverse_playlist(self):
        current_node = self.head
        self.tail = self.head
        previous_node = None

        while current_node is not None:
            next_node = current_node.next
            current_node.next = previous_node
            current_node.prev = next_node
            previous_node = current_node
            current_node = next_node

        self.head = previous_node
class CircularSinglyLinkedPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def id_check(self, song_id):
        if self.head is None:
            return False

        current_node = self.head
        while True:
            if current_node.data.id == song_id:
                return True
            current_node = current_node.next
            if current_node == self.head:
                break
        return False

    def add_song(self, song):
        if self.id_check(song.id):
            raise ValueError(f"Duplicate song ID: {song.id}")

        new_node = SNode(song)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node
            new_node.next = new_node
        else:
            self.tail.next = new_node
            new_node.next = self.head
            self.tail = new_node
        self.size += 1
    def insert_song(self, position, song):
        if position < 0 or position > self.size:
            raise IndexError("Position out of range")

        if position == self.size:
            self.add_song(song)
            return

        if self.id_check(song.id):
            raise ValueError(f"Duplicate song ID: {song.id}")

        new_node = SNode(song)
        if position == 0:
            new_node.next = self.head
            self.head = new_node
            self.tail.next = new_node
        else:
            cur = self.head
            p = 0
            while p < position - 1:
                cur = cur.next
                p += 1
            new_node.next = cur.next
            cur.next = new_node

        self.size += 1

    def remove_song(self, song_id):
        if self.head is None:
            print(f"Song ID {song_id} not found.")
            return False

        previous_node = self.tail
        current_node = self.head
        found = False

        while True:
            if current_node.data.id == song_id:
                found = True
                break
            previous_node = current_node
            current_node = current_node.next
            if current_node == self.head:
                break

        if not found:
            print(f"Song ID {song_id} not found.")
            return False

        if self.size == 1:
            self.head = None
            self.tail = None
            self.current = None
        else:
            if current_node == self.current:
                self.current = current_node.next

            if current_node == self.head:
                self.head = current_node.next
                self.tail.next = self.head
            elif current_node == self.tail:
                self.tail = previous_node
                self.tail.next = self.head
            else:
                previous_node.next = current_node.next

        self.size -= 1
        return True

    def search_song(self, title):
        matches = []
        if self.head is None:
            return matches

        current_node = self.head
        while True:
            if current_node.data.title.lower() == title.lower():
                matches.append(current_node.data)
            current_node = current_node.next
            if current_node == self.head:
                break

        return matches

    def current_song(self):
        if self.current is None:
            return None
        return self.current.data

    def next_song(self):
        if self.current is None:
            print("Playlist is empty.")
            return None

        self.current = self.current.next
        return self.current.data

    def display_playlist(self):
        if self.head is None:
            print("Playlist is empty.")
            return

        current_node = self.head
        while True:
            song = current_node.data
            print(f"[{song.id}] {song.title} - {song.artist} ({song.album}, {song.duration}s)")
            current_node = current_node.next
            if current_node == self.head:
                break

    def total_duration(self):
        if self.head is None:
            return 0

        total = 0
        current_node = self.head
        while True:
            total += current_node.data.duration
            current_node = current_node.next
            if current_node == self.head:
                break

        return total

    def reverse_playlist(self):
        if self.head is None or self.head == self.tail:
            return

        previous_node = self.tail
        current_node = self.head
        old_head = self.head

        while True:
            next_node = current_node.next
            current_node.next = previous_node
            previous_node = current_node
            current_node = next_node
            if current_node == old_head:
                break

        self.head = previous_node
        self.tail = old_head

