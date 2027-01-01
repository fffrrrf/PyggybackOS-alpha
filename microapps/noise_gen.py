import noise
import random
LIGHT_BLUE     = "\033[38;2;85;200;255m"
WARM_BLUE      = "\033[38;2;45;175;210m"
COLD_BLUE      = "\033[38;2;100;190;225m"
GREY           = "\033[38;2;128;128;128m"
WHITE          = "\033[38;2;255;255;255m"
SAND_YELLOW    = "\033[38;2;220;198;138m"
YELLOW         = "\033[38;2;230;198;105m"
GREEN          = "\033[38;2;50;180;50m"
DARK_BLUE      = "\033[38;2;0;4;117m"
MID_BLUE       = "\033[38;2;0;75;115m"
WARM_MID       = "\033[38;2;0;45;100m"
ORANGE         = "\033[38;2;255;183;0m"
LIGHT_GREEN    = "\033[38;2;115;255;145m"
TROPICAL       = "\033[38;2;139;195;74m"
TROPICAL_RAIN  = "\033[38;2;8;120;48m"
COLD_GREEN     = "\033[38;2;56;107;69m"
DARK_GREY      = "\033[38;2;0;0;0m"
RESET          = "\033[0m"


def generate(seed, size, tempseed, othertempseed):
    cold =0
    cool=0
    mild=0
    warm=0
    hot=0
    cold_deep_ocean=0
    normal_deep_ocean=0
    warm_deep_ocean=0
    cold_shallow_ocean=0
    normal_shallow_ocean=0
    warm_shallow_ocean=0
    stony_shore=0
    beach=0
    tundra=0
    boreal_forest=0
    snowy_plains=0
    normal_grass=0
    temperate_forest=0
    tropical_rainforest=0
    savanna=0
    desert=0
    hill=0
    snowy_mountain=0
    mountain=0
    deep_ocean=0
    shallow_ocean=0
    land=0
    hills=0
    for y in range(size):
        for x in range(170):
            if seed > 2**32-1 or seed < (2**32 * -1) + 1:
                seed = 0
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
            humid = noise.pnoise2(
                x * 0.035,
                y * 0.035,
                octaves = 3,
                persistence = 0.5,
                lacunarity = 2.0,
                base = othertempseed
                )
            temperature_c = temperature * 100 + 15
            humidity = max(0, min(100, humid * 100 + 50))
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
                deep_ocean+=1
                if temperature_c <= 5:
                    print(MID_BLUE + "@" + RESET, end="") # cold deep ocean
                    cold_deep_ocean+=1
                elif temperature_c <= 20:
                    print(DARK_BLUE + "@" + RESET, end="") # normal deep ocean
                    normal_deep_ocean+=1
                else:
                    print(WARM_MID + "@" + RESET, end="") # warm deep ocean
                    warm_deep_ocean+=1
            elif val < -0.15:
                shallow_ocean+=1
                if temperature_c <= 5:
                    print(COLD_BLUE + "@" + RESET, end="") # cold shallow ocean
                    cold_shallow_ocean+=1
                elif temperature_c <= 20:
                    print(LIGHT_BLUE + "@" + RESET, end="") # normal shallow ocean
                    normal_shallow_ocean+=1
                else:
                    print(WARM_BLUE + "@" + RESET, end="") # warm shallow ocean
                    warm_shallow_ocean+=1
            elif val < -0.1:
                land+=1
                if temperature_c <= 5:
                    print(GREY + "#" + RESET, end="") # stony shore
                    stony_shore+=1
                else:
                    print(SAND_YELLOW + "#" + RESET, end="") # beach
                    beach+=1
            elif val < 0.1:
                land+=1
                if temperature_c <= 5:
                    if humidity <= 50:
                        print(LIGHT_GREEN + "#" + RESET, end="") # tundra
                        tundra+=1
                    elif humidity <= 75:
                        print(COLD_GREEN + "Y" + RESET, end="") # borael forest (spruce for those that dont know(i was one that didnt know))
                        boreal_forest+=1
                    else:
                        print(WHITE + "#" + RESET, end="") # snowy plains
                        snowy_plains+=1
                elif temperature_c <= 22.5:
                    if humidity <= 60:
                        print(GREEN + "#" + RESET, end="") # normal grass
                        normal_grass+=1
                    elif humidity <= 70:
                        print(TROPICAL + "Y" + RESET, end="") # temperate forest
                        temperate_forest+=1
                    else:
                        print(TROPICAL_RAIN + "Y" + RESET, end="") # tropical rainforest
                        tropical_rainforest+=1
                else:
                    if humidity <= 60:
                        print(ORANGE + "#" + RESET, end="") # savanna
                        savanna+=1
                    else:
                        print(YELLOW + "#" + RESET, end="") # desert
                        desert+=1
            elif val < 0.25:
                hill+=1
                print(GREY + "A" + RESET, end="") # hill
                hill+=1
            else:
                hill+=1
                if temperature_c >= 17:
                    print(RESET + "A" + RESET, end="") # mountain with no snow
                    mountain+=1
                else:
                    print(WHITE + "A" + RESET, end="") # mountain with snow
                    snowy_mountain+=1
        print()
    total = cold + cool + mild + warm + hot
    btotal = cold_deep_ocean+normal_deep_ocean+warm_deep_ocean+cold_shallow_ocean+normal_shallow_ocean+warm_shallow_ocean+beach+stony_shore+tundra+boreal_forest+snowy_plains+normal_grass+temperate_forest+tropical_rainforest+savanna+desert+hill+mountain+snowy_mountain
    ltotal = deep_ocean+shallow_ocean+land+hills
    print("\nTemperature distribution:")
    for name, count in [
        ("Freezing", cold),
        ("Cool", cool),
        ("Mild", mild),
        ("Warm", warm),
        ("Hot", hot)
    ]:
        print(f"{name}: {count} ({count / total * 100:.1f}%)")
    print("\nBiome distribution:")
    for name, count in [
        ("Cold Deep Ocean", cold_deep_ocean),
        ("Normal Deep Ocean", normal_deep_ocean),
        ("Warm Deep Ocean", warm_deep_ocean),
        ("Cold Shallow Ocean", cold_shallow_ocean),
        ("Normal Shallow Ocean", normal_shallow_ocean),
        ("Warm Shallow Ocean", warm_shallow_ocean),
        ("Stony Shore", stony_shore),
        ("Beach", beach),
        ("Tundra", tundra),
        ("Boreal (Spruce) Forest", boreal_forest),
        ("Snowy Plains", snowy_plains),
        ("Normal Grass", normal_grass),
        ("Temperate Forest", temperate_forest),
        ("Tropical Rainforest", tropical_rainforest),
        ("Savanna", savanna),
        ("Desert", desert),
        ("Hill", hill),
        ("Mountain", mountain),
        ("Snowy Mountain", snowy_mountain)
    ]:
        print(f"{name}: {count} ({count / btotal * 100:.1f}%)")
    print("\nLand distribution:")
    for name, count in [
        ("Deep Ocean", deep_ocean),
        ("Shallow Ocean", shallow_ocean),
        ("Land", land),
        ("Hill/Mountain", hill)
    ]:
        print(f"{name}: {count} ({count / ltotal * 100:.1f}%)")
