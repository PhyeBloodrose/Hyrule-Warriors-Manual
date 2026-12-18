# Object classes from AP that represent different types of options that you can create
from Options import Option, FreeText, NumericOption, Toggle, DefaultOnToggle, Choice, TextChoice, Range, NamedRange, OptionGroup, PerGameCommonOptions
# These helper methods allow you to determine if an option has been set, or what its value is, for any player in the multiworld
from ..Helpers import is_option_enabled, get_option_value
from typing import Type, Any


####################################################################
# NOTE: At the time that options are created, Manual has no concept of the multiworld or its own world.
#       Options are defined before the world is even created.
#
# Example of creating your own option:
#
#   class MakeThePlayerOP(Toggle):
#       """Should the player be overpowered? Probably not, but you can choose for this to do... something!"""
#       display_name = "Make me OP"
#
#   options["make_op"] = MakeThePlayerOP
#
#
# Then, to see if the option is set, you can call is_option_enabled or get_option_value.
#####################################################################
from Options import OptionSet
from ..Items import item_name_groups

class EnabledCharacters(OptionSet):
    """Characters which will be enabled in this playthrough. If none are chosen, Link will be automatically enabled.\n NOTE: Disabling a Character may still require you to play the specific character in Legend Mode, it will only disable its specific locations/checks. For Adventure Mode, it depends on the 'logic_characters' option, since some of them can be done by swapping to a different character even if you have to pick the disabled character initially."""
    display_name = "Enabled Characters"
    valid_keys = item_name_groups["Characters"]
    default = frozenset(valid_keys)

class EnabledAdventureMaps(OptionSet):
    """Which Adventure Maps you wish to have enabled in this playthrough."""
    display_name = "Enabled Adventure Maps"
    valid_keys = ["Adventure Map", "Great Sea Map", "Master Quest Map", "Master Wind Waker Map", "Twilight Map", "Termina Map", "Koholint Island Map", "Grand Travels Map", "Lorule Map"]
    default = frozenset(valid_keys)

class EnabledChallengeModes(OptionSet):
    """Which Challenge Modes you wish to have enabled in this playthrough."""
    display_name = "Enabled Challenge Modes"
    valid_keys = ["Battle Challenge", "Boss Challenge", "Ganon's Fury", "Cucco's Fury"]
    default = frozenset(valid_keys)

# This is called before any manual options are defined, in case you want to define your own with a clean slate or let Manual define over them
def before_options_defined(options: dict[str, Type[Option[Any]]]) -> dict[str, Type[Option[Any]]]:
    options["enabled_characters"] = EnabledCharacters
    options["adventure_mode"] = EnabledAdventureMaps
    options["challenge_mode"] = EnabledChallengeModes
    return options

# This is called after any manual options are defined, in case you want to see what options are defined or want to modify the defined options
def after_options_defined(options: Type[PerGameCommonOptions]):
    # To access a modifiable version of options check the dict in options.type_hints
    # For example if you want to change DLC_enabled's display name you would do:
    # options.type_hints["DLC_enabled"].display_name = "New Display Name"

    #  Here's an example on how to add your aliases to the generated goal
    # options.type_hints['goal'].aliases.update({"example": 0, "second_alias": 1})
    # options.type_hints['goal'].options.update({"example": 0, "second_alias": 1})  #for an alias to be valid it must also be in options

    pass

# Use this Hook if you want to add your Option to an Option group (existing or not)
def before_option_groups_created(groups: dict[str, list[Type[Option[Any]]]]) -> dict[str, list[Type[Option[Any]]]]:
    # Uses the format groups['GroupName'] = [TotalCharactersToWinWith]
    groups['Character Options'] += [EnabledCharacters]
    groups['Game Mode Options'] += [EnabledAdventureMaps]
    groups['Game Mode Options'] += [EnabledChallengeModes]
    return groups

def after_option_groups_created(groups: list[OptionGroup]) -> list[OptionGroup]:
    return groups
