import noise
import random
LIGHT_BLUE  = "\033[38;2;85;200;255m"
WARM_BLUE   = "\033[38;2;45;175;210m"
COLD_BLUE   = "\033[38;2;100;190;225m"
GREY        = "\033[38;2;128;128;128m"
WHITE       = "\033[38;2;255;255;255m"
SAND_YELLOW = "\033[38;2;220;198;138m"
YELLOW      = "\033[38;2;230;198;105m"
GREEN       = "\033[38;2;50;180;50m"
DARK_BLUE   = "\033[38;2;0;4;117m"
MID_BLUE    = "\033[38;2;0;75;115m"
WARM_MID    = "\033[38;2;0;45;100m"
ORANGE      = "\033[38;2;255;183;0m"
LIGHT_GREEN = "\033[38;2;115;255;145m"
RESET       = "\033[0m"


def generate(seed, size, tempseed):
    cold =0
    cool=0
    mild=0
    warm=0
    hot=0
    for y in range(48):
        for x in range(128):
            val = noise.pnoise2(
                x * 0.05,
                y * 0.05,
                octaves = 4,
                base = seed
            )
            temperature = noise.pnoise2(
                x * 0.035,
                y * 0.035,
                octaves = 3,
                persistence = 0.5,
                lacunarity = 2.0,
                base = tempseed
            )
            temperature_c = temperature * 60 + 15
            if temperature_c < 0:
                cold += 1
            elif temperature_c < 10:
                cool += 1
            elif temperature_c < 20:
                mild += 1
            elif temperature_c < 30:
                warm += 1
            else:
                hot += 1
            if val < -0.25:
                if temperature_c <= 5:
                    print(MID_BLUE + "@" + RESET, end="") # cold deep ocean
                elif temperature_c <= 20:
                    print(DARK_BLUE + "@" + RESET, end="") # normal deep ocean
                else:
                    print(WARM_MID + "@" + RESET, end="") # warm deep ocean
            elif val < -0.15:
                if temperature_c <= 5:
                    print(COLD_BLUE + "@" + RESET, end="") # cold shallow ocean
                elif temperature_c <= 20:
                    print(LIGHT_BLUE + "@" + RESET, end="") # normal shallow ocean
                else:
                    print(WARM_BLUE + "@" + RESET, end="") # warm shallow ocean
            elif val < -0.1:
                print(SAND_YELLOW + "#" + RESET, end="") # beach
            elif val < 0.1:
                if temperature_c <= 5:
                    print(LIGHT_GREEN + "#" + RESET, end="") # tundra
                elif temperature_c <= 22.5:
                    print(GREEN + "#" + RESET, end="") # normal grass
                elif temperature_c <= 27:
                    print(ORANGE + "#" + RESET, end="") # savanna
                else:
                    print(YELLOW + "#" + RESET, end="") # desert
            elif val < 0.25:
                print(GREY + "A" + RESET, end="") # low hill
            else:
                print(WHITE + "A" + RESET, end="") # tall hill
        print()
    total = cold + cool + mild + warm + hot

    print("\nTemperature distribution:")
    for name, count in [
        ("Freezing", cold),
        ("Cool", cool),
        ("Mild", mild),
        ("Warm", warm),
        ("Hot", hot)
    ]:
        print(f"{name}: {count} ({count / total * 100:.1f}%)")