# 16. Evaluate with ten agents

Increase the agent list in the GAML model to evaluate the environment with ten foragers. The bridge's `agents_list` and the per-agent space maps must use the same identifiers.

```gaml
list<string> agent_ids <- [
    "forager_0", "forager_1", "forager_2", "forager_3", "forager_4",
    "forager_5", "forager_6", "forager_7", "forager_8", "forager_9"
];
```

Initialize each forager in a valid location and provide an observation and action-space entry for every ID. During evaluation, build the action mapping from the observations returned for the current step.

```python
observations, infos = env.reset()
actions = {
    agent_id: policy(observation)
    for agent_id, observation in observations.items()
}
observations, rewards, terminations, truncations, infos = env.step(actions)
```

A policy trained with fewer agents is not, by itself, evidence that the ten-agent model will work. Evaluate it with the larger model, inspect per-agent outcomes, and retrain or adjust the model if the observations, action spaces or task differ from training.

This is an evaluation procedure, not a reported training result. Use the GAMA-PettingZoo [model interface](https://github.com/gama-platform/gama-pettingzoo) and [PettingZoo Parallel API](https://pettingzoo.farama.org/api/parallel/) when configuring the environment.
