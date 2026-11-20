# 15. Evaluate the multi-agent policy

Evaluate a trained policy in a fresh episode using the same GAMA model and bridge settings as during training. The current [GAMA-PettingZoo package documentation](https://github.com/gama-platform/gama-pettingzoo) describes the headless server workflow.

## Run an evaluation episode

The policy must return one action for every active agent. Use deterministic action selection when the learner supports it. PettingZoo returns reward and episode flags as mappings with the same agent identifiers:

```python
observations, infos = env.reset()
agent_ids = list(observations)
episode_rewards = {agent_id: 0.0 for agent_id in agent_ids}
max_steps = 1000

for _ in range(max_steps):
    if not observations:
        break
    actions = {
        agent_id: policy(observation)
        for agent_id, observation in observations.items()
    }
    observations, rewards, terminations, truncations, infos = env.step(actions)
    for agent_id, reward in rewards.items():
        episode_rewards[agent_id] += reward
    if all(
        terminations.get(agent_id, False) or truncations.get(agent_id, False)
        for agent_id in episode_rewards
    ):
        break

print(episode_rewards)
env.close()
```

Set `max_steps` to a positive episode limit appropriate for the model. The loop stops when all agents report termination or truncation, when the observations become empty, or when that limit is reached. Use the same action format and observation interpretation as the training policy. Record termination and truncation separately when comparing runs; they represent different episode outcomes in the API.

## Tutorial summary

| Part | Method | Main representation |
|---|---|---|
| [1. Tabular Q-learning](ForagerRL_step1) | GAML implementation | Grid states and a Q-table |
| [2. Continuous forager](ForagerRL_step7) | Gymnasium bridge | Continuous observations and actions |
| [3. Multi-agent foragers](ForagerRL_step12) | PettingZoo parallel interface | Per-agent observations, actions and rewards |

The interface examples follow the current package documentation. The specific multi-agent GAML model and training implementation still need to be validated together before their performance can be assessed.
