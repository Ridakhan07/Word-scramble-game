"""Word lists for the Word Scramble game.

The categories and three difficulty levels are based on the original project.
A few spelling, punctuation, and category mistakes from the original lists
have been corrected here.
"""

WORDS = {
    "Birds": {
        "Easy": [
            "CROW", "DOVE", "DUCK", "SWAN", "OWL", "HEN", "EAGLE",
            "CRANE", "ROBIN", "PARROT", "PIGEON", "SPARROW", "PEACOCK",
            "TURKEY", "GOOSE", "MYNAH", "KOEL", "KIWI", "PENGUIN",
        ],
        "Medium": [
            "FALCON", "FINCH", "PELICAN", "HERON", "WOODPECKER",
            "KINGFISHER", "FLAMINGO", "CUCKOO", "NIGHTINGALE", "VULTURE",
            "STORK", "QUAIL", "MAGPIE", "HORNBILL", "SEAGULL", "BULBUL",
            "KESTREL", "OSPREY", "IBIS",
        ],
        "Hard": [
            "ALBATROSS", "CASSOWARY", "ARCHAEOPTERYX", "SHOEBILL",
            "LYREBIRD", "OYSTERCATCHER", "TERN", "AVOCET", "POTOO",
            "SECRETARYBIRD", "JACANA", "CAPERCAILLIE", "HOOPOE", "TURACO",
            "PTARMIGAN",
        ],
    },
    "Mammals": {
        "Easy": [
            "CAT", "DOG", "COW", "PIG", "FOX", "GOAT", "LION", "BEAR",
            "DEER", "WOLF", "HORSE", "SHEEP", "MOUSE", "TIGER", "PANDA", "BAT",
        ],
        "Medium": [
            "RABBIT", "MONKEY", "DONKEY", "GIRAFFE", "LEOPARD", "DOLPHIN",
            "KANGAROO", "BUFFALO", "CHEETAH", "SQUIRREL", "RACCOON",
            "HEDGEHOG", "GORILLA", "HAMSTER", "OTTER", "KOALA", "CAMEL",
            "LLAMA", "BISON",
        ],
        "Hard": [
            "PLATYPUS", "ARMADILLO", "CHIMPANZEE", "ORANGUTAN", "RHINOCEROS",
            "HIPPOPOTAMUS", "WOLVERINE", "MEERKAT", "AARDVARK", "PORCUPINE",
            "TAPIR", "ECHIDNA", "MANATEE", "NARWHAL", "WOMBAT",
        ],
    },
    "Fruits": {
        "Easy": [
            "APPLE", "MANGO", "GRAPE", "BANANA", "ORANGE", "GUAVA", "LEMON",
            "PAPAYA", "CHERRY", "PEACH", "PLUM", "KIWI", "PEAR", "MELON", "COCONUT",
        ],
        "Medium": [
            "PINEAPPLE", "WATERMELON", "STRAWBERRY", "BLUEBERRY", "RASPBERRY",
            "POMEGRANATE", "JACKFRUIT", "DRAGONFRUIT", "PASSIONFRUIT", "LYCHEE",
            "AVOCADO", "FIG", "TANGERINE", "CRANBERRY", "APRICOT", "STARFRUIT",
            "MULBERRY", "PERSIMMON",
        ],
        "Hard": [
            "MANGOSTEEN", "DURIAN", "RAMBUTAN", "LONGAN", "SOURSOP", "JABUTICABA",
            "CHERIMOYA", "FEIJOA", "SALAK", "ACKEE", "BILBERRY", "BOYSENBERRY",
            "BREADFRUIT", "YUZU", "KUMQUAT",
        ],
    },
    "Countries": {
        "Easy": [
            "INDIA", "CHINA", "JAPAN", "NEPAL", "ITALY", "SPAIN", "BRAZIL",
            "FRANCE", "CANADA", "RUSSIA", "MEXICO", "EGYPT", "CHILE", "CUBA", "OMAN",
        ],
        "Medium": [
            "GERMANY", "AUSTRALIA", "PORTUGAL", "MALAYSIA", "INDONESIA",
            "THAILAND", "ARGENTINA", "COLOMBIA", "PAKISTAN", "VIETNAM", "NIGERIA",
            "MOROCCO", "UKRAINE", "ROMANIA", "HUNGARY", "DENMARK", "FINLAND",
            "SWEDEN", "TURKEY", "GREECE",
        ],
        "Hard": [
            "KYRGYZSTAN", "UZBEKISTAN", "AZERBAIJAN", "KAZAKHSTAN", "TURKMENISTAN",
            "TAJIKISTAN", "LIECHTENSTEIN", "LUXEMBOURG", "MADAGASCAR", "MOZAMBIQUE",
            "MAURITANIA", "NICARAGUA", "MONTENEGRO", "SEYCHELLES", "BOSNIA",
        ],
    },
    "Sports": {
        "Easy": [
            "CRICKET", "FOOTBALL", "TENNIS", "HOCKEY", "BOXING", "RUGBY", "GOLF",
            "CHESS", "KABADDI", "RACING", "SKATING", "SWIMMING", "JUDO", "KARATE",
            "ARCHERY", "POLO",
        ],
        "Medium": [
            "BADMINTON", "VOLLEYBALL", "BASKETBALL", "HANDBALL", "TABLETENNIS",
            "WRESTLING", "GYMNASTICS", "TAEKWONDO", "FENCING", "ROWING", "SURFING",
            "CANOEING", "SHOOTING", "WEIGHTLIFTING", "TRIATHLON", "MARATHON",
            "SNOWBOARDING", "BILLIARDS", "BOWLING",
        ],
        "Hard": [
            "PENTATHLON", "DECATHLON", "BIATHLON", "SKELETON", "BOBSLEIGH", "LUGE",
            "SEPAKTAKRAW", "PICKLEBALL", "PADEL", "WINDSURFING", "PARAGLIDING",
            "MOUNTAINEERING", "ORIENTEERING", "MOTOCROSS", "DRESSAGE",
        ],
    },
}

LEVELS = ["Easy", "Medium", "Hard"]
CATEGORY_ICONS = {
    "Birds": "🐦",
    "Mammals": "🦊",
    "Fruits": "🍓",
    "Countries": "🌍",
    "Sports": "🏆",
}


def get_random_word(category: str, level: str) -> str:
    """Return a random word for a valid category and level."""
    import random

    try:
        options = WORDS[category][level]
    except KeyError as exc:
        raise ValueError("Unknown category or difficulty level.") from exc
    if not options:
        raise ValueError("There are no words configured for this level.")
    return random.choice(options)


def scramble_word(word: str) -> str:
    """Shuffle a word and avoid showing the unchanged word when possible."""
    import random

    letters = list(word)
    if len(set(letters)) < 2:
        return word

    shuffled = letters[:]
    for _ in range(20):
        random.shuffle(shuffled)
        candidate = "".join(shuffled)
        if candidate != word:
            return candidate

    # Guaranteed different arrangement for words with at least two distinct letters.
    return "".join(letters[1:] + letters[:1])
