# Offer the training seat or save it for later?

A step-by-step introduction to reinforcement learning for public policy  
[Research proposal and full simulation](dynamic-policy-targeting-rl.md) · [Related idea on action rankings](world-models-action-ranking.md)

**Start with one seat.** Today's applicant is expected to earn $8,000 more if offered training. One more person will apply before the deadline. You have to answer today. Would you offer the seat?

You need one more piece of information. What might the next person gain? We'll solve this by hand, teach a computer to learn the answer from experience, and then change the arrival pattern to see whether the policy still works. All dollar examples here are invented.

## 1. Build the environment

Imagine a public agency with $100,000 for the year. Each offer costs $1,000, so it can fund 100 offers. Roughly 1,000 people apply, one at a time. Each decision is final.

- The **agent** is the agency's decision rule.
- The **environment** is the simulated program. It generates applicants, tracks time and money, and tells the agent what happened after each decision.
- A **step** is one applicant decision. A step can span several days.
- An **episode** is one simulated year. With identical costs, we can stop making decisions when the seats run out. When computing gains per applicant, still count everyone who arrived that year.

The goal is to maximize expected **total additional earnings** from the offers over the whole year, subject to the budget. This is a specific measure of benefit. A broader welfare analysis could also value equity or subtract real program costs.

## 2. Describe what the agent sees

Suppose the next applicant arrives in March.

| Information available at decision time | Example |
|---|---:|
| Remaining budget | $75,000 |
| Days left | 291 |
| Age | 28 |
| Years of education | 16 |
| Previous earnings | $25,000 |
| Estimated gain from an offer | $8,000 |

We call this snapshot the **observation**. We use it as our initial state representation, $s_t$. The simulator may also know whether a surge of applications is coming. We keep that hidden.

A state is **Markov** if, given that state and our action, the past tells us nothing extra about what happens next. If recent arrivals reveal a hidden change in demand, the snapshot may be incomplete. Later we can test whether adding recent intake history helps.

## 3. Choose one of two actions

| Action | Meaning | Budget after the decision |
|---|---|---:|
| 0 | Skip this applicant | $75,000 |
| 1 | Offer a seat | $74,000 |

The **action space** is the set of allowed choices. We remove the offer option when it is unaffordable. That is called action masking. With variable costs, a later applicant might still be affordable.

The **policy** maps observations to decisions. It can choose one action deterministically or assign probabilities to the two choices. For example, a policy might offer with probability 0.75 and skip with probability 0.25.

## 4. Define reward and return

Suppose similar applicants would earn $25,000 on average without an offer and $33,000 with one over the same follow-up period. The expected gain is $8,000. The applicant's previous earnings are a separate input.

The simulator gives the agency an immediate reward of $8,000 for offering or zero for skipping. In symbols, $r_t=a_t\hat{\tau}(X_t)$, where $X_t$ describes the applicant and $\hat{\tau}$ is our estimated average gain for people with those characteristics. These training rewards are estimates. Real earnings arrive much later.

The **return** adds the current reward and all the future rewards.

$$
G_t = r_t + \gamma r_{t+1} + \gamma^2 r_{t+2} + \cdots
$$

Use $\gamma=1$ for our finite year. Everyone's gain gets the same weight. If we later want time discounting, account for actual time between applicants. A discount per applicant would discount faster in busy months.

We charge the $1,000 against the budget. We keep the reward in gross earnings units for this first version.

## 5. Solve one choice by hand with the Bellman equation

Go back to the last seat. Suppose the final applicant has a 75% chance of gaining $16,000 and a 25% chance of gaining zero. We know these probabilities for this exercise. We cannot see which person will arrive.

| Choice | Reward today | Expected reward later | Total |
|---|---:|---:|---:|
| Offer | $8,000 | $0 | $8,000 |
| Skip | $0 | 0.75 × $16,000 | $12,000 |

**Wait.** The seat is worth $12,000 in expectation if we keep it. That's its opportunity cost today. If the probability falls to 25%, waiting is worth just $4,000 and we should offer today.

The Bellman equation applies this comparison at every decision. A star means the best achievable value under the assumed environment.

$$
V^*(s)=\max_{a\in A(s)}\left[r(s,a)+\gamma\,E[V^*(s')\mid s,a]\right].
$$

Read it from the inside out. For each feasible action, add today's gain to the expected value of the next state. Keep the larger amount. After the last decision the future value is zero.

With several seats, the opportunity cost of one seat is the difference between what we can earn later with all remaining seats and what we can earn later with one fewer.

## 6. Learn action values with Q-learning

$Q(s,a)$ is our current estimate of the total return from taking action $a$ now and following the best available decisions afterwards. A Q-table has one row per state and one column per action. In the tiny exercise, the row for today eventually looks something like this.

| State | Skip | Offer |
|---|---:|---:|
| One seat, two applicants left, current gain $8,000 | $12,000 | $8,000 |

How does the computer fill that table without being told the probabilities? Start at zero. After trying an action, compute a **target** using the reward and the best estimate at the next state.

$$
y = r + \gamma\max_{a'\in A(s')}Q(s',a'), \qquad
Q(s,a)\leftarrow Q(s,a)+\alpha[y-Q(s,a)].
$$

For a terminal step, use $y=r$. The learning rate $\alpha$ controls how far to move toward the target. The difference $y-Q(s,a)$ is the temporal-difference error.

With a learning rate of 0.1, the first $8,000 offer updates its entry from zero to $800. If we skip and the next state already has a best estimated value of $16,000, that one sample moves the skip entry from zero to $1,600. Sometimes the next person brings zero gain. Across many visits we learn the average value of waiting.

**Why learning takes time.** On the first visit, the next row may still contain zeros. Once the learner has earned rewards on the final step, those estimates can influence earlier choices on later visits.

## 7. Explore enough to learn both choices

If we always take the action with the highest current Q-value, an early success can keep us from ever trying the other action.

An **epsilon-greedy** learner uses a coin flip. With probability $\epsilon$ it chooses uniformly among feasible actions. Otherwise it takes the highest-valued action. With $\epsilon=0.20$ and two actions, the greedy action is chosen 90% of the time when there is a unique winner. It also wins half the random draws.

During evaluation set exploration to zero and freeze the table. All exploration happens in simulation.

## 8. Follow one training episode

Imagine a fresh table, one seat and two applicants. Amounts in this example are in thousands of dollars.

1. At the first applicant, exploration picks skip. Reward is 0. The final applicant has gain 16, but its Q-values are both still zero. The first skip update leaves the estimate at 0.
2. At the final applicant, the agent offers. Reward is 16. The episode ends. With $\alpha=0.1$, the final offer entry becomes 1.6.
3. Reset the seats and the clock for a new episode. **Keep the Q-table.**
4. If the same sequence occurs and the agent again skips the first person, the target is now 1.6. The first skip entry becomes 0.16. The agent is learning that waiting can pay off.

## 9. Run the smallest version yourself

Save this block as `one_seat.py` and run `python3 one_seat.py`. It uses only the Python standard library. The simulator knows the probability. The learner only sees the current gain and how many applicants remain. One seat is implicit because accepting ends the episode.

```python
from collections import defaultdict
from random import Random

def train(probability, seed=42):
    rng = Random(seed)
    q = defaultdict(lambda: [0.0, 0.0])  # skip, offer
    visits = defaultdict(int)
    for _ in range(50_000):
        state = (2, 8)
        while True:
            left, gain = state
            if rng.random() < 0.20:
                action = rng.randrange(2)
            else:
                action = int(q[state][1] > q[state][0])
            reward = action * gain
            done = action == 1 or left == 1
            target = reward
            if not done:
                next_gain = 16 if rng.random() < probability else 0
                next_state = (1, next_gain)
                target += max(q[next_state])  # gamma = 1
            visits[state, action] += 1
            alpha = 1 / visits[state, action]
            q[state][action] += alpha * (target - q[state][action])
            if done:
                break
            state = next_state
    return q[2, 8]

for p in (0.75, 0.25):
    skip, offer = train(p)
    decision = "offer" if offer > skip else "skip"
    print(p, round(skip, 2), round(offer, 2), decision)
```

The learning rate here shrinks with the number of visits. Check that the offer estimate is 8, the skip estimate is near $16p$, and the choice switches when the probability crosses 0.5. At exactly 0.5 either choice is optimal in expectation.

## 10. Freeze the policy and change its world

Train once at 75%. Keep that policy fixed and deploy it in the 25% environment. Its choice to wait is now worth $4,000. Offering would yield $8,000. The expected **regret** is $4,000 per episode. We know that exactly because we designed the example.

In Step 9 we retrained under each probability to see whether learning works. Here we deliberately withhold retraining to measure how the learned policy transfers. These are different experiments.

## 11. Scale up to the research pilot

The [full pilot](dynamic-policy-targeting-rl.md#reproduce-the-toy-pilot) uses 12 applicants, four seats and gains of 1, 4 or 10 synthetic units. Its state is the applicant's position in the queue, seats remaining and current gain type. It evaluates the same people in several orders.

| Mean total gain per year in the synthetic pilot | Original | Reversed | Shuffled |
|---|---:|---:|---:|
| Q-learning trained on original order distribution | 34.526 | 29.677 | 32.708 |
| Q-learning trained on both directions | 33.927 | 34.378 | 34.209 |
| Dynamic programming using annual frequencies | 34.007 | 33.911 | 34.304 |

Why did ordinary Q-learning struggle? High gains were common early in training. Reversal puts many of those opportunities late. Inspect the remaining budget over time to test whether the agent spent too early. The mixed learner has already seen reversal in training. Use a new rotation of arrival times for a genuinely unseen test.

The simple dynamic programming rule wins on shuffled streams. That makes it a useful benchmark. A claim that complex RL helps should survive comparison with a competent, simple rule.

## 12. Connect the simulator to real economics

The [National JTPA trial](https://www.upjohn.org/data-tools/employment-research-data-center/national-jtpa-study) randomly assigned eligibility for employment services. We want the effect of an **offer** on earnings. Some eligible people may never participate. For each person we observe only the earnings under their assigned condition.

1. Split people into training, validation and test groups before making simulated queues.
2. Estimate average gains conditional on pre-offer information using the training group. Begin with a transparent regression. Compare a causal forest if the sample supports it.
3. Train the agent in simulated years using estimated gains. Hide future arrivals, treatment assignment and actual earnings from its decisions.
4. Freeze the learner. Evaluate decisions with independent test-group trial outcomes and a doubly robust score as described in the [proposal](dynamic-policy-targeting-rl.md). Scoring the policy only with the same model it optimized can reward that model's mistakes.

This replay assumes offers use a known amount of capacity, do not change who arrives later and do not affect other people's earnings. We also assume changing queue order leaves the underlying gains unchanged. The trial randomized eligibility. We impose the new calendar in simulation, so results describe that modeled scenario.

## 13. Move beyond a table when needed

Age, earnings, time and remaining money can create millions of rarely visited rows. A neural network can share information across similar situations.

Our proposed next algorithm is [Proximal Policy Optimization (PPO)](https://arxiv.org/abs/1707.06347). The **actor** gives the probability of offering. The **critic** estimates the expected remaining return under the current policy. After a batch of simulated years, compare realized outcomes with the critic's expectations. PPO encourages actions that did better than expected while limiting the incentive for very large policy changes. It is a separate algorithm from tabular Q-learning.

Use the same budget, observations, training effort and test streams for ordinary and mixed-calendar PPO. If we add recent intake history to one learner, also test a simple benchmark that updates its arrival forecast.

## 14. Decide what would convince us

**Main test.** Take the same applicants, keep their characteristics and gains attached, and rotate the queue by half its length. Keep the time slots and number of seats fixed. Hold this rotation out of training and tuning. Compare each policy's loss in earnings per applicant against the loss of a simple rule that paces seats using annual averages.

- Report normal-year performance alongside protection under stress. A policy can look stable simply because it performs poorly everywhere.
- Compare multiple training seeds on identical queues. Report typical performance, uncertainty and the date the budget runs out. Replaying the same sample thousands of times does not create thousands of independent trials.
- Check that no policy overspends, no future applicant is visible, and reordering leaves total available gains unchanged. Report how access changes across prior-earnings groups.
- If simpler pacing does just as well, explain when knowledge of the calendar is worth using. That's a useful economic finding.

**First joint exercise.** One person computes the value of waiting at 60% by hand. The other changes the probability in Step 9 and runs the code. Then switch roles and predict the cost of using that policy at 30%. Answers in thousands of dollars are 9.6 for waiting at 60%, and 3.2 in expected regret after the shift.

For the original application of PPO to job training, see [Adusumilli, Geiecke and Schilter, §5.2](https://arxiv.org/pdf/1904.01047v5). Our proposed contribution is the matched timing stress test. Its novelty and real-data results remain open.
