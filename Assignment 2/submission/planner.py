import numpy as np
import argparse
import pulp
import random

#Extracting policy
def get_policy(policy_path):
    with open(policy_path, "r") as file:
        policy = [int(line) for line in file]
    return policy

#Evaluates a given policy
def policy_evaluation(numStates, transition, reward, gamma, policy):
    V_prev = np.zeros(numStates)
    threshold = 1e-9
    while True:
        V_next = np.zeros(numStates)
        for i in range(numStates):
            for j in range(numStates):
                V_next[i] = V_next[i] + (transition[i, policy[i], j])*(reward[i, policy[i], j] + gamma*V_prev[j])
        if max(abs(V_next - V_prev)) <= threshold:
            V_prev = V_next
            break
        V_prev = V_next

    return V_next

#Howards Policy Iteration
def hpi(numStates, numActions, transition, reward, gamma):
    optimal_policy = []
    for i in range(numStates):
        optimal_policy.append(int(random.choice(range(numActions))))
    optimal_policy_prev = []
    optimal_value = np.zeros(numStates)
    while True:
        optimal_policy_prev = optimal_policy.copy()
        optimal_value = policy_evaluation(numStates, transition, reward, gamma, optimal_policy_prev)
        action_value = np.zeros((numStates, numActions))
        for i in range(0, numStates):
            for j in range(0, numActions):
                for k in range(0, numStates):
                    action_value[i, j] += transition[i, j, k]*(reward[i, j, k] + gamma*optimal_value[k])
        for i in range(0, numStates):
            for j in range(0, numActions):
                if action_value[i, j] > optimal_value[i]:
                    optimal_policy[i] = j
                    optimal_value[i] = action_value[i, j]

        if optimal_policy == optimal_policy_prev:
            break
    
    return optimal_value, optimal_policy

#Linear Programming Method
def lp(numStates, numActions, transition, reward, gamma):
    model = pulp.LpProblem("Maximize_V", pulp.LpMaximize)
    
    V = [pulp.LpVariable(f"V_{i}") for i in range(numStates)]

    model += -sum(V), "Objective"

    for i in range(numStates):
        for j in range(numActions):
            V_dash = 0  
            for k in range(numStates):
                if transition[i, j, k] != 0:
                    V_dash += transition[i, j, k] * (reward[i, j, k] + gamma * V[k])
            model += V_dash <= V[i]

    model.solve(pulp.PULP_CBC_CMD(msg=False))

    optimal_V = np.array([V[i].varValue for i in range(numStates)])

    Q = np.zeros((numStates, numActions))
    for i in range(numStates):
        for j in range(numActions):
            for k in range(numStates):
                Q[i, j] += transition[i, j, k] * (reward[i, j, k] + gamma * optimal_V[k])

    optimal_policy = np.zeros(numStates, dtype=int)
    for i in range(numStates):
        best_action = np.argmax(Q[i])
        optimal_policy[i] = int(best_action)

    return optimal_V, optimal_policy

#Output format for Autograder
def output(numStates, numActions, transition, reward, gamma, algorithm, policy_arg):
    if policy_arg:
        policy = get_policy(policy_arg)
        value = policy_evaluation(numStates, transition, reward, gamma, policy)
        for i in range(numStates):
            print(value[i], policy[i])
        return

    if algorithm == "hpi":
        value, policy = hpi(numStates, numActions, transition, reward, gamma)
        for i in range(numStates):
            print(value[i], policy[i])
    else:
        value, policy = lp(numStates, numActions, transition, reward, gamma)
        for i in range(numStates):
            print(value[i], policy[i])

parser = argparse.ArgumentParser()
parser.add_argument("--mdp", required=True, help="Path for mdp file")
group = parser.add_mutually_exclusive_group()
group.add_argument("--algorithm", help="hpi or lp, Default is lp")
group.add_argument("--policy", help="Path for policy file")
args = parser.parse_args()

with open(args.mdp, "r") as file:
    mdp = file.readlines()

mdp = [mdp[i].replace("\n", "") for i in range(len(mdp))]

#Extracting numStates, numActions, gamma
numStates = int(mdp[0].split()[1])
numActions = int(mdp[1].split()[1])
gamma = float(mdp[-1].split()[1])

del mdp[0]
del mdp[0]
del mdp[0]
del mdp[-1]
del mdp[-1]

#Extracting transition and reward
transition = np.zeros((numStates, numActions, numStates))
reward = np.zeros((numStates, numActions, numStates))

for i in range(len(mdp)):
    value = mdp[i].split()
    transition[int(value[1]), int(value[2]), int(value[3])] = value[5]
    reward[int(value[1]), int(value[2]), int(value[3])] = value[4]
    
output(numStates, numActions, transition, reward, gamma, args.algorithm, args.policy)