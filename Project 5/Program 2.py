mana_pool = ["B", "R", "C", "C", "R"]
smaug_name = "Smaug, Wicked Worm"

has_black = "B" in mana_pool
has_red = "R" in mana_pool
enough_total = len(mana_pool) >= 5

if has_black and has_red and enough_total:
    print(f"You cast {smaug_name}!")
else:
    print(f"Not enough mana to cast {smaug_name}.")