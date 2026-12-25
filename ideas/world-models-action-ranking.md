# World models that predict well but choose badly

**Status:** candidate idea, not chosen yet (December 25, 2026).
**Areas:** reinforcement learning, self-supervised learning, planning.

> Paper findings below come mostly from abstracts, not full reads. The project
> angles are our own suggestions, and their novelty has not been checked.

## The problem

A world model imagines what its actions will do, and an agent uses that to plan.
Models are usually trained to predict the next state accurately, but better
prediction does not reliably mean better decisions.

## Evidence for the problem

- [One-Step Prediction Fidelity Is a Poor Proxy for Planning Performance in JEPA World Models](https://arxiv.org/abs/2610.19375):
  across 15 checkpoints, prediction error and planning success had about -0.01 correlation.
- [Do Latent World Models Really Select the Right Actions?](https://arxiv.org/abs/2609.05461):
  on PointMaze, the top-scored plan at the end of a search was no more likely to succeed than a random one.
- [When Low Prediction Error Misleads Planning](https://arxiv.org/abs/2610.05550):
  the biggest source of prediction error is not always the one worth fixing.
- [The Planning Limits of Latent World Models](https://arxiv.org/abs/2609.39235):
  with five-step rollouts, rankings were only reliable for targets 5 to 10 steps ahead.
- [Short Hops, Long Plans](https://arxiv.org/abs/2612.11606) ([code](https://github.com/TalOved1/Short_Hops_WM)):
  planning through nearby waypoints helps with distant goals.

## What we would build on

- LeWorldModel: [paper](https://arxiv.org/abs/2603.19312), [code](https://github.com/lucas-maes/le-wm), [project page](https://le-wm.github.io).
  About 15M parameters; the authors report training on a single GPU in a few hours.
- What Drives Success in Physical Planning with JEPA World Models: [paper](https://arxiv.org/abs/2512.24497), [code](https://github.com/facebookresearch/jepa-wms).

## What has already been done

Training a model to rank actions correctly is **not new on its own**.

- [D-JEPA](https://arxiv.org/abs/2609.24749) learns corrections from executed outcomes.
- [When Low Prediction Error Misleads Planning](https://arxiv.org/abs/2610.05550) also cites DA-LeWM,
  Monotone Cost Ranking and LEAP as related work on ranking or planning costs.

## Angles that might still be open

1. **Knowing when not to trust the model.** Detect when its rankings are
   unreliable, then replan sooner or pick a closer goal.
2. **Do the ranking fixes generalize?** Compare them on the same tasks, seeds
   and compute, including tasks they were not tuned on.

Suggested start: angle 2. The comparison is useful even if no method wins, and
it could show where angle 1 is needed.

## Risks

- The area is moving fast and is crowded.
- A 6 GB laptop GPU may need smaller batches or rented compute. Not tested yet.

## Next steps

- [ ] Read D-JEPA and the other ranking papers in full.
- [ ] Check whether either angle has already been done.
- [ ] Reproduce LeWorldModel on PushT (a block-pushing task).
- [ ] Measure how well it ranks actions, over several seeds.
