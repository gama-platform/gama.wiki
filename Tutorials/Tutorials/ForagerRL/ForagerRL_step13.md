# 13. The multi-agent GAML bridge

The [GAMA-PettingZoo package README](https://github.com/gama-platform/gama-pettingzoo) defines a `GamaMultiAgent` species as the model-side interface. It holds one entry per agent in maps for spaces, observations, rewards, termination flags and actions.

## Define the bridge species

Use the field names and data keys expected by the package:

```gaml
species GamaMultiAgent {
    map<string, unknown> action_spaces;
    map<string, unknown> observation_spaces;
    list<string> agents_list;
    map<string, unknown> states;
    map<string, float> rewards;
    map<string, bool> terminated;
    map<string, bool> truncated;
    map<string, unknown> infos;
    map<string, unknown> next_actions;
    map<string, unknown> data;

    action update_data {
        data <- [
            "States"::states,
            "Rewards"::rewards,
            "Terminated"::terminated,
            "Truncated"::truncated,
            "Infos"::infos,
            "Agents"::agents_list
        ];
    }
}
```

## Register the agents and their spaces

Create one bridge agent and register the identifiers used by the model and Python policy. Each agent needs an action-space and observation-space entry whose definitions match the values produced and consumed by the model.

```gaml
global {
    init {
        create GamaMultiAgent {
            agents_list <- ["forager_0", "forager_1"];
            action_spaces <- [
                "forager_0"::["type"::"Box", "low"::[-1.0, -1.0], "high"::[1.0, 1.0], "shape"::[2], "dtype"::"float"],
                "forager_1"::["type"::"Box", "low"::[-1.0, -1.0], "high"::[1.0, 1.0], "shape"::[2], "dtype"::"float"]
            ];
            observation_spaces <- [
                "forager_0"::["type"::"Box", "low"::0.0, "high"::1.0, "shape"::[15], "dtype"::"float"],
                "forager_1"::["type"::"Box", "low"::0.0, "high"::1.0, "shape"::[15], "dtype"::"float"]
            ];
        }
    }
}
```

During each simulation cycle, the model reads each agent's action from `next_actions`, updates its state and reward, sets `terminated` or `truncated` when appropriate, then calls `update_data` to publish the resulting maps. The package README provides a general model example; the sensor and reward calculations for a particular forager model must match its declared spaces.

The bridge supports per-agent space definitions. The two foragers here use the same shapes, but the map entries can describe different spaces when a model requires them. Continue to [training multiple agents](ForagerRL_step14).
