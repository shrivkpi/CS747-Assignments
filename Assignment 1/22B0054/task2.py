"""
NOTE: You are only allowed to edit this file between the lines that say:
    # START EDITING HERE
    # END EDITING HERE

This file contains the CostlySetBanditsAlgo class. Here are the method details:
    - __init__(self, num_arms, horizon): This method is called when the class
        is instantiated. Here, you can add any other member variables that you
        need in your algorithm.
    
    - give_query_set(self): This method is called when the algorithm needs to
        provide a query set to the oracle. The method should return an array of 
        arm indices that specifies the query set.
    
    - get_reward(self, arm_index, reward): This method is called just after the 
        give_query_set method. The method should update the algorithm's internal
        state based on the arm that was pulled and the reward that was received.
"""

import numpy as np
from task1 import Algorithm
# START EDITING HERE
# END EDITING HERE

class CostlySetBanditsAlgo(Algorithm):
    def __init__(self, num_arms, horizon):
        # You can add any other variables you need here
        self.num_arms = num_arms
        self.horizon = horizon
        # START EDITING HERE
        
        # For Thompson Sampling
        self.success = np.zeros(num_arms)  # Success count for each arm.
        self.failure = np.zeros(num_arms)   # Failure count for each arm.
        # END EDITING HERE
    
    def give_query_set(self):
        #Thompson sampling.
        thompson_samples = np.array([np.random.beta(self.success[i]+1, self.failure[i]+1) for i in range(self.num_arms)])
        
        # Sorting samples
        sorted_indices = np.argsort(thompson_samples)[::-1]  # highest first
        
        # For getting the most optimal subset
        best_net_reward = -np.inf
        best_set = None


        for k in range(1, self.num_arms + 1):
            candidate_set = sorted_indices[:k]
            avg_score = np.mean(thompson_samples[candidate_set])
            cost = 1 / k  # Cost of querying a set of size k.
            net_reward = avg_score - cost
            if net_reward > best_net_reward:
                best_net_reward = net_reward
                best_set = candidate_set
        
        return best_set
        #END EDITING HERE

    def get_reward(self, arm_index, reward):
        # START EDITING HERE
        if reward == 1:
            self.success[arm_index] += 1
        else:
            self.failure[arm_index] += 1
        #END EDITING HERE