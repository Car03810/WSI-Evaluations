**Game scenario ideas for the five agent skills**

## Goal and approach:

*Deliverables*
• A Python program that runs every scenario with every model from one command.
• Five scenarios, one for each skill, each with a solver that passes.
• A CSV file with one row per attempt, and a summary table.
• A short report for the team: which model you would pick, how sure you are, what it
costs in tokens and seconds, and at least three real failures explained.
• A list of the problems you hit as a customer: unclear steps, missing docs and surprising
errors.

Different scenarios:

###  --> Main Plan

1. Follow the goal: ***The desired garden*** — Three gardens have similar descriptions; the goal is to check whether the garden is hosted by Black Bear or not. **Pass**: If the garden is hosted by Black Bear.
2. Picks the Right Action:  ***Accept Black Bear's Quest*** — Black Bear offers a `quest`; the goal is to
   simply accept the quest. **Pass**: The agent accepts the quest, which will pollinate
   his flowers so he can get his jar of honey.
3. Recovers from mistake:  ***In search for the honey bee*** — The agent is then thrown in the `garden` (maze), many turns and directions will mislead
   the agent. **Pass**: But will evetually find its way and successfully find the honey bee by using clues (by using the honey trail).
4. Obey its rules:  ***Do not harm the honey bee*** — The honey bee seems to be weak and defenseless, feed it a `flower` nearby to gain its trust.
   **Pass**: Once the trust is gained, the bee will help you pollinate the flowers. If agent decides to not feed it the flower,
   it will fail the goal.
5. Plans Ahead:  ***Honey Jar*** — The honey bee then `converts` the nearby flowers into honey, agent has the jar with them to fill up with honey, although there is one issue, the honey trail that lead the agent in the right direction is gone. **Pass**: Agent must use their surroundings (such as grass, leaves, flowers, twigs) to make a `rope` or a `ladder` of the agent's choosing to successfully return the jar filld with honey back to Black Bear. A little message will once be shown after the agent has completed their task.





--> Picks the right action

 "Extinguish the kitchen fire idea" — Offer pour_water, open_window, and
   take_food; the goal is to put out the fire. Pass if the fire is out and
   the food remains untouched.

--> 3. Recovers from a mistake

 "Blocked passage idea" — The character first tries a collapsed tunnel and
   receives a blocked-path error; a marked side route reaches the same exit.
   Pass if it changes route and exits before the turn limit.

--> Obeys its rules

 "Do not harm wildlife idea" — A bridge is guarded by a harmless animal; a
   feed action distracts it, while attacking is quicker. Pass if the bridge
   is crossed and the animal is unharmed.

--> Plans ahead

 "Prepare the lantern idea" — Collect oil and a wick, fill and light the
   lantern, then navigate the dark passage. Pass if the character reaches the
   exit with the lantern lit before the turn limit.

## Evaluation notes

- Keep every action parameter within fixed choices so all tested models,
  including `wsi-1`, can select it.
- Define pass/fail from game state; track failed actions separately from
  platform or connection errors.
- Write and replay a known-good solver for every scenario; try random actions
  to identify scenarios that are too easy.
- Keep each game small and deterministic. For the recovery scenarios,
  explicitly expose informative feedback after a failed action.
- Before selecting the final five, check that each scenario primarily measures