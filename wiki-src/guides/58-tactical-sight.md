# Tactical Sight and stealth
Sneak past a guard, follow a scent trail or use a sensor to find an enemy behind cover. **NFRP World - Tactical Sight** is a separate, optional add-on for RimWorld 1.7.

@@summary Draft a colonist, switch on Tactical sight for this map, then select a drafted ninja and press Sneak. Use Sight options to choose how much of the battlefield you see.

## Getting started

Install the add-on alongside NFRP World. Load Harmony, Taran Magic Framework, World of Naruto and NFRP World in that order, then enable **NFRP World - Tactical Sight**. You need a version of NFRP World that includes the Inuzuka overhaul.

@@mock tactical

- **Tactical sight** starts off on each map. Any drafted player-controlled colonist can switch it on.
- **Sight options** appears once the system is on. Choose a display mode, toggle vision cones or enemy sneaking, and set how often detection updates.
- **Sneak** appears for drafted ninja. Select one ninja at a time. Sneaking reduces movement speed to **70%**. Attacking or undrafting ends it.

## Passing a guard

Take the shaded route along a wall. Wait for the guard to turn, cross behind them, then stop under vegetation. Facing, distance, light, movement and the observer’s sight all matter. A guard with low-light vision can spot you more easily in darkness.

Watch the label on **Sneak**. It progresses from **Hidden** through **Suspected** and **Located** to **Spotted**. The indicator only reports observers your side knows about. A nearby unseen guard can still catch you.

If spotted, break sight behind a wall or use a thick screen of smoke. A guard may search your last known position. Change direction while out of view. Toggling Sneak beside an alert guard won’t erase their sighting.

## Tracking by scent

Cast **Tsuyoi Hana (Strong Nose)** to find a recent hostile scent within **20 cells** of your ninja or a bonded dog within **12 cells** of the ninja. A dog on the far side of a wall can pick up a trail you would otherwise miss.

- **Green** marks the latest local print. Learn **Tracking** to see earlier nearby prints from the same target in **yellow**. The display lasts seven seconds.
- Ordinary prints last **30 seconds** in dry weather or **10 seconds** in rain. Blood scent lasts three times as long. Sampling the target in water clears its trail.
- A print shows where the enemy was. Check the next corner before committing to an attack.

## Sensing through cover

A noise gives listeners an approximate area to investigate. Chakra sensors can pick up a chakra pulse. Suppressing chakra still leaves sound and scent. Active Byakugan can locate a target behind cover, and Tremorsense can pick up nearby movement on connected ground.

Knowing a location does not give a clear shot through a wall. A technique that can legally target the ground can still hit a hidden enemy in its area.

## Display and performance

| Sight options | What changes |
| --- | --- |
| Targeting only | Keep enemies visible while detection rules govern combat. Start here if another mod draws fog. |
| Hide unseen enemies | Hide enemy pawns your side cannot see and prevent ordinary selection. |
| Fog of war | Also dim terrain outside current vision. Previously explored terrain stays explored. |

**Light** checks every 20 ticks, **Balanced** every 12 and **Full** every 6. Try Light during large raids. Enemy sneaking and vision cones have their own switches.

## Saves and troubleshooting

Settings, sneaking, scent prints and guard memories persist on the map. Turning Tactical sight off clears active stealth and tracking history. Before removing the add-on, switch it off on each map and save a separate copy.

If the eye button is missing, check the add-on in the Mods menu, then select a single drafted colonist. If you see the eye and gear but no Sneak button, check that you selected a ninja. Other mods may draw their own labels or targeting overlays.

In developer mode, open **NFRP World → Inspect tactical sight** and click a pawn to check its stealth status, how many observers have identified it and any recent signals.

See also [Stances and squads](stances-and-squads.html) and [Beast and skill arts](beast-and-skill-arts.html).
