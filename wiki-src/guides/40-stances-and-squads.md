# Stances and squads

Drafted ninja can be given a combat stance, a whole squad can focus one enemy, groups can march in formation, guards can stand duty and walk patrols, and medical ninja look after the fallen on their own. None of it ever cuts into a technique being cast, a combo or a move order of yours. An attack you order goes on: a ninja on a stance only adds techniques to it.

@@summary Give drafted ninja a combat stance, mark a priority target, march in formation, set guard posts and patrols, and let medical ninja tend the fallen. Ninja on a stance cast while they fight, and with Auto combat they fight entirely by themselves. Badly hurt pawns fall back on their own.

For guard detection, vision cones and sneaking, see the optional [Tactical Sight add-on](tactical-sight.html).

## Ninja orders
A selected ninja shows one **Ninja orders** button instead of a row of NFRP buttons. It opens a small ring at the mouse with **Combo**, **Kit**, **Sidearm**, **Throw tool**, **Formation**, **Fall back**, **Guard post** and **Stance**; each slice shows its current value, or "mixed" when the selected pawns differ. **Stance** and **Mark as priority** also stay on the bar. Esc closes the ring. Only NFRP's own buttons are grouped: vanilla, World of Naruto and other mods' buttons stay where they are. To get the separate buttons back, turn off **Group NFRP orders into one button** (settings › Combat › Ninja orders).

## Combat stances
Select drafted ninja and use the **Stance** button.

| Stance | Prefers | Moves |
|---|---|---|
| Default | your orders, as before (with [Auto combat](#auto-combat) on, it picks its techniques itself) | only when you say |
| Vanguard | taijutsu and melee techniques that build up the enemy's break meter | throws its ranged techniques on the way in, and closes in on the priority target or the nearest enemy |
| Support | frees friends from genjutsu, heals and buffs first, then control | steps back when an enemy gets close, walks up to a friend caught in a genjutsu |
| Assassin | the priority target, enemy ninja and Bingo Book names; avoids area techniques | slips out of sight and waits |
| Sealer | binds, stuns and seals | keeps a sensible distance |
| Barrage | ranged and area ninjutsu, as often as chakra and cooldowns allow; keeps about 10% chakra unless the target is broken or marked; holds back big area techniques when an ally stands next to the enemy | stays at the best range of its techniques, steps back when an enemy comes within about 6 cells, prefers cover |

**Ambush:** an Assassin who has been out of every enemy's sight for about 5 seconds is *ambush ready*: the first strike hits truer and harder. The edge fades a few seconds after it is spotted.

## Casting in a fight
A drafted ninja on a stance uses techniques by itself: while it stands and waits, while it attacks, and on the way to an enemy.

- **Your order goes on.** Tell a ninja to attack: it stops for the cast, then goes back to the attack. A plain move order is never interrupted.
- **An enemy right in front of it** doesn't stop it from casting. Only techniques that are shot like a weapon can't be used on somebody that close.
- **Genjutsu:** ninja on a stance also use area genjutsu such as Kasumi (Haze) and Kyōbu no Jutsu (Mad Dance), and never put the same enemy under the same one twice.
- **Dispels:** a ninja who knows Kai or another dispel frees friends, and itself. Support does this before anything else. The others do it for somebody who is out of the fight.
- **Jinchūriki** put their chakra cloak on when outnumbered two to one or below half health, and take it off after the fight. It needs 20% chakra. A cloak you put on yourself stays on.

**What they won't do by themselves:**
- the Eight Gates, forbidden techniques, or anything that kills its user: that stays your decision
- wake a sleeping mechanoid, or attack an enemy you can't see
- hit a friend with an area technique, unless it catches more than three times as many enemies

They also avoid wide techniques close to your own walls.

If a technique comes to nothing, for example because the target walked out of sight, the ninja does something else for five seconds. **Vanguard** walks on for a moment after each technique, until it stands next to the enemy.

## Boosts before the fight
With [Auto combat](#auto-combat) on, a ninja strengthens itself as soon as it sees an enemy within 40 cells: armour, rage, chakra blades and so on. Enemy ninja do the same.

- **Two at most** in about 40 seconds, the strongest first, and half of its chakra stays for attacks. Eyes and other techniques you switch on don't count.
- **Shields, ready stances and short boosts** (under 20 seconds) wait until the enemy is within 18 cells.
- **Last resorts** wait until the ninja is below half health with an enemy near: Last Stand, Hibernation, Rebirth Seal, Absolute Boundary, Hundred-fold Seal and Burst of Vigor.
- **Never by themselves:** the Eight Gates, forbidden techniques, disguises, hiding techniques, One-art Focus and Tree Climbing.
- **Curse seal and Seishingan:** enemies use them, your ninja only when you say so.

## Auto combat
Draft everybody and watch: with **Auto combat** on, every drafted ninja fights with techniques, also those on the Default stance, and goes after enemies by itself. It is **off by default**. Turn it on in the menu of the **Stance** button or in the mod settings.

- **On the Default stance** a ninja fights by what it knows. With mostly ranged techniques it keeps its distance, with mostly close ones it goes in, and one who only knows healing and support stays back and helps. The **Stance** button shows which one it is, for example "auto: Barrage". A stance you choose yourself always stays.
- Default ninja with a gun or a bow take range. Vanguard closes in, or takes range with such a weapon. Barrage and Sealer go as far as their range. Support and Assassin stay with the others.
- A ninja below 35% health, or one who knows no attack, stays where it is.

**Which enemies they go after:**

| Distance | Who |
|---|---|
| up to 30 cells | any awake enemy |
| 30 to 60 cells | only enemies who are attacking |
| more than 60 cells | only attackers at your home area (within 12 cells) or near another colonist (within 20 cells) |

Enemies who flee, besiege you or are still gathering don't count as attacking, so nobody runs across the map after them.

## Priority target
Right-click an enemy with your pawns selected and choose **Mark … as priority**, or select the enemy and press **Mark as priority**. A red ring marks it. Stances aim at it and any drafted pawn whose weapon reaches it fires at it. It clears when the enemy goes down.

## Formations
Select two or more drafted pawns and use **Formation**: wedge, diamond, line or ring. A genin team's sensei leads if the team is selected; otherwise the first pawn you picked. Move the leader and the others keep their places. Pawns holding their place in a fight get the **team in sync** bonus. A place that would be behind a wall moves to the nearest cell the leader can see and reach.

## Guard posts and patrols
Build a **guard post** and **patrol markers** from the Security tab. Give a post and its markers the same colour to make a route, and number the stops. Turn on the **Guard** work type for the pawns who should stand watch (it starts off for everyone).

A guard takes the first post of the route, faces the way you set, waits there, then walks to the next stop. With **hold fire** on, the guard waits until an enemy steps inside the post's ring, then attacks with a technique or a weapon and goes back on duty afterwards. Use **Draw hold-fire area** on the post to drag extra cells (a doorway, a bridge): an enemy inside them counts too. **Clear area** removes it. Assassin-stance guards build up the ambush bonus while they wait unseen.

## Medical ninja
A drafted ninja who knows a healing technique heals downed allies when no enemy is close. With no heal ready, they carry the fallen to a bed, or tend them on the spot.

## Wounded retreat
A badly hurt pawn falls back instead of fighting to the death. Its **condition** is the worst of its overall health, pain, blood loss and any vital part about to give out.

Each colonist has a **Fall back** button:

| Setting | Falls back at about |
|---|---|
| Off | never |
| Cautious | 60% condition |
| Normal (default) | 40% |
| Last stand | 20% |

Stances shift the point: Vanguard holds on 10% longer, Support, Sealer and Barrage leave 10% sooner, Assassin 5% sooner.

- **Where to:** a free bed (a medical bed first) well away from the fight, otherwise a covered cell out of the enemy's sight, behind friends, reached without running past the enemy. The pawn calls "Falling back!" and runs.
- **Never:** in the middle of a technique or combo (it waits for it to end), while broken, when an equally fast enemy is right beside it (cornered), or when nowhere is safe. Then it fights on.
- **Back in the fight:** once it has healed 15% above its fall-back point. A drafted pawn stays drafted where it is. In cover it tends its own wounds if it can.
- **Your orders win:** give the pawn any order and it won't fall back for the next 10 seconds.
- **Allies and enemies** fall back too. Badly hurt enemies run for the edge of the map, and an enemy ninja who gets away can come back as a [rival](fame-bingo-book-and-rivals.html).
- Falling back is not fleeing: it costs no fame.

## Settings
In the mod settings, under **Wounded retreat**: the master switch, colonists, allies and enemies separately, colonist messages, and the default fall-back point. If Rules of Engagement is loaded, it decides when your colonists fall back unless you set a pawn's own button.

In the mod settings, under **Stances and squads**: combat stances, casting while attacking, the jinchūriki cloak, freeing friends from genjutsu, priority target, formations, guard posts and patrols, and the medic rule can each be switched off. **Auto combat** is switched on here too.

If **Rules of Engagement** is in your mod list, it handles movement, priority targets, formations, guards and medics; NFRP stands those parts down. That mod does the walking, and stances choose which techniques your ninja use, also while it makes them attack.
