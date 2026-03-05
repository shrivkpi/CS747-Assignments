import numpy as np
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--mdp", required=True, help="Path for mdp file")
parser.add_argument("--value-policy", required=True, help="Give output from planner.py here")
parser.add_argument("--gridworld", required=True, help="Path for gridworld file")
args = parser.parse_args()

grids = []
temp_grid = []

#To match the given syntax of testcase files
with open(args.gridworld, "r") as file:
	while True:
		grid = file.readline()
		if not grid:
			grids.append(temp_grid)
			temp_grid = []
			break
		if grid[0] != "T":
			temp_grid.append(grid)
		elif grid[0] == "T":
			grids.append(temp_grid)
			temp_grid = []

del grids[0]
del grids[0]

with open(args.value_policy, "r") as file:
	policy = file.readlines()

testcases = 5

for i in range(0, testcases):
	grid = grids[i]
	grid = [grid[i].replace(" ", "") for i in range(len(grid))]
	grid = [grid[i].replace("\n","") for i in range(len(grid))]

	action_val = [int(policy[i].split()[1]) for i in range(len(policy))]

	rows = len(grid) #Number of rows in the grid
	columns = len(grid[1]) #Number of columns in the grid

	directions = 4  #Number of directions
	#Facing Direction follows the following:
	# 0 :- Up
	# 1 :- Left
	# 2 :- Down
	# 3 :- Right

	validStates = 0
	valid_position = []
	found_state = False
	req_state = []
	key_indicator = 1

	for i in range(0, rows):
		for j in range(0, columns):
			if grid[i][j] != "W":
				valid_position.append([i, j])
				validStates = validStates + 1
			if not req_state:
				if grid[i][j] == '^' or grid[i][j] == ">" or grid[i][j] == "v" or grid[i][j] == "<":
						req_state.append(i)
						req_state.append(j)
						req_state.append(grid[i][j])
						found_state = True
			if grid[i][j] == "k":
				key_indicator = 0
			

	numStates = validStates*directions*2

	numActions = 4

	def statemap(position, direction, key):
		return 2*(directions*(position) + direction) + key

	def pos(i, j):
		return valid_position.index([i, j])

	position_req = pos(req_state[0], req_state[1])

	if req_state[2] == "^":
		print(action_val[statemap(position_req, 0, key_indicator)])
	elif req_state[2] == "<":
		print(action_val[statemap(position_req, 1, key_indicator)])
	elif req_state[2] == "v":
		print(action_val[statemap(position_req, 2, key_indicator)])
	elif req_state[2] == ">":
		print(action_val[statemap(position_req, 3, key_indicator)])