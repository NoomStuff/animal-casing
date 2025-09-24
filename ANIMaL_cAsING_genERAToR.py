import random
import re

# Make sure there are spaces
words_have_split = False
def split_words(text: str) -> str:
    global words_have_split
    text = text.strip()
    if " " in text:
        return text
    text = re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', text)
    text = text.replace("_", " ").replace("-", " ")
    words_have_split = True
    return text

# Base text mutations
def base_to_uppercase(text: str) -> str:
    return text.upper()

def base_to_lowercase(text: str) -> str:
    return text.lower()

def base_alternate_case(text: str) -> str:
    even_offset = random.choice([0, 1])
    return ''.join(
        char.upper() if i % 2 == even_offset else char.lower()
        for i, char in enumerate(text)
    )

def base_random_case(text: str) -> str:
    return ''.join(
        character.upper() if random.choice([True, False]) else character.lower()
        for character in text
    )

# Character mutations
def flip_first_character(word: str) -> str:
    return (word[0].swapcase() + word[1:]) if word else word

def flip_last_character(word: str) -> str:
    return (word[:-1] + word[-1].swapcase()) if word else word

def flip_middle_character(word: str) -> str:
    if not word:
        return word
    middle = len(word) // 2
    return word[:middle] + word[middle].swapcase() + word[middle+1:]

def flip_nth_character(word: str, nth_character: int) -> str:
    if not word:
        return word
    if nth_character < 0 or nth_character >= len(word):
            return word
    return word[:nth_character] + word[nth_character].swapcase() + word[nth_character+1:]

def flip_random_character(word: str) -> str:
    if not word:
        return word
    idx = random.randrange(len(word))
    return word[:idx] + word[idx].swapcase() + word[idx+1:]

def flip_alternate_word(word: str) -> str:
    return word.swapcase()

def flip_vowels(word: str) -> str:
    vowels = "aeiou"
    return ''.join(char.swapcase() if char.lower() in vowels else char for char in word)

def flip_consonants(word: str) -> str:
    vowels = "aeiou"
    return ''.join(char.swapcase() if char.isalpha() and char.lower() not in vowels else char for char in word)

# Final text mutations
def prefix_underscore(text: str) -> str:
    return "_" + text

def suffix_underscore(text: str) -> str:
    return text + "_"

# Apply base casing
def apply_base(text: str, base_operation: str) -> str:
    if base_operation == "none":
        return text
    elif base_operation == "upper":
        return base_to_uppercase(text)
    elif base_operation == "lower":
        return base_to_lowercase(text)
    elif base_operation == "random":
        return base_random_case(text)
    elif base_operation == "alternate":
        return base_alternate_case(text)
    return text

# Apply character mutations
def apply_mutations(text: str, word_operations: list[str]) -> str:
    even_offset = random.choice([0, 1])
    nth_character = random.randint(1, 5)
    
    words = text.split(" ")
    for operation in word_operations:
        if operation == "flip_first":
            words = [flip_first_character(word) for word in words]
        elif operation == "flip_last":
            words = [flip_last_character(word) for word in words]
        elif operation == "flip_middle":
            words = [flip_middle_character(word) for word in words]
        elif operation == "flip_nth":
            words = [flip_nth_character(word, nth_character) for word in words]
        elif operation == "flip_random":
            words = [flip_random_character(word) for word in words]
        elif operation == "flip_alternate_word":
            words = [flip_alternate_word(word) if i % 2 == even_offset else word for i, word in enumerate(words)]
        elif operation == "vowel_upper":
            words = [flip_vowels(word) for word in words]
        elif operation == "consonant_upper":
            words = [flip_consonants(word) for word in words]
    return " ".join(words)

# Apply final mutation
def apply_final(text: str, final_operations: list[str]) -> str:
    for operation in final_operations:
        if operation == "flip_first":
            text = flip_first_character(text)
        elif operation == "flip_last":
            text = flip_last_character(text)
        elif operation == "prefix_underscore":
            text = prefix_underscore(text)
        elif operation == "suffix_underscore":
            text = suffix_underscore(text)
    return text

# Apply space mutation
def randomise_spaces(text: str, space_operation: str) -> str:
    result = []
    for character in text:
        if character == " ":
            if space_operation == "remove":
                continue
            elif space_operation == "space":
                result.append(" ")
            elif space_operation == "tab":
                result.append("   ")
            elif space_operation == "underscore":
                result.append("_")
            elif space_operation == "dash":
                result.append("-")
            elif space_operation == "emdash":
                result.append("—")
        else:
            result.append(character)
    return ''.join(result)

def main():
    animals = [
        "aardvark", "albatross", "alligator", "alpaca", "anaconda", "ant", "anteater", "antelope", "armadillo", "baboon",
        "badger", "barracuda", "bat", "beaver", "bee", "beetle", "bison", "bird", "boar", "buffalo", "butterfly",
        "capybara", "caracal", "caribou", "cassowary", "cat", "caterpillar", "cheetah", "chicken", "chimpanzee",
        "chinchilla", "cockatoo", "cod", "condor", "cougar", "cow", "coyote", "crab", "crane",
        "crocodile", "crow", "cuckoo", "deer", "dingo", "dog", "dolphin", "donkey", "dove", "dragonfly",
        "duck", "eagle", "earthworm", "echidna", "eel", "elephant", "elk", "emu", "falcon", "ferret",
        "finch", "firefly", "fish", "flamingo", "flea", "fly", "fox", "frog", "gazelle", "gecko", "gerbil",
        "giraffe", "goat", "goldfish", "goose", "gorilla", "grasshopper", "grouse", "gull", "hamster",
        "hare", "hawk", "hedgehog", "heron", "hippopotamus", "hornet", "horse", "hyena", "ibex",
        "iguana", "impala", "jaguar", "jellyfish", "kangaroo", "kingfisher", "kiwi", "koala",
        "komodo dragon", "kookaburra", "kudu", "ladybug", "lamprey", "leopard", "lemming", "lemur", "lion", "lizard",
        "llama", "lobster", "locust", "lynx", "macaw", "magpie", "mallard", "mammoth", "manatee", "mandrill", "mantis",
        "marlin", "meerkat", "mink", "mole", "mongoose", "monkey", "moose", "mosquito", "moth",
        "mouse", "mule", "narwhal", "newt", "nightingale", "octopus", "okapi", "opossum", "orangutan", "orca",
        "ostrich", "otter", "owl", "ox", "oyster", "panda", "panther", "parrot", "partridge", "peacock",
        "pelican", "penguin", "pheasant", "pig", "pigeon", "piranha", "platypus", "polar bear", "porcupine", "porpoise",
        "possum", "prawn", "puffin", "puma", "quail", "quokka", "rabbit", "raccoon", "ram", "rat",
        "raven", "reindeer", "rhinoceros", "robin", "rooster", "salamander", "salmon", "sandpiper",
        "sardine", "scorpion", "seahorse", "seal", "serval", "shark", "sheep", "shrew", "shrimp", "skunk",
        "sloth", "snail", "sparrow", "spider", "spinosaurus", "squid", "squirrel", "starfish", "stingray", "stork",
        "swallow", "swan", "tapir", "tarsier", "termite", "tiger", "toad", "toucan", "trout", "turkey",
        "turtle", "viper", "vulture", "wallaby", "walrus", "wasp", "weasel", "whale", "wildcat", "wolf",
        "wolverine", "wombat", "woodpecker", "worm", "yak", "zebra", "john"
    ]

    message = input("Enter your message:\n> ")

    # Pick mutations
    base_operations = ["none", "upper", "lower", "alternate", "random"]
    word_operations = ["flip_first", "flip_last", "flip_random", "flip_alternate_word", "flip_middle", "flip_vowels", "flip_consonants"]
    final_operations = ["flip_first", "flip_last", "prefix_underscore", "suffix_underscore"]
    space_operations = ["remove", "space", "tab", "underscore", "dash", "emdash"]

    global words_have_split
    words_have_split = False
    chosen_base_operation = random.choice(base_operations)
    chosen_word_operations = random.sample(word_operations, k=random.randint(2, 5))
    chosen_final_operations = ["none"]
    if random.choice([True, False]):
        chosen_final_operations = random.sample(final_operations, k=random.randint(1, 2))
    chosen_space_operation = random.choice(space_operations)

    # Process message
    message = split_words(message)
    message = apply_base(message, chosen_base_operation)
    message = apply_mutations(message, chosen_word_operations)
    message = apply_final(message, chosen_final_operations)
    message = randomise_spaces(message, chosen_space_operation)

    # Process label
    casing = random.choice(animals) + " casing"
    casing = apply_base(casing, chosen_base_operation)
    casing = apply_mutations(casing, chosen_word_operations)
    casing = apply_final(casing, chosen_final_operations)
    casing = randomise_spaces(casing, chosen_space_operation)

    print(f"\n{casing}:\n{message}")

    view_choice = input("\n\nType 'view' to view operations or press [Enter] to exit...\n> ").strip().lower()
    if view_choice in ["v", "view", "o", "ops", "operations", "d", "details", "i", "info", "information", "s", "show"]:
        print(f"\nSplit message: {words_have_split}")
        print(f"Base operation: {flip_first_character(chosen_base_operation).replace('_', ' ')}")
        print(f"Word operations: {', '.join(flip_first_character(op).replace('_', ' ') for op in chosen_word_operations)}")
        print(f"Final operation: {', '.join(flip_first_character(op).replace('_', ' ') for op in chosen_final_operations)}")
        print(f"Space operation: {flip_first_character(chosen_space_operation).replace('_', ' ')}")
        input("\nPress [Enter] to exit...")

if __name__ == "__main__":
    main()