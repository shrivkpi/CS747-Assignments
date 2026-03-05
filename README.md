# CS747 Programming Assignments

This repository contains implementations and reports for three programming assignments from the CS747 course (Reinforcement Learning).

## Assignment 1 – Multi-Armed Bandits

This assignment focuses on solving the stochastic multi-armed bandit problem using different exploration–exploitation strategies. The implemented algorithms include **Upper Confidence Bound (UCB)**, **KL-UCB**, and **Thompson Sampling**. Their performance is compared using regret vs horizon plots, and additional experiments analyze the behaviour of the **ε-greedy algorithm** and a Thompson-sampling based approach for a costly query set bandit problem. :contentReference[oaicite:0]{index=0}

## Assignment 2 – Markov Decision Processes

This assignment implements algorithms for solving **Markov Decision Processes (MDPs)**, including **Policy Evaluation**, **Howard’s Policy Iteration**, and a **Linear Programming formulation** for computing optimal policies. The assignment also models an **Icy Gridworld environment** by encoding states, transitions, and rewards, and then decoding the optimal policy for navigation. :contentReference[oaicite:1]{index=1}

## Assignment 3 – Policy Design for Autonomous Driving

This assignment designs a controller for a simulated driving environment. The policy uses lane deviation to determine steering and acceleration, and the parameters are optimized using **CMA-ES**. The controller is improved iteratively by adding **PD control for steering** and later introducing a **maximum speed constraint** to improve performance on tracks with sharp turns. :contentReference[oaicite:2]{index=2}
