# Spotify Shuffle Simulator - ITM 251 Term Project
# Chris Merilus

import random

def shuffle(songs): # Create shuffle function
    shuffled_list = songs[:] # Create copy so original playlist isn't changed
    random.shuffle(shuffled_list) # Shuffle copy of playlist
    return shuffled_list

# First need to create empty playlist to be added to.
# Song names are the strings that will be added to the playlist

playlist = []
song_name = ""

# System allowing user to add songs to empty playlist until they are satisfied

print('Add to this playlist:')
while song_name.lower() != 'done': # .lower() lets "Done" or "DONE" work too
    song_name = input("Enter song name or 'done' to finish: ") # Continue to add songs until the user says they are done
    if song_name.lower() != 'done':
        playlist.append(song_name) # After entering desired songs they are added to empty playlist from before

print(f'\nYour playlist has {len(playlist)} songs.')

# Ask user if they want to shuffle playlist. Yes causes random order of songs, no is order in which the songs were added.

shuffle_answer = input('Click shuffle button? "Yes" or "No": ')
shuffle_answer = shuffle_answer.lower()

if shuffle_answer == 'yes':
    final_playlist = shuffle(playlist) # Created playlist now becomes shuffled using shuffle function created.
    print('Shuffle mode: ON')
else:
    final_playlist = playlist
    print('Shuffle mode: OFF')

# Songs are tracked based on number of songs added to playlist. Once every number is reached, the playlist will end.
# User can pause or end early if they desire.

print('\nNow playing:')
song_position = 0
while song_position < len(final_playlist):
    print(f'-> {final_playlist[song_position]}') # Prints current song playing.
    user_input = input('Press "next" for next song, or "pause" to stop: ') # User can either go to next song or pause
    user_input = user_input.lower()
    if user_input == 'pause':
        paused = input('Continue? Yes or No: ') # If user pauses they can either stop entirely or resume back to same song.
        paused = paused.lower()
        while paused != 'yes' and paused != 'no': # Ask again if the answer isn't yes or no
            paused = input('Please type Yes or No: ')
            paused = paused.lower()
        if paused == 'yes':
            continue
        else:
            break
    song_position += 1
else:
    print('End of playlist') # If every song is played then playlist ends.
