# 12. From one forager to multiple agents

Part 2 exposes one GAMA forager through Gymnasium. This part uses the [GAMA-PettingZoo package](https://github.com/gama-platform/gama-pettingzoo) to expose several agents through PettingZoo's [Parallel API](https://pettingzoo.farama.org/api/parallel/). In a parallel environment, the policy receives observations for the active agents and supplies an action for each of them in the same step.

The GAMA-PettingZoo README describes a bridge species named `GamaMultiAgent`. It carries per-agent spaces, states, rewards, episode flags and actions in maps keyed by agent identifier. The next step shows the bridge fields and how the model registers agents.

## Parallel interaction

The Python interface follows the PettingZoo parallel step shape:

```python
observations, infos = env.reset()
actions = {
    agent_id: policy(observation)
    for agent_id, observation in observations.items()
}
observations, rewards, terminations, truncations, infos = env.step(actions)
```

This shows one parallel transition. Repeat it until the model's termination or truncation conditions end the episode, then close the environment. Observations, actions, rewards, terminations and truncations are mappings keyed by agent ID. Build each action mapping from the observations returned for the current step. Keep termination and truncation separate so the Python policy can distinguish an environment terminal state from a time limit. Continue to the [multi-agent GAML model](ForagerRL_step13).
