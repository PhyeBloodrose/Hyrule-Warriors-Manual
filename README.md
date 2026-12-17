# How to play this Manual
This manual can be played from a Fresh File or an In-Progress File. There are yaml options for both.

This is randomized by default:
- Characters
- Weapons (excluding starting weapons as they're considered usable when the character is received), can be either progressive or specific.
- Sub-Weapons - Bombs, Hookshot and Bow and such. Required before you can tackle certain objectives/bosses/stages.
- Item Cards - You don't need to collect a Bomb item for each map, one "Bomb" item exist in the multiworld giving you access to all Bombs in all locations. The logic for actually using the item card is specific to the adventure map itself though.

## Playing the Game
In this manual the "Prologue - Armies of Ruin" will always be accessible since you are forced to play it in a new playthrough. Any locations there except for Heart Containers, Piece of Hearts and Hard Skulltula can be done at any time. You are free to use Bombs on that stage.
Without a location to do things in, there would be no sphere 1. As such that's the only free stage you can do whatever in, it also forces you to swap to another character even if you wouldn't have one at that time.

## The Goal
The Main goal of the manual is to collect 3 Triforce Pieces and then you win.

You can change how you want to goal with yaml options though!
Do you want to collect all characters? All weapons? Where do you want to goal? At any end location, or all of them?

Suggestions to goaling the manual is welcome as this game is quite open-ended.

## Manual-only Items
There are certain items that only exist within this Manual Randomizer to make sure that the game doesn't open up too easily with just one Character Enabled such as the specific Arc Items for Legend mode and the "Progressive Adventure Difficulty" items that restrict how much of the map you have access to on all Adventure Mode Maps.

The Legend Mode Arc items lock each arc behind its name if you have Free Mode Enabled as to be able to play them in a random order. For Legend Mode, it's called "Progressive Legend Mode" instead and will increase access to stages depending on the various Acts. The Prologue is always accessible either mode.

The Progressive Adventure Mode Difficulty items are based on the difficulty map found here: https://imgur.com/ciyclbX

## Adventure Mode
The first square of each Adventure Mode map is free to tackle in whatever fashion you wish. The only exception is the Great Sea Map where you get to decide if you need the hammer first or not via a Yaml Option.

Depending on which Map you enable, you may encounter stages that are in logic despite you not having played any of the disabled maps yet. Some of the harder difficulty maps require you to have done some of the easier maps. Such as unlocking weapons and/or characters. 
If you only decide to do a harder map, it will believe you have done everything to access any necessary stages in that map. Locations will be disabled as normal if you have disabled said character/weapon due to settings but it will treat those locations as free in that case allowing you to pass through them without any requirements. Be aware of that!

### Adventure Mode's Limited Character Battles
Playing Adventure Mode you will eventually encounter a Battle with a character you don't have enabled in the multiworld. 

If you can pick another character as well, then the locations will exist in the multiworld. If you can't, the locations will be disabled and you can pass through the square freely.

The logic for disabled characters share the same logic as 'logic_characters' setting for the most part. Characters you unlock at the beginning will be treated as accessible from start to allow you to freely jump into those stages with Characters you have received from the Multiworld.

Any other requirements will also be ignored if you are forced to only pick a disabled character such as sub-weapons and stages. Feel free to clear them however you want to allow you to proceed through the square if needed.

Just a small Note, if you have a Character Enabled and you can play a Limited Battle as someone else, the location will be available to you even if you haven't received the Character yet. Just immediately swap to a character you have received.

### Labeling Squares in Adventure Mode
The correct way someone would label a square would be A-16 instead of P-1. However in this manual, I'll be labeling them the latter. 

The main reason I'm doing so, is because most of the information I found online uses the awkward formating and I believe if someone gets stuck on a particular check they will have an easier time finding the specific square in question.

Another bonus is that P-1 takes less characters than A-16 for visibility purposes as a location name.

### Weapon Restricted Squares
Some squares in higher difficulty maps require you to be able to use a specific weapon. How this manual handles it is if the character is disabled and the only character you can use, then the location will be passthrough as normal. It will then be up to you to make sure you have that specific weapon just to passthrough during a run.

If the character is enabled, then the logic will check to see if you have access to that specific weapon. For starter weapons it's quite simple but for weapons you have to unlock it becomes a little more complicated. If you don't run with "no weapon logic", then if a specific weapon is inaccessible to you, then the locations will be disabled ONLY if that's the only character you can play on that square.

If you happen to be able to play another character on that square even with your character enabled, it will make sure you can reach the weapon required for that square before it is in logic. However if the weapon is unavailable due to your choice of yaml options, then it assumes you have the weapon from somewhere else just to be able to play as another character on that stage.
