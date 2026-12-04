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
    "Bonehoard Dracosuar": (
        "Creature. Flying, First strike. At the start of your upkeep, exile your library's top two cards so you can play them that turn; hitting at least one land creates a 3/1 red Dinosaur token, while hitting at least one nonland creates a Treasure token."
    ),
    "Last Light of Durin's Day":(
        "Enchantment.  Each time a Mountain enters your side of the board, add a quest counter; once the enchantment reaches six or more counters, you sacrifice it and put a Dragon permanent card from your hand or deck straight into play."
        "Mountaincycling. If you draw this late or need land drops, pay two generic mana and discard it to find a Mountain from your deck."    
    ), 
    "Torment of Hailfire": (
        "Sorcery. Repeat the following process X times. Each opponent loses 3 life unless that player sacrifices a nonland permanent or discards a card."
    ),
    "Command Tower": (
        "Land. Tap: Add one mana of any color in your commander's color identity."
    ),
    "Dragonskull Summit": (
        "Land. Tap: Add B or R and Dragonskull Summit enters the battlefield tapped unless you control a Mountain or a Swamp."
    ),
    "Dark Fortress": (
        "Land. Tap: add colorless mana, Tap add B or R only if this land entered this turn or you control a basic land"
    ),
    "Graven Cairns":(
        "Land. Tap add colorless mana, Tap and pay 1 R or B to dd 2 B or 2 R or 1 B and 1 R mana to your mana pool."
    ),
    "Basic Swamp": (
        "Land. Tap: Add B."
    ),
    "Basic Mountain": (
        "Land. Tap: Add R."
    ),
    "Terramorphic Expanse": (
        "Land. Sacrifice: Search your library for a basic land card, put it onto the battlefield tapped, then shuffle your library."
    ),
    "Treasure Vault": (
        "Land. Tap: Add C. 1, Tap pay 2 of any mana, Sacrifice Treasure Vault: Create Treasure tokens on how much mana you paid per 2 mana."
    ),
    "Valakut, the Molten Pinnacle": (
        "Land. Enters tapped, Tap: Add R Whenever a mountain enters the battlefield under your control, if you control at least five other Mountains, Valakut, the Molten Pinnacle deals 3 damage to any target."
    ),
    "Deflecting Swat": (
        "Instant. If you control a commander cast this spell without paying its mana cost. You may choose new targets for target spell or ability."
    ),
    "Redirect Lightning": (
        "Instant. As and additional cost to cast this spell, pay 5 life or pay 2 mana. Change the target of target spell or ability with a single target."
    ),
    "Alchemist's Talent": (
        "Enchantment. Level 1 (Base). Enters the battlefield and makes two tapped Treasure tokens. "
        "Level 2 ({1}{R}). Lets you tap and sacrifice your Treasures for two mana of a single color rather than one"
        "Level 3 ({4}{R}). Deals damage equal to a spell's mana value to every opponent whenever you cast a spell using mana from a Treasure."
    ),
    "Arcane Signet": (
        "Artifact. Tap: Add one mana of any color in your commander's color identity."
    ),
    "Crime Novelist": (
        "Creature. Whenever you sacrifice a artifcat put a +1/+1 counter on Crime Novelist and add one R."
    ),
    "Descent into  Avernus": (
        "Enchantment. On your upkeep, add two descent counters, each player creates x treasure tokens and descent into avernus deals x damage to each player where x is the number of descent counters."
    ),
    "Dragonlord's Servant": (
        "Creature. Dragon spells you cast cost 1 less to cast."
    ),
    "Generous Plunderer": (
        "Creature. Menace, Begining of your upkeep, create a treasure token. when you do target opponent creates a tapped treasure token."
        "Whenver Generous Plunderer attacks, it deals damage to defending player equal to the number of artifacts you control."
    ),
    "Glittering Stockpile": (
        "Artifact. Tap and 1 R add a stash counter."
        "Tap and sacrifice Glittering Stockpile: Add one mana of any one color for each stash counter on it."
    ),
    "Inspirintg Statuary": (
        "Artifact. Nonartifact spells you cast have improvise.  (Your artifacts can help cast those spells. Each artifact you tap after you're done activating mana abilities pays for {1}."
    ),
    "Magda, the Hoardmaster": (
        "Legendary Creature. Whenever you commit a crime crate a treasure token. This ability trigggers once per turn (Targeting oppents, anthing they control, and/or cards in thier graveyard is a crime)"
        "Sacrifive 3 treasures: create a 4/4 red scorpion dragon creature token with flying and haste. activated only as a sorcery."
    ),
    "Mana Geyser": (
        "Sorcery. Add R for each tapped land oppents control." 
    ),
    "Profesional Face-Breaker": (
        "Creature. Whenever one or more creatures you contol deal combat damage to a player, create a treasure token."
        "Sacrifice a Treasure: exile the top card of your library you may play that card this turn." 
    ),
    "Rain of Riches": (
        "Enchantment. When Rain of Riches enters the battlefield, create 2 treasure tokens.The first spell you cast each turn that mana from a Treasure was spent to cast has cascade"
        " When you cast that spell, exile cards from the top of your library until you hit a nonland card with a strictly lower mana value, cast it for free if you want, and put the rest on the bottom in a random order."
    ),
    "Rakdos Signet": (
        "Artifact. pay 1, Tap: Add B and R."
    ),
    "Revel in Riches": (
        "Enchantment. Whenever a creature an opponent controls dies, create a treasure token. At the beginning of your upkeep, if you control ten or more Treasures, you win the game."
    ),
    "Rivaz of the Claw": (
        "Creature. Tap add 2 mana in any combination of colors spend this mana only to cast Dragon creature spells. Once during each of your turns you may cast a dragon creature spell from the graveyard."
        "Whenever you cast a dragon creature spell from your graveyard it gains when this creature dies exile it."
    ),
    "Ruby Medallion": (
        "Artifact. Red spells you cast cost 1 less to cast."
    ),
    "Seething Song": (
        "Instant. Add 5 R to your mana pool."
    ),
    "Sol Ring": (
        "Artifact. Tap: 2 colorless mana ."
    ),
    "Talisman of Indulgence": (
        "Artifact. tap add one colorless, tap add B or R. Talisman of indulgence deals 1 damage to you."
    ),
    "Tempting Contract": (
        "Begining of your upkeep, each oponent may create a treasure token. If they do, you may create a trasure token."
    ),
    "The Reaver Cleaver": (
        "Legendary Artifact. Equipped creature gets +1/+1 and has trample. Whenever this deals combat damage, create that many treasure tokens. Equip 3"
    ),
    "There and Back Again": (
        "Chapter I. Up to one target creature can't block for as long as you control this Saga, and the Ring tempts you."
        "Chapter II. Search your library for a Mountain card (including nonbasic Mountains like shock lands or duals), put it onto the battlefield untapped, then shuffle."
        "Chapter III. Create Smaug, a legendary 6/6 red Dragon creature token with flying, haste, and When Smaug dies, create fourteen Treasure tokens."
    ),
    "Thought Vessel": (
        "Artifact. You have no maximum hand size. Tap: Add one colorless mana."
    ),
    "Treasure Nabber": (
        "Creature. Whenever an opponent taps an artifact for mana, gain control of that artifact until end of your next turn."
    ),
    "Xorn": (
        "Creature. If you would create one or more treasure tokens instead create thos tokens plus an additonal token."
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