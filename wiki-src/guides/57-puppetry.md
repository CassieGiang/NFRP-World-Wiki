# Puppetry and human puppets
Build a puppet, fit its mechanisms, and keep it working through battles. NFRP World includes a workshop designer, control roster and preserved human puppets in the updated main-mod build.

@@summary Puppetry is now merged into NFRP World. The updated main-mod build contains the designer, 20 materials, armour-point pools and human preservation; no separate Puppetry Expansion is required. The local merge is not a Steam Workshop publication: Workshop users receive it when that main-mod update is uploaded.

## Getting started

- Take **Puppeteer** in the Ninja build's **Miscellaneous** section. It trades a mastery, like the other miscellaneous professions.
- Research **puppet making**, build a **Puppet Workshop**, and learn **Puppet Technique**.
- Normal workshop bills for Crow, Black Ant and Salamander remain available. See [the Puppeteer profession](professions.html#puppeteer).
- In the updated NFRP World, select the workshop and press **Puppet designer**. Designed frames need **B-class Advanced Puppet Construction**, plus **Crafting 8** to work their bills. Advanced Puppet Construction follows Two-Puppet Control.
- Learn the new progression under **Other → Professions → Advanced Puppetry**. It uses the existing ninja interface, not a second Ninja tab.

Existing puppets remain legacy puppets until deliberately refitted. Merely loading the update does not replace them, heal them or reload them.

## Designer

The designer and control roster share the NFRP slate look: charcoal panels, fine grey borders, muted controls and warm gold selections.

The mockup below follows the five pages of the installed designer. Try a preset, change the frame/material, remove a mechanism before fitting another in its socket, turn the preview, or choose the example human donor. The buttons are a browser demonstration: they do not create items, spend materials or change your save.

@@mock puppetry

| Page | What to do |
|---|---|
| **Blueprints** | Start with Crow, Black Ant, Salamander or Light scout, or choose a saved design. A blueprint is a reusable plan, not an extra finished puppet. |
| **Frame** | Name the puppet; choose Light, Standard, Trap or Armoured and wood, steel or plasteel. Human bodies are selected on the Human puppets page. |
| **Mechanisms** | Fit weapons, a defence and a utility. Socket limits and body requirements prevent incompatible builds. |
| **Human puppets** | Select eligible remains, review their supported learned techniques and choose which signatures to preserve. Excluded techniques are listed separately. |
| **Build & service** | Save the plan or queue a real bill. Select an existing packed puppet for refitting, service or poison loading; select a recovered core or human wreck for reconstruction. |

The side panel shows the current facing, frame/material, control load, weapon sockets, signature count and construction package. The real game adds the donor's head and hair to a preserved human body; the chassis artwork in this mockup is shown separately.

## Frames and construction

| Frame | Body family | Base control load | Weapon / defence / utility sockets |
|---|---|---|---|
| Light | Crow family | 1 | 2 / 1 / 1 |
| Standard | Crow family | 2 | 2 / 1 / 1 |
| Trap | Black Ant | 3 | 1 / 1 / 1 |
| Armoured | Salamander | 3 | 2 / 1 / 1 |
| Human | Preserved humanoid | 3 | 2 / 1 / 1 |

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

Human preservation and reconstruction keep their base package and add **60 selected material** when using a non-wood frame. Changing an existing frame’s material costs the normal refit package **plus 60 of the new material**; changing only modules keeps the old refit cost. NFRP-material servicing adds **6 of that material** to the normal service package. The queued bill lists its exact ingredients. Existing saved bills and Wood/Steel/Plasteel blueprints retain their identifiers.

## Puppet armour points

Designed puppets use the main NFRP armour-point damage dispatch: **1 AP absorbs 2.7 damage before wounds**. The health tab and Puppet control show current / maximum AP. A 27-damage hit spends 10 AP; once the pool is empty, the remaining damage reaches the body and mechanisms normally. This respects the main mod’s Saves and Armour setting and its existing damage exclusions.

| Frame | Base AP before material/plating |
|---|---|
| Light | 20 |
| Standard | 30 |
| Trap | 40 |
| Armoured | 60 |
| Human | 40 |

Maximum AP is `round(base × material durability × (1 + 0.15 × sharp StuffPower + 0.30 × blunt StuffPower))`, plus **20** for reinforced plating. For example, a standard wooden frame has 30 AP, or 50 with plating. These frame capacities are provisional puppet balance values, not verified archive puppet statistics.

**Workshop servicing and body reconstruction restore AP.** Folding, deploying, rest, saving/loading and a module/material refit preserve remaining AP (clamped to the new maximum); they do not refill it. Unlike living ninja, mechanical frames do not regain armour points through sleep. Old designed puppets receive their initial pool once on migration. Legacy puppets without a designer profile keep their existing behaviour.

## Mechanisms

Each mechanism can be fitted once. Cable, crushing arm, shield frill, capture chamber, ammunition rack and explosive compartment each add **one** control load. The other modules add no extra load.

| Socket | Mechanism | Use and limitation |
|---|---|---|
| Weapon | Hidden blades | A dedicated close-range cut; frame condition reduces its force. |
| Weapon | Crushing arm | A slower blunt blow with a short stun. |
| Weapon | Needle launcher | Three needles per volley; 36 rounds before reloading. |
| Weapon | Retracting cable | Pull a foe within eight cells to a clear space beside the puppet. |
| Defence | Reinforced plating | Adds 20 armour points to the chassis pool. |
| Defence | Reinforced joints | Halves mechanism-frame wear; competes with plating/shield. |
| Defence | Shield frill | Armoured bodies only; needs the controller's Salamander Shield technique. |
| Utility | Poison smoke launcher | Three charges; the area can poison allies as well as enemies. |
| Utility | Capture chamber | Trap bodies only; releases the captive when folded or destroyed. |
| Utility | Poison reservoir | Starts empty. Twelve poisoned hits per reagent load. |
| Utility | Ammunition rack | Increases needle capacity to 72. |
| Utility | Field repair kit | Two charges for limited injury repair on a nearby friendly puppet. |
| Utility | Explosive compartment | Three explosive charges; friendly fire is possible. |

Smoke, capture, poison, the ammunition rack, repair kit and explosives compete for the same utility socket. A damaged mechanism can become unusable. The roster displays each module's condition.

## Control and chakra

Select a Puppeteer or a deployed designed puppet and open **Puppet control**. Each row shows health, frame/mechanism condition, ammunition, charges and its fitted modules. Use **Select**, **Recall**, **Seal**, **Hold**, **Follow** or **Guard**. Special attacks still require explicit orders.

@@mock puppet-control

Both limits apply: the number of puppets you can control and the combined control load. The original techniques allow one, two and three puppets. **Five-Puppet Control** raises the unit limit to five only at S class; it does not remove the load limit.

| Controller class | Control capacity | Thread reach |
|---|---|---|
| D | 2 | 12 cells |
| C | 4 | 16 cells |
| B | 6 | 20 cells |
| A | 8 | 24 cells |
| S | 10 | 28 cells |

A standard Crow preset uses two load; a Trap with a capture chamber uses four; an Armoured puppet with a shield frill also uses four. Five fully equipped human puppets will not fit into an S-class budget.

Deployment costs **3 + control load** chakra. Upkeep per puppet is **0.08 + 0.07 × control load per second of simulation**. Beyond reach, a visible warning gives two seconds to correct the position before the puppet folds. Losing the controller, changing maps, incapacitation or exhausted chakra also triggers safe folding. **Recall** walks back before sealing; **Seal** folds immediately. Failed placement keeps the item in recovery storage for later safe placement.

These are the initial system's balance values, not a claim that dedicated human-puppetry rules were recovered from the archive.

## Human puppets

Human preservation needs **A class**, **Human Puppet Preservation**, **Medicine 12** and the normal workshop crafting requirement. Choose a fresh dead humanlike donor with an intact head and torso. Living prisoners, rotten remains and bodies without those required structures cannot be converted.

- Pick from the donor's supported learned elemental attacks at their recorded tiers. The designer also lists excluded techniques.
- Complete the preservation bill to consume that exact corpse once and create one unique puppet identity.
- The puppet keeps a donor record, recognisable head/hair/colours and the chosen signatures. It does not become an ordinary colonist or inherit the person's skills, relationships and professions.
- Basic preservation holds **two** signatures. **Advanced Preservation** allows **three**; **Master Preservation** allows **four**.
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

- **No Puppet designer button?** Check that your NFRP World build includes the puppetry merge and that you selected a player-owned Puppet Workshop. There is no separate addon to enable.
- **Bill waiting?** Check materials, access, Crafting 8 and the Puppeteer's required training/class. Human preservation additionally needs Medicine 12 and a still-eligible donor.
- **Cannot deploy?** Check chakra, both control limits, controller availability and human-preservation training.
- **No attack?** Check the fitted module, its condition, ammunition/charges, range and cooldown. A human signature also needs an intact core and controller chakra.
- **Need more poison?** Use the dedicated reagent-loading bill. Ordinary service and sealing do not refill the poison reservoir.
- **Old puppet behaves as before?** That is expected until deliberately refitted. Base puppetry and expanded designed puppets have different range/control rules.

See [professions](professions.html), [crafting](crafting.html) and [the window overview](windows.html) for the surrounding systems.

## Migration from the former addon

The main package preserves the former assembly/type identities, definition IDs, profiles and saved bills. The standalone addon is removed from the active mod list to avoid loading its definitions twice. If an old save asks about the changed mod list, use the current list rather than restoring the retired addon. New saves record puppetry as part of NFRP World.
