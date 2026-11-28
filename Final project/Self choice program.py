print("Would you like to see the details of a specific card from the My Greed deck?")
deck = {
    "Smaug, Wicked Worm": (
        "Legnedary Creature. Flying. Enters with tapped Treasures equal to opponents' artifacts. "
        "Whenever you cast a spell using Treasure mana, draw a card and lose 1 life."
    ),
    "Ancient Brass Dragon": (
        "Creature. Flying. When it deals combat damage to a player, roll a d20 and return "
        "creatures from any graveyards to your battlefield with total mana value <= your roll."
    ),
    "Ancient Copper Dragon": (
        "Creature. Flying. Whenever this creature deals combat damage to a player, roll a d20. "
        "You create a number of Treasure tokens equal to the result."
    ),
    "Cavern Hoard Dragon": (
        "Creature. Costs X less where X is the highest artifact count on one opponent. "
        "Flying, trample, haste. Combat damage to a player makes Treasures equal to their artifacts."
    ),
    "Decadent Dragon": (
        "Creature. Flying, trample. Creates a Treasure when it attacks. "
        "Adventure (2B Instant): Exile top two cards of target opponent's library face down; you may look and play them."
    ),
    "Ganax, Astral Hunter": (
        "Legendary Creature. Flying, When Ganax or another dragon enters the battlefield under your control, create a Treasure token. "
    ),
    "Goldlust Triad": (
        "Creature. Flying, myriad. Whenever this creature deals combat damage to a player, "
        "create a Treasure token"
    ),
    "Goldspan Dragon": (
        "Creature. Flying, haste. Whenever this creature attacks or becomes the target of a spell, create a Treasure token. "
        "Treasure tokens you control have 'Sacrifice this artifact: Add two mana of any color.'"
    ),
    "Smaug the Inpenetrable": (
        "Flying, indestructible, haste. Whenever Smaug is dealt noncombat damage, create that many Treasure tokens."
    ),
    "Smaug the Magnificent": (
        "Creature. Flying, haste. Whenever Smaug attacks, deal damage equal to the number of Treasures you control to any target. "
        "Beginning of your upkeep, create a Treasure token."
    ),
    "Terror of the peaks": (
        "Flying. Spells opponents cast targeting it cost 3 more life to cast. "
        "Whenever another creature enters under your control, it deals damage equal to that creature's power to any target."
    ),
    "Crackle with Power": (
        "Sorcery. Deals five times X damage to each of up to X targets. "
    ),
    "Ingenious Artillerist": (
        "Creature. Whenever one or more artifacts enter the battlefield under your control, deal that much damage to each opponent."
    ),
    "Ojer Axonil, Deepest Might": (
        "Creature. Trample. If a red source you control would deal noncombat "
        "damage less than Ojer Axonil's power to an opponent, it deals damage equal to its power instead. "
        "When Ojer Axonil dies, return it to the battlefield tapped and transformed. "
        "// Back - Temple of Power: Land. Tap: Add R. 2R, Tap: Transform back into Ojer Axonil "
        "(only as a sorcery and only if red sources you controlled dealt 4+ noncombat damage this turn)."
    ),
    "Reckless Fireweaver": (
        "Creature. Whenever you cast an artifact spell, Reckless Fireweaver deals 1 damage to each opponent."
    ),
    "Twinflame Tyrant": (
        "Creature. Flying. If a source you control would deal damage to an opponent or permanent, it deals double that damage instead. "
    ),
    "Disciple of the Vault": (
        "Creature. Whenever an artifact is put into a graveyard from the battlefield, you may have target opponent lose 1 life."
    ),
    "Mirkwood Bats": (
        "Creature. Flying. Whenever you create or sacrifice a token, each opponent loses 1 life."
    ),
    "Black Market Connections": (
        "Enchantment. At the beginning of your precombat main phase, choose one or more."
        " Create a treasure token you lose 1 life."
        " Draw a card lose 2 life."
        " Create a 3/2 colorless shapeshifter creature token with changleing lose 3 life."
    ),
    "Bolas's Citadel": (
        "Legendary Artifact. You may look at the top card of your library any time. "
        "You may play the top card of your library. If you cast a spell this way, pay life equal to its mana cost rather than pay its mana cost."
        "Tap: Sacrifice ten nonland permanents: each opponent loses 10 life."
    ),
    "Hedron Detonator": (
        "Creature. Whenever a artifact enters the battlefield under your control, Hedron Detonator deals 1 damage to target opponent."
        "Tap: Sacrifice 2 artifacts: Exil top card of library. you may play that card this turn."
    ),
    "Phyrexian Arena": (
        "Enchantment. At the beginning of your upkeep, you draw an a card and lose 1 life." 
    ),

}
while True:
    card_name = input("Enter a card name (or 'exit' to quit): ")
    search_key = card_name.lower()
    if search_key == 'exit':
        break

    matching_card = next(
        (name for name in deck if name.lower() == search_key),
        None
    )
    if matching_card:
        print(f"{matching_card}: {deck[matching_card]}")
    else:
        print("Card not found in the deck.")


#Used ai to shorten the descriptions of the cards in the deck to make them easier to read and to shorten the code.