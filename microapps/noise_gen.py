import noise
LIGHT_BLUE = "\033[38;2;85;200;255m"
GREY       = "\033[38;2;128;128;128m"
WHITE      = "\033[38;2;255;255;255m"
SAND_YELLOW = "\033[38;2;220;198;138m"
GREEN = "\033[38;2;50;180;50m"
DARK_BLUE  = "\033[38;2;0;4;117m"
RESET = "\033[0m"

def generate(seed, size):
    for y in range(48):
        for x in range(128):
            val = noise.pnoise2(
                x * 0.05,
                y * 0.05,
                octaves = 4,
                base = seed
            )
            if val < -0.25:
                print(DARK_BLUE + "@" + RESET, end="") # deep ocean
            elif val < -0.15:
                print(LIGHT_BLUE + "@" + RESET, end="") # shallow ocean
            elif val < -0.1:
                print(SAND_YELLOW + "#" + RESET, end="") # beach
            elif val < 0.1:
                print(GREEN + "#" + RESET, end="") # grass
            elif val < 0.25:
                print(GREY + "A" + RESET, end="") # low hill
            else:
                print(WHITE + "A" + RESET, end="") # tall hill
        print()