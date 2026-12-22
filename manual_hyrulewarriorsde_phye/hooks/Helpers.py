from typing import Optional, Any
from BaseClasses import MultiWorld


# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the category, False to disable it, or None to use the default behavior
def before_is_category_enabled(multiworld: MultiWorld, player: int, category_name: str) -> Optional[bool]:
    from ..Items import item_name_groups
    from ..Helpers import get_option_value
    from ..Helpers import is_option_enabled

    legend_mode = get_option_value(multiworld, player, "legend_free_mode")
    adventure_mode = get_option_value(multiworld, player, "adventure_mode")
    challenge_mode = get_option_value(multiworld, player, "challenge_mode")

    if category_name == "LEGENDMODE":
        return legend_mode >= 1

    if category_name == "ADVENTUREMAP":
        return "Adventure Map" in adventure_mode

    if category_name == "GREATSEAMAP":
        return "Great Sea Map" in adventure_mode

    if category_name == "MASTERQUESTMAP":
        return "Master Quest Map" in adventure_mode

    if category_name == "MASTERWINDWAKERMAP":
        return "Master Wind Waker Map" in adventure_mode

    if category_name == "TWILIGHTMAP":
        return "Twilight Map" in adventure_mode

    if category_name == "TERMINAMAP":
        return "Termina Map" in adventure_mode

    if category_name == "KOHOLINTISLANDMAP":
        return "Koholint Island Map" in adventure_mode

    if category_name == "GRANDTRAVELSMAP":
        return "Grand Travels Map" in adventure_mode

    if category_name == "LORULEMAP":
        return "Lorule Map" in adventure_mode

    if category_name == "BATTLECHALLENGE":
        return "Battle Challenge" in challenge_mode

    if category_name == "BOSSCHALLENGE":
        return "Boss Challenge" in challenge_mode

    if category_name == "GANONSFURY":
        return "Ganon's Fury" in challenge_mode

    if category_name == "NOTGANONSFURY":
        return "Ganon's Fury" not in challenge_mode

    if category_name == "CUCCOSFURY":
        return "Cucco's Fury" in challenge_mode

    if category_name == "CHALLENGEMODE":
        return "Boss Challenge" in challenge_mode or "Ganon's Fury" in challenge_mode

    badges = get_option_value(multiworld, player, "badge_upgrades")

    if category_name == "BADGEGENERAL":
        return badges == 1
    if category_name == "BADGECHARA":
        return badges == 2

    characters = get_option_value(multiworld, player, "enabled_characters")

    if category_name == "LINK":
        return "Link" in characters

    if category_name == "IMPA":
        return "Impa" in characters

    if category_name == "SHEIK":
        return "Sheik" in characters

    if category_name == "LANA":
        return "Lana" in characters

    if category_name == "ZELDA":
        return "Zelda" in characters

    if category_name == "GANONDORF":
        return "Ganondorf" in characters

    if category_name == "DARUNIA":
        return "Darunia" in characters

    if category_name == "RUTO":
        return "Ruto" in characters

    if category_name == "AGITHA":
        return "Agitha" in characters

    if category_name == "MIDNA":
        return "Midna" in characters

    if category_name == "ZANT":
        return "Zant" in characters

    if category_name == "FI":
        return "Fi" in characters

    if category_name == "GHIRAHIM":
        return "Ghirahim" in characters

    if category_name == "CIA":
        return "Cia" in characters

    if category_name == "VOLGA":
        return "Volga" in characters

    if category_name == "WIZZRO":
        return "Wizzro" in characters

    if category_name == "TWILIMIDNA":
        return "Twili Midna" in characters

    if category_name == "YOUNGLINK":
        return "Young Link" in characters

    if category_name == "LINKLE":
        return "Linkle" in characters
    
    if category_name == "TINGLE":
        return "Tingle" in characters

    if category_name == "SKULLKID":
        return "Skull Kid" in characters

    if category_name == "TOONLINK":
        return "Toon Link" in characters

    if category_name == "TETRA":
        return "Tetra" in characters

    if category_name == "KINGDAPHNES":
        return "King Daphnes" in characters

    if category_name == "MEDLI":
        return "Medli" in characters

    if category_name == "MARIN":
        return "Marin" in characters

    if category_name == "TOONZELDA":
        return "Toon Zelda" in characters

    if category_name == "RAVIO":
        return "Ravio" in characters

    if category_name == "YUGA":
        return "Yuga" in characters

    if category_name == "NOTLINK":
        return "Link" not in characters

    if category_name == "NOTIMPA":
        return "Impa" not in characters

    if category_name == "NOTSHEIK":
        return "Sheik" not in characters

    if category_name == "NOTLANA":
        return "Lana" not in characters

    if category_name == "NOTZELDA":
        return "Zelda" not in characters

    if category_name == "NOTGANONDORF":
        return "Ganondorf" not in characters

    if category_name == "NOTDARUNIA":
        return "Darunia" not in characters

    if category_name == "NOTRUTO":
        return "Ruto" not in characters

    if category_name == "NOTAGITHA":
        return "Agitha" not in characters

    if category_name == "NOTMIDNA":
        return "Midna" not in characters

    if category_name == "NOTZANT":
        return "Zant" not in characters

    if category_name == "NOTFI":
        return "Fi" not in characters

    if category_name == "NOTGHIRAHIM":
        return "Ghirahim" not in characters

    if category_name == "NOTCIA":
        return "Cia" not in characters

    if category_name == "NOTVOLGA":
        return "Volga" not in characters

    if category_name == "NOTWIZZRO":
        return "Wizzro" not in characters

    if category_name == "NOTTWILIMIDNA":
        return "Twili Midna" not in characters

    if category_name == "NOTYOUNGLINK":
        return "Young Link" not in characters

    if category_name == "NOTLINKLE":
        return "Linkle" not in characters
    
    if category_name == "NOTTINGLE":
        return "Tingle" not in characters

    if category_name == "NOTSKULLKID":
        return "Skull Kid" not in characters

    if category_name == "NOTTOONLINK":
        return "Toon Link" not in characters

    if category_name == "NOTTETRA":
        return "Tetra" not in characters

    if category_name == "NOTKINGDAPHNES":
        return "King Daphnes" not in characters

    if category_name == "NOTMEDLI":
        return "Medli" not in characters

    if category_name == "NOTMARIN":
        return "Marin" not in characters

    if category_name == "NOTTOONZELDA":
        return "Toon Zelda" not in characters

    if category_name == "NOTRAVIO":
        return "Ravio" not in characters

    if category_name == "NOTYUGA":
        return "Yuga" not in characters

    if category_name == "CIAZELDA":
        return "Cia" in characters or "Zelda" in characters

    if category_name == "DARUTO":
        return "Darunia" in characters or "Ruto" in characters

    if category_name == "ZELDALANA":
        return "Zelda" in characters or "Lana" in characters

    if category_name == "LINKAGITHA":
        return "Link" in characters or "Agitha" in characters

    if category_name == "KINGIMPA":
        return "King Daphnes" in characters or "Impa" in characters

    if category_name == "MIDZANT":
        return "Midna" in characters or "Zant" in characters

    if category_name == "SKULLWIZZRO":
        return "Skull Kid" in characters or "Wizzro" in characters

    if category_name == "SHEIKTINGLE":
        return "Sheik" in characters or "Tingle" in characters

    if category_name == "YOUNGDARU":
        return "Young Link" in characters or "Darunia" in characters

    if category_name == "GANONCIA":
        return "Ganondorf" in characters or "Cia" in characters

    if category_name == "GANONLINK":
        return "Ganondorf" in characters or "Link" in characters

    if category_name == "CIAWIZZRO":
        return "Cia" in characters or "Wizzro" in characters

    if category_name == "MIDLANA":
        return "Midna" in characters or "Lana" in characters

    if category_name == "MIDZELDA":
        return "Midna" in characters or "Zelda" in characters

    if category_name == "ZANTLANA":
        return "Zant" in characters or "Lana" in characters

    if category_name == "LINKDARU":
        return "Link" in characters or "Darunia" in characters

    if category_name == "GHIRAFI":
        return "Ghirahim" in characters or "Fi" in characters

    if category_name == "ZANTETRA":
        return "Zant" in characters or "Tetra" in characters

    if category_name == "FINKLE":
        return "Fi" in characters or "Linkle" in characters

    if category_name == "CIMPA":
        return "Cia" in characters or "Impa" in characters

    if category_name == "TWILIZELDA":
        return "Twili Midna" in characters or "Zelda" in characters

    if category_name == "DARUWIZZ":
        return "Darunia" in characters or "Wizzro" in characters

    if category_name == "VOLANA":
        return "Volga" in characters or "Lana" in characters

    if category_name == "IMPZANT":
        return "Impa" in characters or "Zant" in characters

    if category_name == "TOONTETRA":
        return "Toon Link" in characters or "Tetra" in characters

    if category_name == "TWILISHEIK":
        return "Twili Midna" in characters or "Sheik" in characters

    if category_name == "GANONTETRA":
        return "Ganondorf" in characters or "Tetra" in characters

    if category_name == "SKULLMIDNA":
        return "Skull Kid" in characters or "Midna" in characters

    if category_name == "MIDRUTO":
        return "Midna" in characters or "Ruto" in characters

    if category_name == "YOUNGSHEIK":
        return "Young Link" in characters or "Sheik" in characters

    if category_name == "VOLKLE":
        return "Volga" in characters or "Linkle" in characters

    if category_name == "LIFI":
        return "Link" in characters or "Fi" in characters

    if category_name == "ZANGLE":
        return "Zant" in characters or "Tingle" in characters

    if category_name == "LARUTO":
        return "Lana" in characters or "Ruto" in characters

    if category_name == "ZELSHE":
        return "Zelda" in characters or "Sheik" in characters

    startchara = get_option_value(multiworld, player, "starting_character")

    if category_name == "INTROCHARA":
        return startchara == 0

    if category_name == "STARTCHARA":
        return startchara == 1

    if category_name == "ANYCHARA":
        return startchara == 2

    skulltulas = get_option_value(multiworld, player, "gold_skulltulas")

    if category_name == "SKULLTULA":
        return skulltulas >= 1

    if category_name == "HARDSKULLTULA":
        return skulltulas == 2

    rewardsmap = get_option_value(multiworld, player, "rewards_map")

    if category_name == "TRUEPARTNERS":
        return (rewardsmap == 1 and legend_mode >= 1 and skulltulas == 2) or rewardsmap == 2

    if category_name == "CHOSENBYFATE":
        return (rewardsmap == 1 and legend_mode >= 1 and skulltulas == 2) or rewardsmap == 2

    if category_name == "BOSSRUSH":
        return (rewardsmap == 1 and legend_mode >= 1 and skulltulas == 2 and "Adventure Map" in adventure_mode) or rewardsmap == 2

    if category_name == "RUNNINGTOTHERESCUE":
        return (rewardsmap == 1 and skulltulas == 2 and "Adventure Map" in adventure_mode) or rewardsmap == 2

    if category_name == "SCATTEREDSEEDS":
        return (rewardsmap == 1 and legend_mode >= 1 and skulltulas == 2 and "Great Sea Map" in adventure_mode) or rewardsmap == 2

    if category_name == "UNITY":
        return (rewardsmap == 1 and skulltulas == 2 and "Great Sea Map" in adventure_mode) or rewardsmap == 2

    if category_name == "EVILPOWER":
        return (rewardsmap == 1 and skulltulas == 2 and "Master Quest Map" in adventure_mode) or rewardsmap == 2

    if category_name == "RULERSOFTWILIGHT":
        return (rewardsmap == 1 and skulltulas == 2 and "Twilight Map" in adventure_mode) or rewardsmap == 2

    if category_name == "THEGIANTSGATHER":
        return (rewardsmap == 1 and skulltulas == 2 and "Termina Map" in adventure_mode) or rewardsmap == 2

    if category_name == "APRAYERRECEIVED":
        return (rewardsmap == 1 and skulltulas == 2 and "Master Wind Waker Map" in adventure_mode) or rewardsmap == 2

    if category_name == "THENIGHTMARECLOSESIN":
        return (rewardsmap == 1 and skulltulas == 2 and "Koholint Island Map" in adventure_mode) or rewardsmap == 2

    if category_name == "THOSEWITHTHEWIND":
        return (rewardsmap == 1 and skulltulas == 2 and "Grand Travels Map" in adventure_mode) or rewardsmap == 2

    if category_name == "GUIDEDBYCOURAGE":
        return (rewardsmap == 1 and skulltulas == 2 and "Lorule Map" in adventure_mode) or rewardsmap == 2

    if category_name == "REWARDSMAP":
        return rewardsmap >= 1

    ranks = get_option_value(multiworld, player, "ranks")

    if category_name == "BRANK":
        return ranks >= 1
    
    if category_name == "ARANK":
        return ranks == 2

    weaponlogic = is_option_enabled(multiworld, player, "logic_weapons")

    if category_name == "NOLOGICWEAPON":
        return not weaponlogic

    if category_name == "LEGENDWEAPON":
        return not weaponlogic or legend_mode >= 1

    if category_name == "ADVENTUREWEAPON":
        return not weaponlogic or "Adventure Map" in adventure_mode

    if category_name == "GREATSEAWEAPON":
        return not weaponlogic or "Great Sea Map" in adventure_mode

    if category_name == "MASTERQUESTWEAPON":
        return not weaponlogic or "Master Quest Map" in adventure_mode

    if category_name == "MASTERWINDWAKERWEAPON":
        return not weaponlogic or "Master Wind Waker Map" in adventure_mode

    if category_name == "TWILIGHTWEAPON":
        return not weaponlogic or "Twilight Map" in adventure_mode

    if category_name == "TERMINAWEAPON":
        return not weaponlogic or "Termina Map" in adventure_mode

    if category_name == "KOHOLINTISLANDWEAPON":
        return not weaponlogic or "Koholint Island Map" in adventure_mode

    if category_name == "GRANDTRAVELSWEAPON":
        return not weaponlogic or "Grand Travels Map" in adventure_mode

    if category_name == "LORULEWEAPON":
        return not weaponlogic or "Lorule Map" in adventure_mode    
    
    if category_name == "MAGICROD":
        return not weaponlogic or legend_mode >= 1 or "Great Sea Map" in adventure_mode

    if category_name == "NOTMAGICROD":
        return weaponlogic and legend_mode == 0 and "Great Sea Map" in adventure_mode

    if category_name == "GREATFAIRY":
        return not weaponlogic or any(map_name in adventure_mode for map_name in ("Adventure Map", "Great Sea Map"))

    if category_name == "NOTGREATFAIRY":
        return weaponlogic and all(map_name not in adventure_mode for map_name in ("Adventure Map", "Great Sea Map"))

    if category_name == "GAUNTLETS":
        return not weaponlogic or any(map_name in adventure_mode for map_name in ("Adventure Map", "Great Sea Map"))

    if category_name == "NOTGAUNTLETS":
        return weaponlogic and all(map_name not in adventure_mode for map_name in ("Adventure Map", "Great Sea Map"))

    if category_name == "HORSE":
        return not weaponlogic or any(map_name in adventure_mode for map_name in ("Adventure Map", "Great Sea Map"))

    if category_name == "NOTHORSE":
        return weaponlogic and all(map_name not in adventure_mode for map_name in ("Adventure Map", "Great Sea Map"))

    if category_name == "SPINNER":
        return not weaponlogic or any(map_name in adventure_mode for map_name in ("Adventure Map", "Great Sea Map"))

    if category_name == "NOTSPINNER":
        return weaponlogic and all(map_name not in adventure_mode for map_name in ("Adventure Map", "Great Sea Map"))

    if category_name == "NAGINATA":
        return not weaponlogic or any(map_name in adventure_mode for map_name in ("Adventure Map", "Great Sea Map"))

    if category_name == "NOTNAGINATA":
        return weaponlogic and all(map_name not in adventure_mode for map_name in ("Adventure Map", "Great Sea Map"))

    if category_name == "SPEAR":
        return not weaponlogic or legend_mode >= 1 or "Great Sea Map" in adventure_mode

    if category_name == "NOTSPEAR":
        return weaponlogic and legend_mode == 0 and "Great Sea Map" not in adventure_mode
    
    if category_name == "SUMMONINGGATE":
        return not weaponlogic or any(map_name in adventure_mode for map_name in ("Adventure Map", "Great Sea Map"))

    if category_name == "NOTSUMMONINGGATE":
        return weaponlogic and all(map_name not in adventure_mode for map_name in ("Adventure Map", "Great Sea Map"))
    
    if category_name == "BATON":
        return not weaponlogic or any(map_name in adventure_mode for map_name in ("Adventure Map", "Great Sea Map"))

    if category_name == "NOTBATON":
        return weaponlogic and all(map_name not in adventure_mode for map_name in ("Adventure Map", "Great Sea Map"))
    
    if category_name == "DOMINIONROD":
        return not weaponlogic or any(map_name in adventure_mode for map_name in ("Adventure Map", "Great Sea Map"))

    if category_name == "NOTDOMINIONROD":
        return weaponlogic and all(map_name not in adventure_mode for map_name in ("Adventure Map", "Great Sea Map"))
    
    if category_name == "TRIDENT":
        return not weaponlogic or any(map_name in adventure_mode for map_name in ("Adventure Map", "Great Sea Map"))

    if category_name == "NOTTRIDENT":
        return weaponlogic and all(map_name not in adventure_mode for map_name in ("Adventure Map", "Great Sea Map"))
    
    if category_name == "BOOTS":
        return not weaponlogic or any(map_name in adventure_mode for map_name in ("Adventure Map", "Koholint Island Map"))
    
    if category_name == "FREEMODE":
        return legend_mode == 2

    if category_name == "VICTORY":
        return get_option_value(multiworld, player, "goal_location") >= 1

    if category_name == "VICTORYITEM":
        return get_option_value(multiworld, player, "goal_location") >= 1

    adv_logic_item = is_option_enabled(multiworld, player, "adventure_progression_items")

    if category_name == "PROGADVENTURE":
        return adventure_mode and adv_logic_item

    if category_name == "NOTPROGADVENTURE":
        return not adv_logic_item

    progdiff = get_option_value(multiworld, player, "difficulty_modes")

    if category_name == "PROGDIFF":
        return progdiff == 1

    if category_name == "NOTPROGDIFF":
        return progdiff == 2
            
    goal_require = get_option_value(multiworld, player, "goal_requirement")

    if category_name == "Triforce Pieces":
        return goal_require == 0

    weaponslots = get_option_value(multiworld, player, "weapon_upgrades_slots")
    weaponstars = get_option_value(multiworld, player, "weapon_upgrades_stars")

    if category_name == "WEAPONSLOT":
        return weaponslots == 1

    if category_name == "WEAPONSLOTCHARA":
        return weaponslots == 2

    if category_name == "WEAPONSTAR":
        return weaponstars == 1

    if category_name == "WEAPONSTARCHARA":
        return weaponstars == 2

    return None

# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the item, False to disable it, or None to use the default behavior
def before_is_item_enabled(multiworld: MultiWorld, player: int, item:  dict[str, Any]) -> Optional[bool]:
    item_cards = {
    "Candle": ["Adventure Map", "Master Quest Map"],
    "Compass": ["Adventure Map", "Master Quest Map", "Great Sea Map", "Master Wind Waker Map", "Twilight Map", "Termina Map", "Koholint Island Map", "Grand Travels Map"],
    "Digging Mitts": ["Adventure Map", "Master Quest Map", "Twilight Map"],
    "Goddess's Harp": ["Adventure Map", "Master Quest Map"],
    "Ice Arrow": ["Adventure Map", "Master Quest Map", "Termina Map"],
    "Ladder": ["Adventure Map", "Master Quest Map"],
    "Power Bracelet": ["Adventure Map", "Master Quest Map", "Great Sea Map", "Master Wind Waker Map", "Koholint Island Map"],
    "Raft": ["Adventure Map", "Master Quest Map"],
    "Recorder": ["Adventure Map", "Master Quest Map"],
    "Water Bomb": ["Adventure Map", "Master Quest Map", "Twilight Map"],
    "Cannon": ["Great Sea Map", "Master Wind Waker Map", "Grand Travels Map"],
    "Deku Leaf": ["Great Sea Map", "Master Wind Waker Map"],
    "Hero's Bow": ["Great Sea Map", "Master Wind Waker Map"],
    "Hyoi Pear": ["Great Sea Map", "Master Wind Waker Map"],
    "Salvage Arm": ["Great Sea Map", "Master Wind Waker Map"],
    "Sea Chart": ["Great Sea Map", "Master Wind Waker Map"],
    "Wind Waker": ["Great Sea Map", "Master Wind Waker Map"],
    "Fishing Rod": ["Twilight Map", "Grand Travels Map"]
    }

    from ..Helpers import get_option_value    
    from ..Helpers import is_option_enabled
    adventure_maps = get_option_value(multiworld, player, "adventure_mode")
    adventure_item_cards = is_option_enabled(multiworld, player, "adventure_itemcards")

    item_name = item.get("name")

    if item_name in item_cards:
       required_maps = item_cards[item_name]

       return adventure_item_cards and any(map_name in adventure_maps for map_name in required_maps)

    legend_mode = get_option_value(multiworld, player, "legend_free_mode")

    if item_name == "Progressive Legend Mode":
        return legend_mode == 1
        
    return None

# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the location, False to disable it, or None to use the default behavior
def before_is_location_enabled(multiworld: MultiWorld, player: int, location:  dict[str, Any]) -> Optional[bool]:
    return None

# Use this if you want to override the default behavior of is_option_enabled
# Return True to enable the event, False to disable it, or None to use the default behavior
def before_is_event_enabled(multiworld: MultiWorld, player: int, event:  dict[str, Any]) -> Optional[bool]:
    return None
