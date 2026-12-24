# Puppetry and human puppets
Build a puppet, fit its mechanisms, and keep it working through battles. NFRP World includes a workshop designer, control roster and preserved human puppets.

@@summary Puppetry is part of NFRP World, with no separate add-on. Take Puppeteer, learn B-class Advanced Puppet Construction, then design frames at the Puppet Workshop. The designer shows who can build a design. In a fight, a switch on the Puppeteer brings puppets out when you draft, and the chakra threads keep them in range.

## Getting started

- Take **Puppeteer** in the Ninja build's **Miscellaneous** section. It trades a mastery, like the other miscellaneous professions.
- Research **puppet making**, build a **Puppet Workshop**, and learn **Puppet Technique**.
- Normal workshop bills for Crow, Black Ant and Salamander remain available. See [the Puppeteer profession](professions.html#puppeteer).
- Select the workshop and press **Puppet designer**. Designed frames need **B-class Advanced Puppet Construction**, plus **Crafting 8–20**, depending on construction quality, to work their bills. Advanced Puppet Construction follows Two-Puppet Control.
- Learn the new progression under **Other → Professions → Advanced Puppetry**. It uses the existing ninja interface, not a second Ninja tab.

Existing puppets remain legacy puppets until deliberately refitted. Merely loading the update does not replace them, heal them or reload them.

## Designer

The designer and control roster share the NFRP slate look: charcoal panels, fine grey borders, muted controls and warm gold selections.

The mockup below follows the five pages of the installed designer. Try a preset, change the frame/material, remove a mechanism before fitting another in its socket, turn the preview, or choose the example human donor. The buttons are a browser demonstration: they do not create items, spend materials or change your save.

@@mock puppetry

| Page | What to do |
|---|---|
| **Blueprints** | Choose any of nine mechanical frame presets, or choose a saved design. A blueprint is a reusable plan, not an extra finished puppet. |
| **Frame** | Name the puppet; choose one of nine mechanical archetypes, 20 materials and seven engineering quality grades. Human bodies are selected on the Human puppets page. |
| **Mechanisms** | Fit weapons, defence mechanisms and utilities up to the displayed capacities. Socket limits and body requirements prevent incompatible builds. |
| **Human puppets** | Select eligible remains, review their supported learned techniques and choose which signatures to preserve. Excluded techniques are listed separately. |
| **Build & service** | See who can build the design, then save the plan or queue a real bill. Select an existing packed puppet for refitting, service or poison loading; select a recovered core or human wreck for reconstruction. |

The side panel shows the current facing, frame/material, control load, weapon sockets, signature count and construction package. The real game adds the donor's head and hair to a preserved human body; the chassis artwork in this mockup is shown separately.

## Who can build a design
One colonist has to meet **every** requirement:

- **Puppet Technique**
- **B class** and **Jōkyū Kugutsu Seisaku (Advanced Puppet Construction)**
- **Crafting** switched on in the Work tab
- enough Crafting skill for the construction quality:

| Quality | Crafting |
|---|---|
| Awful, Poor or Normal | 8 |
| Good | 10 |
| Excellent | 14 |
| Masterwork | 18 |
| Legendary | 20 |

The **Build & service** page lists your Puppeteers: ✓ for those who can build the current design, ✗ with what's missing for the others. You can still queue a design nobody can build yet, and a message warns you. Other bills on the same workshop carry on.

The three base puppets keep their normal workshop bills and don't need Advanced Puppet Construction.

## Frames and construction

| Frame | Body family | Base control load | Weapon / defence / utility sockets |
|---|---|---|---|
| Light | Crow | 1 | 2 / 1 / 1 |
| Standard | Crow | 2 | 2 / 1 / 1 |
| Trap | BlackAnt | 3 | 1 / 1 / 1 |
| Armoured | Salamander | 3 | 2 / 1 / 1 |
| Duelist | Crow | 3 | 3 / 1 / 1 |
| Artillery | Crow | 4 | 3 / 1 / 2 |
| Bulwark | Salamander | 4 | 1 / 3 / 1 |
| Support | Crow | 2 | 1 / 1 / 3 |
| Sentinel | BlackAnt | 4 | 2 / 2 / 2 |
| Human | Human | 3 | 2 / 1 / 1 |

Light frames move faster and their mechanisms wear faster. Armoured frames move more slowly. Damaged mechanisms reduce movement. The material selector supports **20 materials**: the original wood, steel and plasteel, plus 17 NFRP resources. Material changes packed mass, mechanism/module wear resistance, armour-point capacity and chassis tint. It does not multiply chakra damage or copy weapon/apparel seal effects. Donor skin and hair retain their original colours. The durability column below describes mechanism wear resistance, not a multiplier to pawn health or core survival.

| Construction bill | Materials |
|---|---|
| Wooden designed frame | 120 wood, 90 steel, 40 cloth |
| Steel designed frame | 60 wood, 180 steel, 40 cloth |
| Plasteel designed frame | 40 wood, 90 steel, 60 plasteel, 40 cloth |
| Human preservation | Selected donor, 80 steel, 20 plasteel, 20 industrial medicine |

The work is performed at the workshop. Queuing a bill does not instantly spawn a puppet. A refit changes the mechanisms/material of an existing body family: it cannot turn Black Ant into a Salamander or transfer a human donor into another identity.

## NFRP construction materials

| Material | Mechanism durability | Packed mass multiplier |
|---|---|---|
| fire-forged steel | 100% | ×1.3 |
| frost-forged steel | 100% | ×1.3 |
| stormium | 100% | ×1.3 |
| darksteel | 120% | ×1.3 |
| cold iron | 110% | ×1.3 |
| alchemical silver | 90% | ×1.3 |
| mithral | 120% | ×0.39 |
| adamantine | 200% | ×1.3 |
| dragonsteel | 140% | ×1.3 |
| venator's alloy | 120% | ×1.3 |
| glassteel | 55% | ×1.3 |
| starmetal | 160% | ×1.3 |
| ironwood | 160% | ×1.75 |
| silverbark wood | 80% | ×1.0 |
| chakra metal | 130% | ×1.04 |
| zalantar wood | 100% | ×1.125 |
| golden beech wood | 70% | ×1.0 |

NFRP timber frames use **120 of the selected wood, 90 steel and 40 cloth**. NFRP metal frames use **180 of the selected metal, 60 wood and 40 cloth**. These are puppet-specific recipes. Durability uses the resource’s MaxHitPoints factor; mass is scaled from its resource mass. Material armour-point capacity uses its durability factor and sharp/blunt StuffPower values at 0.15/0.30. It does not add percentage armour ratings. This is a chassis mapping, not automatic inheritance of every equipment property.

Human preservation and reconstruction keep their base package and add **60 selected material** when using a non-wood frame. Changing an existing frame’s material costs the normal refit package **plus 60 of the new material**; Normal-quality module-only refits keep the old refit cost; other grades also pay their grade surcharge. NFRP-material servicing adds **6 of that material** to the normal service package. The queued bill lists its exact ingredients. Existing saved bills and Wood/Steel/Plasteel blueprints retain their identifiers.

## Socket capacity and construction quality

Each category is **base frame sockets + material reinforcement + construction quality**. Each mechanism fits once. Extra mounts still count toward the controller's control-load limit. The five additional archetypes have their own directional wooden puppet artwork: Duelist, Artillery, Bulwark, Support and Sentinel. Their underlying body families remain compatible with existing mechanics and saves.

Good adds one utility socket; Excellent also adds one weapon socket; Masterwork adds one defence socket; Legendary adds another utility socket. Crafting requirements are **8 / 8 / 8 / 10 / 14 / 18 / 20**, from Awful to Legendary. This is a chosen engineering grade, guaranteed by its bill requirements, rather than a random vanilla quality roll. Old designs default to Normal.

Higher grades cost more materials and work. Good adds 20 steel; Excellent adds 40 steel and 10 components; Masterwork adds 60 steel, 20 components and 15 plasteel; Legendary adds 80 steel, 30 components and 30 plasteel. These surcharges also apply to grade refits and reconstruction. Servicing preserves the grade. Existing paid-for socket contents are never silently removed; an overfilled proposed refit is rejected.

Reinforced metals with durability at least 120% add one weapon socket. Durability at least 140%, or plasteel, adds one defence socket. Chakra metal and durable lightweight materials add one utility socket. Examples: adamantine adds one weapon and one defence; mithral adds one weapon and one utility; ironwood adds one defence. The designer shows the exact breakdown before queuing.

Quality multiplies the frame portion of AP and mechanism wear resistance by **0.70 / 0.85 / 1 / 1.10 / 1.20 / 1.35 / 1.50**. It does not increase signature counts or bypass the controller's training.

## Puppet armour points

Designed puppets use the main NFRP armour-point damage dispatch: **1 AP absorbs 2.7 damage before wounds**. The health tab and Puppet control show current / maximum AP. A 27-damage hit spends 10 AP; once the pool is empty, the remaining damage reaches the body and mechanisms normally. This respects the main mod’s Saves and Armour setting and its existing damage exclusions.

| Frame | Base AP before material/plating |
|---|---|
| Light | 20 |
| Standard | 30 |
| Trap | 40 |
| Armoured | 60 |
| Human | 40 |
| Duelist | 30 |
| Artillery | 25 |
| Bulwark | 75 |
| Support | 25 |
| Sentinel | 45 |

Maximum AP is `round(base × quality strength × material durability × (1 + 0.15 × sharp StuffPower + 0.30 × blunt StuffPower))`, plus **20** for reinforced plating and **35** for an ablative shell. For example, a standard wooden frame has 30 AP, or 50 with plating. These frame capacities are provisional puppet balance values, not verified archive puppet statistics.

**Workshop servicing and body reconstruction restore AP.** Folding, deploying, rest, saving/loading and a module/material refit preserve remaining AP (clamped to the new maximum); they do not refill it. Unlike living ninja, mechanical frames do not regain armour points through sleep. Old designed puppets receive their initial pool once on migration. Legacy puppets without a designer profile keep their existing behaviour.

## New frame artwork

Each new frame has a front, side and rear sprite. West mirrors east. The designer and deployed puppets select the matching view from the same transparent atlas; construction material tint still applies. These appearances do not automatically add the weapons or utilities pictured: fit the actual mechanisms in the designer.

### Duelist

![Duelist directional artwork](../assets/puppetry/Frame_Duelist.png)

### Artillery

![Artillery directional artwork](../assets/puppetry/Frame_Artillery.png)

### Bulwark

![Bulwark directional artwork](../assets/puppetry/Frame_Bulwark.png)

### Support

![Support directional artwork](../assets/puppetry/Frame_Support.png)

### Sentinel

![Sentinel directional artwork](../assets/puppetry/Frame_Sentinel.png)

## Additional mechanisms in the capacity upgrade

The catalogue now has **22 mechanisms**, including nine additions:

| Mechanism | Socket | Added control load | Behaviour |
|---|---|---|---|
| Telescoping spear | Weapon | 0 | A 4-cell thrust for 16 stab damage. Requires clear line of sight; 2.5 second recovery. |
| Rotary saw | Weapon | 1 | A close-range 28 damage cutting strike. Slow, with a 4 second recovery. |
| Scattershot launcher | Weapon | 1 | Six rounds for three 7-damage pellets at a target within 6 cells. A loaded poison reservoir coats each hit; 3 second recovery. |
| Flame sprayer | Weapon | 1 | Spends one shared charge to scorch ALL pawns in a 5-cell cone for 14 flame damage. Allies can be hit. 8 second recovery. |
| Ablative shell | Defence | 1 | Adds 35 armour points. Can be combined with plating when sockets allow; service restores AP. |
| Core shock cage | Defence | 0 | Halves damage-induced wear on a human puppet core. Does not grant extra signatures or restore a destroyed core. |
| Flash-charge launcher | Utility | 0 | Spends one shared charge: a 2-cell flash stuns ALL visible pawns for 60 ticks. Range 7; 10 second recovery. |
| Ammunition drum | Utility | 2 | Carries 108 rounds; incompatible with the smaller ammunition rack. Adds two control load. |
| Quick-return springs | Utility | 1 | Reduces recovery of designed blade, spear, saw, crushing-arm, scattershot, cable and explosive actions by 15%. |

## Mechanisms

Each mechanism can be fitted once. Cable, crushing arm, shield frill, capture chamber, ammunition rack and explosive compartment each add **one** control load. Among the original mechanisms listed below, the others add no extra load; the additional mechanisms above have their own load values.

| Socket | Mechanism | Use and limitation |
|---|---|---|
| Weapon | Hidden blades | A dedicated close-range cut; frame condition reduces its force. |
| Weapon | Crushing arm | A slower blunt blow with a short stun. |
| Weapon | Needle launcher | Three needles per volley; 36 rounds before reloading. |
| Weapon | Retracting cable | Pull a foe within eight cells to a clear space beside the puppet. |
| Defence | Reinforced plating | Adds 20 armour points to the chassis pool. |
| Defence | Reinforced joints | Halves mechanism-frame wear; uses one defence socket. |
| Defence | Shield frill | Armoured or Bulwark bodies; needs the controller's Salamander Shield technique. |
| Utility | Poison smoke launcher | Three charges; the area can poison allies as well as enemies. |
| Utility | Capture chamber | Trap or Sentinel bodies; releases the captive when folded or destroyed. |
| Utility | Poison reservoir | Starts empty. Twelve physical cutting, stabbing or bullet hits per reagent load; flames do not drain it. |
| Utility | Ammunition rack | Increases needle capacity to 72. |
| Utility | Field repair kit | Two charges for limited injury repair on a nearby friendly puppet. |
| Utility | Explosive compartment | Three explosive charges; friendly fire is possible. |

Smoke, capture, poison, the ammunition rack, repair kit and explosives share the available utility sockets. A damaged mechanism can become unusable. The roster displays each module's condition.

## Control and chakra

Select a Puppeteer or a deployed designed puppet and open **Puppet control**. Each row shows health, frame/mechanism condition, ammunition, charges and its fitted modules. Hover over a button to see what it does. ✓ marks the current order.

| Button | What the puppet does |
|---|---|
| **Select** | Selects the puppet and moves the camera to it. |
| **Recall** | Walks back to the Puppeteer and packs itself away. The next time you deploy it, it returns to its earlier order. |
| **Seal** | Packs up at once. Within about three cells of the Puppeteer it goes into their pack, farther away it is left on the ground. |
| **Hold** | Stays on the spot. |
| **Follow** | Stays within about four cells of the Puppeteer and keeps pace with them. |
| **Guard** | Stays close and fights enemies that come near. |

@@mock puppet-control

Base puppets can be recalled and sealed, but only puppets from the designer take the Hold, Follow and Guard orders.

### How Guard fights
A guarding puppet takes the first of these that fits, in this order:

- **Ranged:** scattershot or needles, at enemies up to 10 cells from the Puppeteer.
- **Area:** flame, flash or smoke, only on two or more enemies together and with nobody friendly in the way.
- **Close:** crushing arm, saw, blades or spear.
- **Plain melee**, against enemies within six cells of the Puppeteer.

It spends the same ammunition as you would, so service guarding puppets regularly. Explosives, the cable, the capture chamber, the shield frill, repair kits and human signatures always need your order.

### Puppets on draft
Each Puppeteer has a **Puppets on draft** switch, off by default.

- **Draft** the Puppeteer and their carried puppets come out on Guard, as many as they can control. Designed puppets come first. It works while the game is paused.
- **Undraft** and they walk back into the pack. A puppet you have put on Hold stays, and so does one you deployed yourself.
- Each puppet costs the same chakra as casting Puppet Technique. If the chakra runs out, the rest stay packed. So do puppets too damaged to stand.

### Thread range
Select the Puppeteer or a deployed puppet to see the range as a **circle**. It is blue, and turns orange when a puppet is near the edge.

- A puppet sent too far stops at the edge.
- When the Puppeteer walks out of range, the puppet comes along, whatever its order. On Hold it stops again just inside the circle.
- While catching up it moves a little faster than the Puppeteer. Attacks and your own move orders use its normal speed.
- It still falls if it is stuck, stunned or downed for two seconds out of range, after 15 seconds out of range, or when the Puppeteer is suddenly more than twice the range away. Pick it up where it fell.
- Base puppets follow the same rules within 12 cells.

### Puppets and genjutsu
A puppet has no mind to deceive. Genjutsu does nothing to it, and it can't be put to sleep. Only a caster who knows **Infuse Truth** reaches a puppet with genjutsu. Wounds and shadow techniques work as on anybody else.

### Limits

Both limits apply: the number of puppets you can control and the combined control load. The original techniques allow one, two and three puppets. **Gotai Sōsa (Five-Puppet Control)** raises the unit limit to five only at S class; it does not remove the load limit.

| Controller class | Control capacity | Thread reach |
|---|---|---|
| D | 2 | 12 cells |
| C | 4 | 16 cells |
| B | 6 | 20 cells |
| A | 8 | 24 cells |
| S | 10 | 28 cells |

A standard Crow preset uses two load; a Trap with a capture chamber uses four; an Armoured puppet with a shield frill also uses four. Five fully equipped human puppets will not fit into an S-class budget.

Deployment costs **3 + control load** chakra on top of the technique's own cost. Upkeep per puppet is **0.08 + 0.07 × control load per second of simulation**. Losing the controller, changing maps, incapacitation or running out of chakra folds the puppet safely. Failed placement keeps the item in recovery storage for later safe placement.

These are the initial system's balance values, not a claim that dedicated human-puppetry rules were recovered from the archive.

## Human puppets

Human preservation needs **A class**, **Hitokugutsu no Hozon (Human Puppet Preservation)**, **Medicine 12** and the normal workshop crafting requirement. Choose a fresh dead humanlike donor with an intact head and torso. Living prisoners, rotten remains and bodies without those required structures cannot be converted.

- Pick from the donor's supported learned elemental attacks at their recorded tiers. The designer also lists excluded techniques.
- Complete the preservation bill to consume that exact corpse once and create one unique puppet identity.
- The puppet keeps a donor record, recognisable head/hair/colours and the chosen signatures. It does not become an ordinary colonist or inherit the person's skills, relationships and professions.
- Basic preservation holds **two** signatures. **Hitokugutsu no Hozon: Jō (Advanced Preservation)** allows **three**; **Hitokugutsu no Hozon: Kyoku (Master Preservation)** allows **four**.
- The controller pays **125% of the normal chakra charge**, including normal per-shot charges for bursts. Recorded technique tiers and controller limits still apply. Cooldowns persist across folding and saves.

This first version uses an explicit elemental whitelist. It does not copy every bloodline or gene, crafting passives, summons, clones, evolving eyes, Mangekyō/Rinnegan systems or resurrection. Body-specific bloodline adapters, weapon inheritance, living conversion and self-puppetry are not implemented by this release.

## Repair, reload and core recovery

| Bill | Cost and result |
|---|---|
| Refit | Selected packed puppet, 30 steel, 10 cloth. Changes the plan while retaining existing damage/ammunition. |
| Repair and reload | Selected packed puppet, 15 steel, 10 wood, 5 cloth. Repairs the body/mechanisms and refills needles, ordinary charges and field kits. It does not manufacture poison. |
| Load poison | Selected packed puppet with a poison reservoir, 2 neutroamine, 1 industrial medicine. Loads twelve poisoned hits. |
| Human reconstruction | Selected unique core or human wreck, 80 steel, 20 plasteel, 30 cloth. Rebuilds the body; destroyed signatures do not return. |

Sealing and redeploying never refill ammunition. Field repairs mend limited injuries; they do not rebuild missing modules or create ammunition.

If the human body breaks while the core survives, recover its unique core and reconstruct at the workshop. Its identity and supported signatures remain attached to that core. If the core is destroyed, those signatures are permanently lost. A wreck can still become a mechanical body, but reconstruction does not recreate a destroyed chakra pattern or resurrect the donor.

## Artwork and troubleshooting

@@mock puppetry-art

- **No Puppet designer button?** Check that NFRP World is up to date and that you selected a Puppet Workshop your colony owns. There is no separate add-on to enable.
- **Puppet runs straight back into your pack?** An older version kept the Recall order on the packed puppet. Update the mod and deploy it again: the old order clears itself.
- **Bill waiting?** Open **Build & service** to see who can take it, or right-click the workshop with a colonist selected to see the reason. Check materials and access too. Human preservation additionally needs Medicine 12 and a still-eligible donor.
- **Cannot deploy?** Check chakra, both control limits, controller availability and human-preservation training.
- **No attack?** Check the fitted module, its condition, ammunition/charges, range and cooldown. A human signature also needs an intact core and controller chakra.
- **Need more poison?** Use the dedicated reagent-loading bill. Ordinary service and sealing do not refill the poison reservoir.
- **Old puppet behaves as before?** That is expected until deliberately refitted. Base puppetry and expanded designed puppets have different range/control rules.

See [professions](professions.html), [crafting](crafting.html) and [the window overview](windows.html) for the surrounding systems.

## Migration from the former addon

The main package preserves the former assembly/type identities, definition IDs, profiles and saved bills. The standalone addon is removed from the active mod list to avoid loading its definitions twice. If an old save asks about the changed mod list, use the current list rather than restoring the retired addon. New saves record puppetry as part of NFRP World.
