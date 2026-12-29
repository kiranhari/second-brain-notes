---
type: guide
tags:
  - recipe-guide
---
# How to Add & Maintain Recipes

A 1-minute workflow to keep your recipes connected and easy to experiment with.

## 1. Add a New Recipe
1. Create a new note inside `Recipes/`.
2. Insert the template **`05-Templates/Recipe.md`**.
3. Fill in the frontmatter properties:
   - `course`: e.g. `dessert`, `breakfast`, `main`, `drink`
   - `cuisine`: e.g. `baking`, `indian`, `italian`
   - `diet`: e.g. `eggless`, `egg`, `veg`, `vegan`
   - `status`: pick one:
     - `idea` — saved to try later
     - `experiment` — tweaking/testing a variation of a recipe
     - `tested` — cooked & logged
   - `star_ingredients`: **3–5 generic** `[[wikilinks]]` (no brands or % in the link—put those in the ingredient line, e.g. `[[Dark Chocolate]] — Amul 55%`)
   - `techniques`: **2–4 reusable** process `[[wikilinks]]` (e.g. `[[Double Boiler Melting]]`, `[[Sifting]]`, `[[Gentle Folding]]`, `[[Oven Baking]]`)
   - `inspired_by`: leave empty `[]` for originals, or link the parent recipe when testing a spin-off
4. Write the ingredients, steps, and **Idea Lab** (`Why this works`, `Swap / Variation ideas`, `Next experiment`).

## 2. Spin Off a New Experiment
When you want to test a twist (like *75% dark chocolate brownies* or *less-sugar lava cake*):
1. Duplicate the original recipe note (or create a new note from `Recipe.md`).
2. Give it a clear name, e.g. `Fudgy Brownies (70% Dark Test).md`.
3. Set `status: experiment`.
4. Set `inspired_by: ["[[Fudgy Dark Chocolate Brownies]]"]`.
5. It will automatically show up in the **Experiments** tab of [[Recipe Dashboard.base|Recipe Lab]].
6. Once you make it, write the outcome in **Cooking Log**, set a `rating`, and change `status` to `tested` if it's a keeper.

## 3. Keep Relations Clean (Low Effort)
- **Reuse existing link names:** Before inventing a new link, let Obsidian autocomplete show what you already have (e.g., use `[[Butter]]` instead of `[[Amul Unsalted Butter]]`).
- **Don't create empty notes** for every ingredient or technique. Only create a note inside `Recipes/Techniques/` (like [[Double Boiler Melting]]) when you actually have cross-recipe tips worth saving.
- **Check Backlinks** on any ingredient or technique to spot shared processes and brainstorm swaps.
