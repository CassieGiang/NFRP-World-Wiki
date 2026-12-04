# For modders
What NFRP World patches, how its defs are named, and the extensions you can reuse.

@@summary Load order, the live patch dump, selected patch systems, def name prefixes and the extensions you can reuse in your own mod.

This page is for people making mods that sit next to NFRP World, or tracking down a conflict. Players can skip it.

## Load order
- **Harmony**, then **Taran Magic Framework**, then **World of Naruto**, then **Giddy-Up** (optional), then **NFRP World**. NFRP World must load after Taran Magic Framework and World of Naruto, because it adds trees to their framework and patches their classes. Giddy-Up is optional: when it is loaded, NFRP World's creatures are Giddy-Up mounts and the Fly order is built on top of it; without it, riding features switch off (called by reflection, use a Giddy-Up build appropriate for RimWorld 1.7).
- The supported runtime is **RimWorld 1.7**. LoadFolders.xml loads root content, shared content in the historically named 1.6 directory, optional Progression: Education content, then 1.7 overrides. A directory or compiler reference named 1.6 does not establish 1.6 runtime support.

## Seeing the live patch list
- At startup the log shows one line: **[NFRP World] Harmony patches: N on M methods**.
- For the full list, open the dev menu, go to **NFRP World**, and choose **List NFRP World patches**. It writes **NFRP_Patches.txt** to your RimWorld save-data folder, grouped by Harmony id. Each line gives the patch kind, the patched method and the NFRP method that does it.
- Every Harmony id starts with **cassie.nfrpworld.** so you can filter for them in any patch-listing tool.

## What gets patched, by system
The list below is a selected overview, not an exhaustive patch inventory. Request a live dump from the exact game session when diagnosing conflicts. Reviewed against u701 source plus local fixes through u706 on 4 December 2026.

**Techniques and trees** (Taran Magic Framework)
- AbilityClass.LearnAbility and AbilityClass.RequiredXPForNewLevel: build limits and levelling pace.
- AcquireRequirement.RequirementSatisfied: tree unlock rules, with a finalizer (cassie.nfrpworld.reqguard) that stops a broken requirement from another mod throwing errors.
- CompAbilities.CompGetGizmosExtra: technique buttons, the tech UI and scribe scrolls.
- CompAbilities.PostDraw: aura effects.
- Ability.Start: projectile effects.

**Drawing and animation**
- PawnRenderer.GetDrawParms and PawnRenderer.ParallelGetPreRenderResults: cast poses and expansion visuals.
- Pawn.DrawPos, Pawn_DrawTracker.DrawPos, Notify_DamageApplied and Notify_MeleeAttackOn: hover, recoil and lunge.
- PawnRenderUtility.DrawEquipmentAiming: weapon effects.
- Projectile.Impact, ImpactSomething and TickInterval: projectile trails and hits.

**Crafting**
- Bill.PawnAllowedToStartAnew: alchemy, bloodline grafting, scribe and ritual items only let qualified pawns start a bill.
- GenRecipe.MakeRecipeProducts: alchemy modifiers and scrolls.
- RecipeDef.PawnSatisfiesSkillRequirements: weapon recipes.
- QualityUtility.GenerateQualityCreatedByPawn: passive quality bonuses.
- Thing.Ingested and Projectile_Explosive.Explode: alchemy items.

**Pawns and gear**
- PawnGenerator.GeneratePawn: faction gear and traits.
- Pawn.GetGizmos: alchemy, training and world job buttons.
- Pawn_HealthTracker.AddHediff: goggles and ideology hooks.
- Thing.TakeDamage: chakra seal.
- PrisonBreakUtility.CanParticipateInPrisonBreak: chakra-sealed prisoners.

**World, factions and quests**
- IncidentWorker.TryExecute and IncidentWorker_Raid.TryExecuteWorker: the faction war and the truce.
- FactionDialogMaker.FactionDialogFor: rank and diplomacy options.
- Quest.Accept and Quest.End: village contracts and ideology reactions.
- WeatherDecider.ChooseNextWeather: storm arts.

## Def names
- **NF_** for most defs: trees, abilities, hediffs, items, factions, rituals.
- **KZ_** for the Kazeraikou tree and its effects.
- **Weapon_NF_** for weapons and **Proj_NF_** for projectiles.
- Use these prefixes in XPath patches, for example to change a def without touching others.

## Extensions you can use
These are selected extensions, mostly in the CassieNFRP namespace. They are an overview rather than a complete schema; verify fields against the source revision you target. Add them to your own defs with the class attribute, for example li Class="CassieNFRP.NFRequiresTree".
- **NFRequiresTree** (on a recipe or item): tree, label. Only pawns who know that tree can make it.
- **NFDisciplineItem** (on an item): discipline. Ties an alchemy item to a discipline.
- **NFGeneTree** (on an AbilityTreeDef): gene, abilityClass, parentTree, trait, playerChooses. Unlocks the tree from a gene, or when the pawn already has the parent tree.
- **NFInnate** (on a weapon or apparel): seals, weaponSeal, armourSeal, rank. Seals the item always carries.
- **NFAuraFx** (on an ability or hediff): layers. Drawn aura layers.
- **KZEffect** (CassieKazeraikou namespace, on an AbilityTierDef): kind (for example cone, strike, zone, shield or orb), element, tint, damageDef, damage, armorPenetration, extraDamageDef, extraDamage, range, angle, knockback, stunTicks, radius, durationTicks, intervalTicks, spareAllies and pawnKind. This is a partial field list, not a complete schema. Painted area and strike effects.
- **NFFactionInfo** (on a faction): group (main, minor, syndicate, venator, feudal), title, trees, headband, helmet. How a faction fights and dresses, and whether it joins the war.
- **NFRitualItem** (on a ritual): kind, hediff, ticks, amount, radius, thing, curse, aug. What a ritual gives.
- **NFFlyingMount** (on an animal's race): range (0 = from body size, 25 to 60 cells). Makes the animal a flying mount: a pawn riding it through Giddy-Up gets the Fly order.
- **CompProperties_NFCreatureLook** (a comp on an animal): motion (still, hover, sway, breathe, shamble, spirit), element, flapTex. Idle motion, element aura and wing frames for your own creatures.
- **CompProperties_NFBeastArts** (a comp on an animal): arts. Signature creature arts with their own cooldowns, AI use and buttons when tamed.

## Reporting a conflict
Send the NFRP_Patches.txt file, your mod list and the error from the log. If two mods patch the same method, the dev file shows which NFRP patch is there, so it is quick to see who needs to change.

## Current runtime and build verification
Use a pinned source revision plus its documented local changes. This refresh uses upstream u701 (f0720a918b5ca7291e36f2162fbe71ac932e5173) with fixes through u706; those local fixes are not implied to be part of the upstream commit. Check the compiled DLL hash against the install receipt before treating a source tree as the installed baseline.

The Windows builds use Roslyn with game/framework and .NET reference assemblies. Reference-assembly compilation checks API use; runtime verification must use the actual RimWorld 1.7 build and active dependencies. Build before packaging, preserve a recoverable original before replacement, and verify installed files by SHA-256. Do not rebuild an old checkout over a newer installation.

Backstory ranks are handled by **cassie.nfrpworld.backstoryrank**: both story slots are checked, a higher existing rank is preserved, and TP is raised only to the appropriate floor. **NFRankLoadout.rank** is separate from NFFactionInfo and belongs to pawn-kind loadouts.

Recent compatibility changes guard player-faction access during generation, migrate old fame-aura names before deserialization, defer TMF gene checks until loading finishes, and discard orphaned Food Variety pawn references. Do not copy a live patched-method list from a different modpack as an authoritative inventory.

## How this wiki is generated
The catalog is rebuilt from the installed mod's root/shared/1.7 definitions and patches, with current texture thumbnails. It describes authored XML values; C# can add progression, prerequisites, scaling or runtime restrictions. Use the player guides and in-game explanation together with the cards. The source and generation instructions are in the [wiki repository](https://github.com/CassieGiang/NFRP-World-Wiki).
