# 15. Evaluate the multi-agent policy

Evaluate a trained policy in a fresh episode using the same GAMA model and bridge settings as during training. The current [GAMA-PettingZoo package documentation](https://github.com/gama-platform/gama-pettingzoo) describes the headless server workflow.

## Run an evaluation episode

The policy must return one action for every active agent. Use deterministic action selection when the learner supports it. PettingZoo returns reward and episode flags as mappings with the same agent identifiers:

```python
observations, infos = env.reset()
episode_rewards = {agent_id: 0.0 for agent_id in env.agents}

while env.agents:
    actions = {
        agent_id: policy(observations[agent_id])
        for agent_id in env.agents
    }
    observations, rewards, terminations, truncations, infos = env.step(actions)
    for agent_id, reward in rewards.items():
        episode_rewards[agent_id] += reward

print(episode_rewards)
env.close()
```

Use the same action format and observation interpretation as the training policy. Record termination and truncation separately when comparing runs; they represent different episode outcomes in the API.

## Tutorial summary

| Part | Method | Main representation |
|---|---|---|
| [1. Tabular Q-learning](ForagerRL_step1) | GAML implementation | Grid states and a Q-table |
| [2. Continuous forager](ForagerRL_step7) | Gymnasium bridge | Continuous observations and actions |
| [3. Multi-agent foragers](ForagerRL_step12) | PettingZoo parallel interface | Per-agent observations, actions and rewards |

The interface examples follow the current package documentation. The specific multi-agent GAML model and training implementation still need to be validated together before their performance can be assessed.
