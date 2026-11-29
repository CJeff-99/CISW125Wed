mana = {
    "black": 2,
    "red": 2,
    "colorless": 2,
}

# Smaug, Wicked Worm's mana cost ({3}{B}{R})
smaug = {
    "name": "Smaug, Wicked Worm",
    "black": 1,
    "red": 1,
    "generic": 3,
}

# Check if you have enough black, red, and total mana (5 total)
total_mana = mana["black"] + mana["red"] + mana["colorless"]

if mana["black"] >= smaug["black"] and mana["red"] >= smaug["red"] and total_mana >= 5:
    print(f"You cast {smaug['name']}!")
else:
    print(f"Not enough mana to cast {smaug['name']}.")