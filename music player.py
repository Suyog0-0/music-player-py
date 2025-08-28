import random
import heapq
from collections import deque

# Week 1: Basic Song and Data Structures
class Song:
    """Represents a song with title, artist, genre, and upvotes"""
    def __init__(self, title, artist, genre="Unknown"):
        self.title = title
        self.artist = artist
        self.genre = genre
        self.upvotes = 0
    
    def __str__(self):
        return f"{self.title} by {self.artist} ({self.genre}) - Upvotes: {self.upvotes}"

# Week 4: Linked List Implementation
class Node:
    """Node for doubly linked list playlist"""
    def __init__(self, song):
        self.song = song
        self.prev = None
        self.next = None

class Playlist:
    """Doubly linked list implementation for playlist management"""
    def __init__(self, name="Default"):
        self.name = name
        self.head = None
        self.tail = None
        self.length = 0
    
    def append(self, song):
        """Add song to the end of playlist"""
        new_node = Node(song)
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node
        self.length += 1
    
    def insert_at_position(self, song, position):
        """Insert song at specific position (1-indexed)"""
        if position < 1 or position > self.length + 1:
            return False
        
        new_node = Node(song)
        
        # Insert at beginning
        if position == 1:
            if not self.head:
                self.head = new_node
                self.tail = new_node
            else:
                new_node.next = self.head
                self.head.prev = new_node
                self.head = new_node
        else:
            # Find position
            current = self.head
            for i in range(1, position - 1):
                current = current.next
            
            # Insert after current
            new_node.next = current.next
            new_node.prev = current
            
            if current.next:
                current.next.prev = new_node
            else:
                self.tail = new_node
            
            current.next = new_node
        
        self.length += 1
        return True
    
    def delete_song(self, title):
        """Delete song by title"""
        current = self.head
        while current:
            if current.song.title == title:
                # Update connections
                if current.prev:
                    current.prev.next = current.next
                else:
                    self.head = current.next
                
                if current.next:
                    current.next.prev = current.prev
                else:
                    self.tail = current.prev
                
                self.length -= 1
                return True
            current = current.next
        return False
    
    def find_song(self, title):
        """Find song by title"""
        current = self.head
        while current:
            if current.song.title == title:
                return current.song
            current = current.next
        return None
    
    def get_all_songs(self):
        """Return list of all songs"""
        songs = []
        current = self.head
        while current:
            songs.append(current.song)
            current = current.next
        return songs
    
    def display(self):
        """Display all songs in playlist with aesthetic formatting"""
        if not self.head:
            print(f"\n+-----------------------------------------------+")
            print(f"|               Playlist: {self.name:<20} |")
            print(f"+-----------------------------------------------+")
            print(f"|                   (Empty)                     |")
            print(f"+-----------------------------------------------+")
            return
        
        print(f"\n+-----------------------------------------------------------+")
        print(f"|                  Playlist: {self.name:<30} |")
        print(f"+-----------------------------------------------------------+")
        current = self.head
        position = 1
        while current:
            title_str = current.song.title[:25] + "..." if len(current.song.title) > 25 else current.song.title
            artist_str = current.song.artist[:20] + "..." if len(current.song.artist) > 20 else current.song.artist
            upvotes_str = f"<3{current.song.upvotes}" if current.song.upvotes > 0 else ""
            print(f"| {position:2d}. {title_str:<28} | {artist_str:<20} | {upvotes_str:>6} |")
            current = current.next
            position += 1
        print(f"+-----------------------------------------------------------+")

class MusicLibrary:
    """Week 1: Music library with filtering and reporting capabilities"""
    def __init__(self):
        self.songs = [
            Song("Bohemian Rhapsody", "Queen", "Rock"),
            Song("Stairway to Heaven", "Led Zeppelin", "Rock"),
            Song("Hotel California", "Eagles", "Rock"),
            Song("Imagine", "John Lennon", "Pop"),
            Song("Billie Jean", "Michael Jackson", "Pop"),
            Song("Smells Like Teen Spirit", "Nirvana", "Grunge"),
            Song("Sweet Child O' Mine", "Guns N' Roses", "Rock"),
            Song("Purple Haze", "Jimi Hendrix", "Rock"),
            Song("Like a Rolling Stone", "Bob Dylan", "Folk"),
            Song("What's Going On", "Marvin Gaye", "Soul")
        ]
    
    def add_song(self, title, artist, genre="Unknown"):
        """Add new song to library"""
        song = Song(title, artist, genre)
        self.songs.append(song)
        return song
    
    def filter_by_artist(self, artist):
        """Week 1: Filter songs by artist using list comprehension"""
        return [song for song in self.songs if song.artist.lower() == artist.lower()]
    
    def filter_by_genre(self, genre):
        """Week 1: Filter songs by genre"""
        return [song for song in self.songs if song.genre.lower() == genre.lower()]
    
    def search_songs(self, query):
        """Search songs by title or artist"""
        results = []
        query = query.lower()
        for song in self.songs:
            if query in song.title.lower() or query in song.artist.lower():
                results.append(song)
        return results

class MusicPlaylistManager:
    """Main application class integrating all weekly concepts"""
    def __init__(self):
        # Week 1: Initialize library
        self.library = MusicLibrary()
        self.playlists = {"default": Playlist("Default")}
        self.current_playlist_name = "default"
        self.current_node = None
        
        # Week 5: Stacks and Queues
        self.listening_history = []  # Stack for history
        self.play_next_queue = deque()  # Queue for play next
        self.party_mode = False
        self.priority_queue = []  # Priority queue for party mode
        
        # Initialize default playlist
        for song in self.library.songs[:5]:  # Add first 5 songs
            self.current_playlist.append(song)
        self.current_node = self.current_playlist.head
    
    @property
    def current_playlist(self):
        return self.playlists[self.current_playlist_name]
    
    # Week 2: Recursive Functions
    def recursive_shuffle(self, songs_list):
        """Week 2: Recursive shuffle implementation"""
        if len(songs_list) <= 1:
            return songs_list
        
        # Pick random element and swap with first
        random_index = random.randint(0, len(songs_list) - 1)
        songs_list[0], songs_list[random_index] = songs_list[random_index], songs_list[0]
        
        # Recursively shuffle the rest
        return [songs_list[0]] + self.recursive_shuffle(songs_list[1:])
    
    def shuffle_current_playlist(self):
        """Week 2: Shuffle current playlist using recursion with visual feedback"""
        songs = self.current_playlist.get_all_songs()
        if len(songs) <= 1:
            print("\n+------------------------------+")
            print("|  Not enough songs to shuffle |")
            print("+------------------------------+")
            return
        
        shuffled_songs = self.recursive_shuffle(songs)
        
        # Rebuild playlist with shuffled order
        self.playlists[self.current_playlist_name] = Playlist(self.current_playlist_name)
        for song in shuffled_songs:
            self.current_playlist.append(song)
        
        self.current_node = self.current_playlist.head
        
        print(f"\n+------------------------------------------------+")
        print(f"|              PLAYLIST SHUFFLED                 |")
        print(f"+------------------------------------------------+")
        print(f"|  Playlist: {self.current_playlist_name:<32}  |")
        print(f"|  Songs Shuffled: {len(shuffled_songs):<25}  |")
        print(f"|  Method: Recursive Algorithm               |")
        print(f"+------------------------------------------------+")
    
    # Week 3: Core Menu Functions
    def create_new_playlist(self):
        """Week 3: Create new playlist with visual feedback"""
        print("\n+-----------------------------------+")
        print("|         CREATE NEW PLAYLIST      |")
        print("+-----------------------------------+")
        
        name = input("Enter playlist name: ").strip()
        if not name:
            print("\nX Invalid playlist name.")
            return
        
        if name in self.playlists:
            print("\n+--------------------------+")
            print("|   Playlist already exists |")
            print("+--------------------------+")
        else:
            self.playlists[name] = Playlist(name)
            print(f"\n+---------------------------------------+")
            print(f"|           PLAYLIST CREATED            |")
            print(f"+---------------------------------------+")
            print(f"|  Name: {name:<30} |")
            print(f"|  Status: Empty                        |")
            print(f"+---------------------------------------+")
    
    def select_playlist(self):
        """Week 3: Select active playlist with improved interface"""
        if len(self.playlists) == 0:
            print("\n+------------------------+")
            print("|  No playlists available |")
            print("+------------------------+")
            return
        
        print(f"\n+-----------------------------------------------------+")
        print(f"|                 AVAILABLE PLAYLISTS                 |")
        print(f"+-----------------------------------------------------+")
        for i, (name, playlist) in enumerate(self.playlists.items(), 1):
            current_marker = " <- CURRENT" if name == self.current_playlist_name else ""
            print(f"| {i:2d}. {name:<35} ({playlist.length} songs){current_marker:<10} |")
        print(f"+-----------------------------------------------------+")
        
        try:
            choice = int(input("\nSelect playlist number: "))
            playlist_names = list(self.playlists.keys())
            if 1 <= choice <= len(playlist_names):
                self.current_playlist_name = playlist_names[choice - 1]
                self.current_node = self.current_playlist.head
                
                print(f"\n+---------------------------------------+")
                print(f"|           PLAYLIST SELECTED          |")
                print(f"+---------------------------------------+")
                print(f"|  {self.current_playlist_name:<35} |")
                print(f"+---------------------------------------+")
            else:
                print("\nX Invalid selection.")
        except ValueError:
            print("\nX Please enter a valid number.")
    
    def add_song_to_playlist(self):
        """Week 3: Add song to current playlist with enhanced display"""
        print(f"\n+-----------------------------------------------------------+")
        print(f"|                     AVAILABLE SONGS                      |")
        print(f"+-----------------------------------------------------------+")
        
        for i, song in enumerate(self.library.songs, 1):
            title_str = song.title[:25] + "..." if len(song.title) > 25 else song.title
            artist_str = song.artist[:20] + "..." if len(song.artist) > 20 else song.artist
            print(f"{i:2d}. {title_str:<28} | {artist_str:<23} | {song.genre}")
        
        try:
            choice = int(input("\nSelect song number: "))
            if 1 <= choice <= len(self.library.songs):
                song = self.library.songs[choice - 1]
                self.current_playlist.append(song)
                
                print(f"\n+-------------------------------------------------+")
                print(f"|              SONG ADDED TO PLAYLIST            |")
                print(f"+-------------------------------------------------+")
                print(f"|  Song: {song.title[:30]:<30}       |")
                print(f"|  Playlist: {self.current_playlist_name:<25}       |")
                print(f"|  Total Songs: {self.current_playlist.length:<20}       |")
                print(f"+-------------------------------------------------+")
            else:
                print("\nX Invalid selection.")
        except ValueError:
            print("\nX Please enter a valid number.")
    
    # Week 1: Library Browsing Features
    def browse_library(self):
        """Week 1: Browse and filter library"""
        while True:
            print(f"\n+----------------------------------------------------------+")
            print(f"|                     MUSIC LIBRARY                       |")
            print(f"+----------------------------------------------------------+")
            print(f"|  1. View All Songs             |  4. Filter by Genre    |")
            print(f"|  2. Search Songs               |  5. Back to Main       |")
            print(f"|  3. Filter by Artist           |                        |")
            print(f"+----------------------------------------------------------+")
            
            choice = input("\nSelect option: ").strip()
            
            if choice == "1":
                self.display_library()
            elif choice == "2":
                query = input("\nEnter search term: ").strip()
                songs = self.library.search_songs(query)
                if songs:
                    print(f"\n+- Search Results for '{query}' -+")
                    for i, song in enumerate(songs, 1):
                        print(f"| {i:2d}. {song.title[:30]:<30} |")
                        print(f"|     by {song.artist[:26]:<26} |")
                    print(f"+{'-' * 35}+")
                else:
                    print("\nX No songs found.")
            elif choice == "3":
                artist = input("\nEnter artist name: ").strip()
                songs = self.library.filter_by_artist(artist)
                if songs:
                    print(f"\n+- Songs by {artist} -+")
                    for i, song in enumerate(songs, 1):
                        print(f"| {i}. {song.title}")
                    print(f"+{'-' * 21}+")
                else:
                    print("\nX No songs found for this artist.")
            elif choice == "4":
                genre = input("\nEnter genre: ").strip()
                songs = self.library.filter_by_genre(genre)
                if songs:
                    print(f"\n+- {genre} Songs -+")
                    for i, song in enumerate(songs, 1):
                        print(f"| {i}. {song.title}")
                    print(f"+{'-' * 18}+")
                else:
                    print("\nX No songs found for this genre.")
            elif choice == "5":
                break
            else:
                print("\nX Invalid choice.")
    
    def display_library(self):
        """Display all library songs in a formatted way"""
        print(f"\n+---------------------------------------------------------+")
        print(f"|                     COMPLETE LIBRARY                   |")
        print(f"+---------------------------------------------------------+")
        for i, song in enumerate(self.library.songs, 1):
            title_str = song.title[:25] + "..." if len(song.title) > 25 else song.title
            artist_str = song.artist[:20] + "..." if len(song.artist) > 20 else song.artist
            print(f"| {i:2d}. {title_str:<28} | {artist_str:<23} |")
        print(f"+---------------------------------------------------------+")
    
    # Week 4: Playback Control (Linked List Navigation)
    def play_current_song(self):
        """Week 4: Play current song with aesthetic display"""
        if not self.current_node:
            if self.current_playlist.head:
                self.current_node = self.current_playlist.head
            else:
                print(f"\n+----------------------------+")
                print(f"|      No songs available    |")
                print(f"+----------------------------+")
                return
        
        song = self.current_node.song
        print(f"\n+---------------------------------------------------------+")
        print(f"|                    NOW PLAYING                          |")
        print(f"+---------------------------------------------------------+")
        print(f"|  Title:  {song.title:<43} |")
        print(f"|  Artist: {song.artist:<43} |")
        print(f"|  Genre:  {song.genre:<43} |")
        print(f"|  Likes:  {'<3' * song.upvotes:<43} |")
        print(f"+---------------------------------------------------------+")
        
        # Week 5: Add to history (stack)
        self.listening_history.append(song)
        if len(self.listening_history) > 20:
            self.listening_history.pop(0)
    
    def next_song(self):
        """Week 4: Move to next song with visual feedback"""
        # Week 5: Check play next queue first
        if self.play_next_queue:
            song = self.play_next_queue.popleft()
            print(f"\n+---------------------------------------------------------+")
            print(f"|                FROM PLAY QUEUE                          |")
            print(f"+---------------------------------------------------------+")
            print(f"|  {song.title:<53} |")
            print(f"|  by {song.artist:<50} |")
            print(f"+---------------------------------------------------------+")
            self.listening_history.append(song)
            return
        
        # Week 5: Check party mode
        if self.party_mode and self.priority_queue:
            _, song = heapq.heappop(self.priority_queue)
            print(f"\n+---------------------------------------------------------+")
            print(f"|               PARTY MODE SONG                           |")
            print(f"+---------------------------------------------------------+")
            print(f"|  {song.title:<53} |")
            print(f"|  by {song.artist:<48} <3{song.upvotes:>2} |")
            print(f"+---------------------------------------------------------+")
            self.listening_history.append(song)
            return
        
        # Normal next song navigation
        if not self.current_node:
            if self.current_playlist.head:
                self.current_node = self.current_playlist.head
        elif self.current_node.next:
            self.current_node = self.current_node.next
        else:
            self.current_node = self.current_playlist.head  # Loop to beginning
        
        if self.current_node:
            song = self.current_node.song
            print(f"\n+---------------------------------------------------------+")
            print(f"|                     NEXT SONG                          |")
            print(f"+---------------------------------------------------------+")
            print(f"|  {song.title:<53} |")
            print(f"|  by {song.artist:<50} |")
            print(f"+---------------------------------------------------------+")
            self.listening_history.append(song)
        else:
            print(f"\n+----------------------------+")
            print(f"|    No songs in playlist    |")
            print(f"+----------------------------+")
    
    def previous_song(self):
        """Week 4: Move to previous song with visual feedback"""
        if not self.current_node:
            print(f"\n+----------------------------+")
            print(f"|      No current song       |")
            print(f"+----------------------------+")
            return
        
        if self.current_node.prev:
            self.current_node = self.current_node.prev
        else:
            self.current_node = self.current_playlist.tail  # Loop to end
        
        if self.current_node:
            song = self.current_node.song
            print(f"\n+---------------------------------------------------------+")
            print(f"|                   PREVIOUS SONG                         |")
            print(f"+---------------------------------------------------------+")
            print(f"|  {song.title:<53} |")
            print(f"|  by {song.artist:<50} |")
            print(f"+---------------------------------------------------------+")
            self.listening_history.append(song)
    
    # Week 5: Stack and Queue Operations
    def add_to_play_next(self):
        """Week 5: Add song to play next queue with visual confirmation"""
        print(f"\n+-----------------------------------------------------------+")
        print(f"|                    SELECT SONG TO QUEUE                  |")
        print(f"+-----------------------------------------------------------+")
        
        for i, song in enumerate(self.library.songs, 1):
            title_str = song.title[:30] + "..." if len(song.title) > 30 else song.title
            print(f"{i:2d}. {title_str} by {song.artist}")
        
        try:
            choice = int(input("\nSelect song number: "))
            if 1 <= choice <= len(self.library.songs):
                song = self.library.songs[choice - 1]
                self.play_next_queue.append(song)
                
                print(f"\n+-------------------------------------------------+")
                print(f"|            ADDED TO PLAY NEXT QUEUE            |")
                print(f"+-------------------------------------------------+")
                print(f"|  {song.title[:35]:<35}        |")
                print(f"|  Queue Position: #{len(self.play_next_queue):<25}        |")
                print(f"+-------------------------------------------------+")
            else:
                print("\nX Invalid selection.")
        except ValueError:
            print("\nX Please enter a valid number.")
    
    def view_listening_history(self):
        """Week 5: Display listening history (stack) with improved formatting"""
        if not self.listening_history:
            print(f"\n+--------------------------+")
            print(f"|      No listening history |")
            print(f"+--------------------------+")
            return
        
        print(f"\n+---------------------------------------------------------+")
        print(f"|                   LISTENING HISTORY                     |")
        print(f"|                (Most Recent First)                      |")
        print(f"+---------------------------------------------------------+")
        # Display in reverse order (stack behavior)
        for i, song in enumerate(reversed(self.listening_history[-10:]), 1):
            title_str = song.title[:25] + "..." if len(song.title) > 25 else song.title
            artist_str = song.artist[:20] + "..." if len(song.artist) > 20 else song.artist
            print(f"| {i:2d}. {title_str:<28} | {artist_str:<22} |")
        print(f"+---------------------------------------------------------+")
    
    def toggle_party_mode(self):
        """Week 5: Toggle party mode with priority queue and visual feedback"""
        self.party_mode = not self.party_mode
        
        if self.party_mode:
            # Build priority queue based on upvotes
            self.priority_queue = []
            for song in self.current_playlist.get_all_songs():
                # Use negative upvotes for max heap behavior
                heapq.heappush(self.priority_queue, (-song.upvotes, song))
            
            print(f"\n+-------------------------------------------------+")
            print(f"|               PARTY MODE ACTIVATED              |")
            print(f"+-------------------------------------------------+")
            print(f"|  Songs will now play by upvote priority!       |")
            print(f"|  Priority Queue Size: {len(self.priority_queue):<20}      |")
            print(f"|  Most upvoted songs play first                  |")
            print(f"+-------------------------------------------------+")
        else:
            self.priority_queue = []
            print(f"\n+-------------------------------------------------+")
            print(f"|              PARTY MODE DEACTIVATED             |")
            print(f"+-------------------------------------------------+")
            print(f"|  Returning to normal sequential playback       |")
            print(f"+-------------------------------------------------+")
    
    def upvote_song(self):
        """Upvote a song in current playlist with visual feedback"""
        if self.current_playlist.length == 0:
            print(f"\n+----------------------------+")
            print(f"|   No songs in playlist     |")
            print(f"+----------------------------+")
            return
        
        self.current_playlist.display()
        try:
            choice = int(input("\nSelect song number to upvote: "))
            songs = self.current_playlist.get_all_songs()
            if 1 <= choice <= len(songs):
                song = songs[choice - 1]
                song.upvotes += 1
                
                hearts = "<3" * song.upvotes
                print(f"\n+-------------------------------------------------+")
                print(f"|                SONG UPVOTED                     |")
                print(f"+-------------------------------------------------+")
                print(f"|  {song.title[:35]:<35}        |")
                print(f"|  Total Upvotes: {hearts:<25}        |")
                print(f"+-------------------------------------------------+")
                
                # Update priority queue if in party mode
                if self.party_mode:
                    self.priority_queue = []
                    for s in self.current_playlist.get_all_songs():
                        heapq.heappush(self.priority_queue, (-s.upvotes, s))
                    print(f"|  Party Mode Priority Queue Updated!            |")
            else:
                print("\nX Invalid selection.")
        except ValueError:
            print("\nX Please enter a valid number.")
    
    def display_queue_status(self):
        """Display current queue and mode status with enhanced visuals"""
        print(f"\n" + "=" * 65)
        print(f"                      PLAYER STATUS")
        print(f"=" * 65)
        
        # Current song
        if self.current_node:
            song = self.current_node.song
            print(f"Currently Selected: {song.title} by {song.artist}")
        else:
            print(f"Currently Selected: No song selected")
        print()
        
        # Play next queue
        if self.play_next_queue:
            print(f"Play Next Queue ({len(self.play_next_queue)} songs):")
            print(f"+---------------------------------------+")
            for i, song in enumerate(list(self.play_next_queue)[:3], 1):
                title_display = song.title[:35] + "..." if len(song.title) > 35 else song.title
                print(f"| {i}. {title_display:<36} |")
            if len(self.play_next_queue) > 3:
                print(f"| ... and {len(self.play_next_queue) - 3} more songs{'':<19} |")
            print(f"+---------------------------------------+")
        else:
            print(f"Play Next Queue: Empty")
        
        # Party mode status
        if self.party_mode:
            print(f"\nParty Mode: ACTIVE ({len(self.priority_queue)} songs in priority queue)")
            print(f"   Songs will play based on upvote count!")
        else:
            print(f"\nParty Mode: OFF (Normal sequential playback)")
        
        print(f"=" * 65)
    
    def run(self):
        """Week 3: Main program loop with enhanced visual design"""
        print(f"\n" + "=" * 70)
        print(f"                     MUSIC PLAYLIST MANAGER")
        print(f"=" * 70)
        
        while True:
            print(f"\n+----------------------------------------------------------------+")
            print(f"|                          MAIN MENU                            |")
            print(f"+----------------------------------------------------------------+")
            print(f"|  PLAYBACK CONTROLS                  |  PLAYLIST MANAGEMENT    |")
            print(f"|  1. Play Current Song               |  7. Create New Playlist  |")
            print(f"|  2. Next Song                       |  8. Select Playlist      |")
            print(f"|  3. Previous Song                   |  9. Add Song to Playlist |")
            print(f"|  4. Display Current Playlist        | 10. Shuffle Playlist     |")
            print(f"|  5. Display Player Status           | 11. Upvote Song          |")
            print(f"|  6. View Listening History          |                          |")
            print(f"+------------------------------------- +--------------------------|")
            print(f"|  ADVANCED FEATURES                  |  LIBRARY & SETTINGS      |")
            print(f"| 12. Toggle Party Mode               | 15. Browse Music Library |")
            print(f"| 13. Add to Play Next Queue          | 16. Add Song to Library  |")
            print(f"| 14. Exit                            |                          |")
            print(f"+----------------------------------------------------------------+")
            
            choice = input(f"\nEnter your choice: ").strip()
            
            if choice == "1":
                self.play_current_song()
            elif choice == "2":
                self.next_song()
            elif choice == "3":
                self.previous_song()
            elif choice == "4":
                self.current_playlist.display()
            elif choice == "5":
                self.display_queue_status()
            elif choice == "6":
                self.view_listening_history()
            elif choice == "7":
                self.create_new_playlist()
            elif choice == "8":
                self.select_playlist()
            elif choice == "9":
                self.add_song_to_playlist()
            elif choice == "10":
                self.shuffle_current_playlist()
            elif choice == "11":
                self.upvote_song()
            elif choice == "12":
                self.toggle_party_mode()
            elif choice == "13":
                self.add_to_play_next()
            elif choice == "14":
                print(f"\n" + "=" * 50)
                print(f"   Thanks for using Music Playlist Manager!")
                print(f"         Have a great day listening!")
                print(f"=" * 50)
                break
            elif choice == "15":
                self.browse_library()
            elif choice == "16":
                title = input(f"\nEnter song title: ").strip()
                artist = input(f"Enter artist: ").strip()
                genre = input(f"Enter genre (optional): ").strip() or "Unknown"
                self.library.add_song(title, artist, genre)
                print(f"\n+---------------------------------------+")
                print(f"|          SONG ADDED TO LIBRARY       |")
                print(f"+---------------------------------------+")
                print(f"|  Title: {title[:30]:<30} |")
                print(f"|  Artist: {artist[:29]:<29} |")
                print(f"+---------------------------------------+")
            else:
                print(f"\n+----------------------+")
                print(f"|    Invalid choice!   |")
                print(f"|   Please try again.  |")
                print(f"+----------------------+")

if __name__ == "__main__":
    # Run the music playlist manager
    manager = MusicPlaylistManager()
    manager.run()
