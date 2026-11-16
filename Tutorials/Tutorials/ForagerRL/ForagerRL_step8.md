# 8. The GymAgent bridge

The `gama-gymnasium` package connects a GAMA model to the Gymnasium API. The GAMA model exposes its action space, observation space and transition results through an agent species named `GymAgent`.

## Define `GymAgent`

The package's [model interface](https://github.com/gama-platform/gama-gymnasium) uses these fields and the `update_data` action:

```gaml
species GymAgent {
    map<string, unknown> action_space;
    map<string, unknown> observation_space;
    unknown state;
    float reward;
    bool terminated;
    bool truncated;
    map<string, unknown> info;
    unknown next_action;
    map<string, unknown> data;

    action update_data {
        data <- [
            "State"::state,
            "Reward"::reward,
            "Terminated"::terminated,
            "Truncated"::truncated,
            "Info"::info
        ];
    }
}
```

Set `action_space` and `observation_space` when creating the bridge agent. Their descriptions must match the actions and observations used by the model. This tutorial's continuous forager uses a two-value action and a 13-value observation; the next step defines how the forager calculates them.

After the model updates the state, reward and episode flags, call `update_data` so the bridge can return those values to Python. Keep the data keys and capitalization shown in the model interface.

## Run the bridge

Install `gama-gymnasium` and its dependencies, then start GAMA's headless server on a port chosen for the environment. The package README currently demonstrates port `6868`:

```sh
gama-headless.sh -socket 6868
```

On Windows, use `gama-headless.bat -socket 6868`. The Python environment connects to the same port. See the [package README](https://github.com/gama-platform/gama-gymnasium) for its current Python call and requirements.

The complete model in this stage adds the bridge species and the experiment configuration to the continuous-world model. The forager's movement, observation and reward actions are completed in [step 9](ForagerRL_step9).
