# Function to print dictionary values given the keys
def print_values_of(dictionary, keys):
    for key in keys:
        # BUG FIX 1: Changed 'k' to 'key' (the loop variable was incorrectly referenced)
        print(dictionary[key])

# Print dictionary values from simpson_catch_phrases
simpson_catch_phrases = {"lisa": "BAAAAAART!", 
                         "bart": "Eat My Shorts!", 
                         "marge": "Mmm~mmmmm", 
                         # BUG FIX 2: Changed single quotes to double quotes to avoid nested quote conflict with apostrophe
                         "homer": "d'oh!", 
                         # BUG FIX 3: Fixed missing closing quote for string value
                         "maggie": "(Pacifier Suck)"
                         }

# BUG FIX 4: Changed from 4 separate arguments to dictionary + list of keys
print_values_of(simpson_catch_phrases, ['lisa', 'bart', 'homer'])

'''
    Expected console output:

    BAAAAAART!
    Eat My Shorts!
    d'oh!

'''
