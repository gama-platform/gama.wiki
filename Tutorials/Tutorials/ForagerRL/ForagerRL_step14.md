# 14. Training with a parallel environment

Install the Python requirements listed by the current [GAMA-PettingZoo README](https://github.com/gama-platform/gama-pettingzoo). The README currently specifies Python 3.10–3.12 and shows GAMA's headless server on port `1001`.

```sh
gama-headless.bat -socket 1001
```

On Linux or macOS, use `gama-headless.sh -socket 1001`. The package's Python environment must connect to that same host and port.

## Connect to GAMA

`GamaParallelEnv` is the environment class provided by the package. Set the GAML model path, experiment name, server host and port:

```python
from gama_pettingzoo.gama_parallel_env import GamaParallelEnv

env = GamaParallelEnv(
    gaml_experiment_path="path/to/forager_model.gaml",
    gaml_experiment_name="main",
    gama_ip_address="localhost",
    gama_port=1001,
)
observations, infos = env.reset()
```

The bridge returns observations keyed by agent ID. Build an action for every currently active agent, then submit the mapping in one call:

```python
actions = {
    agent_id: policy(observation)
    for agent_id, observation in observations.items()
}
observations, rewards, terminations, truncations, infos = env.step(actions)
```

Repeat the interaction for each step of the episode, using the observations returned by the previous call to build the next action mapping. End the episode when the model reports termination or truncation for its agents, then close the environment.

## Choose a learning policy

The bridge accepts per-agent actions; it does not require a particular reinforcement-learning algorithm or network arrangement. A shared policy can be called once per observation, while independent policies can use the agent ID to select separate models. Parameter sharing is a learner design choice, and its performance depends on the model and training data.

The PettingZoo [Parallel API](https://pettingzoo.farama.org/api/parallel/) describes the dictionary-based `reset` and `step` results. The package README links examples and defines the GAMA-side `GamaMultiAgent` contract. Continue to [evaluate a multi-agent policy](ForagerRL_step15).
