# Album Management Script

# Step 2: Design the Album class
class Album:
    """A class to represent an album."""
    
    def __init__(self, album_name, number_of_songs, album_artist):
        """
        Constructor to initialize album attributes.
        
        Args:
            album_name: The name of the album
            number_of_songs: Number of songs in the album
            album_artist: The artist of the album
        """
        self.album_name = album_name
        self.number_of_songs = number_of_songs
        self.album_artist = album_artist
    
    def __str__(self):
        """
        Returns a string representation of the Album object.
        
        Returns:
            String in format: (album_name, album_artist, number_of_songs)
        """
        return f"({self.album_name}, {self.album_artist}, {self.number_of_songs})"


# Step 3: Create albums1 list, add five Album objects, and print
albums1 = []

# Add five Album objects to albums1
albums1.append(Album("Thriller", 9, "Michael Jackson"))
albums1.append(Album("Back in Black", 10, "AC/DC"))
albums1.append(Album("The Dark Side of the Moon", 9, "Pink Floyd"))
albums1.append(Album("Their Greatest Hits", 10, "Eagles"))
albums1.append(Album("The Bodyguard", 12, "Whitney Houston"))

print("Step 3 - albums1 list:")
for album in albums1:
    print(album)
print()

# Step 4: Sort the list according to number_of_songs and print
albums1.sort(key=lambda x: x.number_of_songs)

print("Step 4 - albums1 sorted by number of songs:")
for album in albums1:
    print(album)
print()

# Step 5: Swap element at position 0 with element at position 1
albums1[0], albums1[1] = albums1[1], albums1[0]

print("Step 5 - albums1 after swapping position 0 and 1:")
for album in albums1:
    print(album)
print()

# Step 6 & 7: Create albums2 list and add five Album objects
albums2 = []

# Add five Album objects to albums2
albums2.append(Album("Rumours", 11, "Fleetwood Mac"))
albums2.append(Album("Bat Out of Hell", 10, "Meat Loaf"))
albums2.append(Album("Saturday Night Fever", 18, "Bee Gees"))
albums2.append(Album("The Joshua Tree", 11, "U2"))
albums2.append(Album("Appetite for Destruction", 12, "Guns N' Roses"))

print("Step 7 - albums2 list:")
for album in albums2:
    print(album)
print()

# Step 8: Copy all albums from albums1 into albums2
# Using extend to add all elements from albums1 to albums2
albums2.extend(albums1)

print("Step 8 - albums2 after copying albums1:")
for album in albums2:
    print(album)
print()

# Step 9: Add the following two albums to albums2
albums2.append(Album("Dark Side of the Moon", 9, "Pink Floyd"))
albums2.append(Album("Oops!... I Did It Again", 16, "Britney Spears"))

print("Step 9 - albums2 after adding two more albums:")
for album in albums2:
    print(album)
print()

# Step 10: Sort albums2 alphabetically according to album name
albums2.sort(key=lambda x: x.album_name)

print("Step 10 - albums2 sorted alphabetically by album name:")
for album in albums2:
    print(album)
print()

# Step 11: Search for Dark Side of the Moon in albums2 and print its index
search_album = "Dark Side of the Moon"
found_index = -1

for i in range(len(albums2)):
    if albums2[i].album_name == search_album:
        found_index = i
        break

print(f"Step 11 - Index of '{search_album}' in albums2: {found_index}")