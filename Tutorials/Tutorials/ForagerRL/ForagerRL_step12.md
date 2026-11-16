# 12. From one forager to multiple agents

Part 2 exposes one GAMA forager through Gymnasium. This part uses the [GAMA-PettingZoo package](https://github.com/gama-platform/gama-pettingzoo) to expose several agents through PettingZoo's [Parallel API](https://pettingzoo.farama.org/api/parallel/). In a parallel environment, the policy receives observations for the active agents and supplies an action for each of them in the same step.

The GAMA-PettingZoo README describes a bridge species named `GamaMultiAgent`. It carries per-agent spaces, states, rewards, episode flags and actions in maps keyed by agent identifier. The next step shows the bridge fields and how the model registers agents.

## Parallel interaction

The Python interface follows the PettingZoo parallel step shape:

```python
observations, infos = env.reset()

while env.agents:
    actions = {
        agent_id: policy(observations[agent_id])
        for agent_id in env.agents
    }
    observations, rewards, terminations, truncations, infos = env.step(actions)

env.close()
```

The observations, actions, rewards, terminations and truncations are mappings keyed by agent ID. The set of active agents may change during an episode, so build the actions from `env.agents` each time. Continue to the [multi-agent GAML model](ForagerRL_step13).
