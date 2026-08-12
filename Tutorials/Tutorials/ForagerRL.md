# The Smart Forager — Reinforcement Learning in GAMA

By **Killian Trouillet**

Welcome to the comprehensive tutorial on **Reinforcement Learning** with the GAMA platform. You will build a forager agent that learns to navigate toward food while avoiding obstacles — from a simple grid world to a continuous environment trained with Deep RL.

---

## Part 1: Internal RL (GAML only)

Build a tabular Q-Learning agent entirely in GAML, step by step:

1. [**Step 1: The Grid World**](ForagerRL_step1) — Create the 10×10 environment with food and obstacles.
2. [**Step 2: The Forager Agent**](ForagerRL_step2) — Define a simple agent that moves randomly.
3. [**Step 3: Rewards and Episodes**](ForagerRL_step3) — Implement the reward system and simulation resets.
4. [**Step 4: The Q-Table**](ForagerRL_step4) — Set up the agent's memory using `map<string, float>`.
5. [**Step 5: Q-Learning Algorithm**](ForagerRL_step5) — Implement the Bellman equation and ε-greedy policy.
6. [**Step 6: Visualization & Automatic Test**](ForagerRL_step6) — Add charts, heatmaps, and evaluate the learned policy.

![Expected console output after training and testing](resources/images/tutorials/forager_step6.png)

---

## Part 2: Deep RL with Gymnasium — Continuous Forager

In this part, we move from the grid world to a **continuous environment** and train a neural network using **PPO** via the `gama-gymnasium` Python bridge.

7. [**Step 7: Introduction & The Continuous World**](ForagerRL_step7) — Why Deep RL? Architecture overview. Continuous world setup.
8. [**Step 8: The GymAgent Bridge**](ForagerRL_step8) — The bridge species, spaces, and GAMA↔Python communication.
9. [**Step 9: Sensors, Movement & Rewards**](ForagerRL_step9) — Ray-cast sensors, velocity actions, reward shaping. Complete GAML model.
10. [**Step 10: Headless Training with PPO**](ForagerRL_step10) — Python script, PPO explained, training process.
11. [**Step 11: Testing in GAMA GUI**](ForagerRL_step11) — Load and visualize the trained policy. Summary.

---

## Part 3: Multi-Agent Deep RL with PettingZoo — Cooperative Foragers

In this part, we extend the continuous world to **multiple foragers** that must cooperate: using `gama-pettingzoo` and a single parameter-shared PPO network, both agents must reach the food **together**.

12. [**Step 12: From Single Agent to Multi-Agent**](ForagerRL_step12) — PettingZoo Parallel API, `PetzAgent` bridge, cooperative reward design.
13. [**Step 13: The Multi-Agent GAML Model**](ForagerRL_step13) — Multi-forager species, observation sharing, reward logic.
14. [**Step 14: Training Multiple Agents**](ForagerRL_step14) — Parameter-shared PPO, batch inference, building the environment with `make_parallel_env()`.
15. [**Step 15: Testing & Tutorial Summary**](ForagerRL_step15) — GUI testing, success criteria, recap of all 3 parts.
16. [**Step 16: Stress Test with 10 Agents**](ForagerRL_step16) — The same shared policy driving ten foragers at once.
