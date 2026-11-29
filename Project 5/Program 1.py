mana = {
    "black": int(input("How much black mana do you have? ")),
    "red": int(input("How much red mana do you have? ")),
    "colorless": int(input("How much colorless mana do you have? ")),
}

# Smaug, Wicked Worm's mana cost ({3}{B}{R})
smaug = {
    "name": "Smaug, Wicked Worm",
    "black": 1,
    "red": 1,
    "generic": 3,
}

# Calculate total available mana and total required mana (5)
total_mana = mana["black"] + mana["red"] + mana["colorless"]
required_total = smaug["black"] + smaug["red"] + smaug["generic"]

# Check if you can cast Smaug, Wicked Worm
if mana["black"] >= smaug["black"] and mana["red"] >= smaug["red"] and total_mana >= required_total:
    print(f"You cast {smaug['name']}!")
else:
    print(f"Not enough mana to cast {smaug['name']}.")