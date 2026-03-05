import numpy as np
import argparse
import sys
sys.stdout.reconfigure(encoding='utf-8')

parser = argparse.ArgumentParser()
parser.add_argument("--gridworld", required=True, help="Path for gridworld.txt")
args = parser.parse_args()

with open(args.gridworld, "r") as file:
	grid = file.readlines()
	
grid = [grid[i].replace(" ", "") for i in range(len(grid))]
grid = [grid[i].replace("\n","") for i in range(len(grid))]

#print(grid)
rows = len(grid) #Number of rows in the grid
columns = len(grid[1]) #Number of columns in the 

validStates = 0
valid_position = []

for i in range(0, rows):
    for j in range(0, columns):
        if grid[i][j] != "W":
            valid_position.append([i, j])
            validStates = validStates + 1

directions = 4  #Number of directions
#Facing Direction follows the following:
# 0 :- Up
# 1 :- Left
# 2 :- Down
# 3 :- Right

numStates = validStates*directions*2

numActions = 4

#Actions follow the following:
# 0 :- Move Forward
# 1 :- Turn Left
# 2 :- Turn Right
# 3 :- Turn Around

R = -1*np.ones((numStates, numActions, numStates))
T = np.zeros((numStates, numActions, numStates))

#Creating a bijection between state and configuration using Row Major Indexing
def statemap(position, direction, key):
    return 2*(directions*(position) + direction) + key

def pos(i, j):
    return valid_position.index([i, j])

end = []

for i in range(1, rows-1): #Not considering the boundary walls
    for j in range(1, columns-1): #Not considering the boundary walls
        if grid[i][j] == "W":
            continue
        if grid[i][j] == "g":
            end.append(i)
            end.append(j)
        for dirn in range(0, 4):
            for key in range(0, 2):
                if key == 0:
                    if grid[i][j] == "_" or grid[i][j] == "s" or grid[i][j] == ">" or grid[i][j] == "v" or grid[i][j] == "<" or grid[i][j] == "^":
                        #Giving Transition Values for 0 action
                        if dirn == 0: #Facing up
                            if (grid[i-1][j] == "W" or grid[i-1][j] == "d"):
                                T[statemap(pos(i,j), dirn, key), 0, statemap(pos(i,j), dirn, key)] = 1

                            elif (grid[i-2][j] == "W" or grid[i-2][j] == "d"):
                                if grid[i-1][j] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-1, j), dirn, key+1)] = 1
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-1, j), dirn, key)] = 1
                            
                            elif (grid[i-3][j] == "W" or grid[i-3][j] == "d"):
                                if grid[i-1][j] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-1, j), dirn, key+1)] = 0.5
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-1, j), dirn, key)] = 0.5

                                if grid[i-2][j] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-2, j), dirn, key+1)] = 0.5
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-2, j), dirn, key)] = 0.5

                            else:
                                if grid[i-1][j] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-1, j), dirn, key+1)] = 0.5
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-1, j), dirn, key)] = 0.5
                                if grid[i-2][j] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-2, j), dirn, key+1)] = 0.3
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-2, j), dirn, key)] = 0.3
                                if grid[i-3][j] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-3, j), dirn, key+1)] = 0.2
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-3, j), dirn, key)] = 0.2

                        elif dirn == 1: #Facing left
                            if (grid[i][j-1] == "W" or grid[i][j-1] == "d"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j), dirn, key)] = 1

                            elif (grid[i][j-2] == "W" or grid[i][j-2] == "d"):
                                if grid[i][j-1] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-1), dirn, key+1)] = 1
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-1), dirn, key)] = 1
                            
                            elif (grid[i][j-3] == "W" or grid[i][j-3] == "d"):
                                if grid[i][j-1] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-1), dirn, key+1)] = 0.5
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-1), dirn, key)] = 0.5
                                if grid[i][j-2] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-2), dirn, key+1)] = 0.5
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-2), dirn, key)] = 0.5

                            else:
                                if grid[i][j-1] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-1), dirn, key+1)] = 0.5
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-1), dirn, key)] = 0.5
                                if grid[i][j-2] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-2), dirn, key+1)] = 0.3
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-2), dirn, key)] = 0.3
                                if grid[i][j-3] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-3), dirn, key+1)] = 0.2
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-3), dirn, key)] = 0.2

                        elif dirn == 2: #Facing Down
                            if (grid[i+1][j] == "W" or grid[i+1][j] == "d"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j), dirn, key)] = 1

                            elif (grid[i+2][j] == "W" or grid[i+2][j] == "d"):
                                if grid[i+1][j] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+1, j), dirn, key+1)] = 1
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+1, j), dirn, key)] = 1
                            
                            elif (grid[i+3][j] == "W" or grid[i+3][j] == "d"):
                                if grid[i+1][j] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+1, j), dirn, key+1)] = 0.5
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+1, j), dirn, key)] = 0.5

                                if grid[i+2][j] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+2, j), dirn, key+1)] = 0.5
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+2, j), dirn, key)] = 0.5

                            else:
                                if grid[i+1][j] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+1, j), dirn, key+1)] = 0.5
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+1, j), dirn, key)] = 0.5
                                if grid[i+2][j] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+2, j), dirn, key+1)] = 0.3
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+2, j), dirn, key)] = 0.3
                                if grid[i+3][j] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+3, j), dirn, key+1)] = 0.2
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+3, j), dirn, key)] = 0.2
                        
                        elif dirn == 3: #Facing Right
                            if (grid[i][j+1] == "W" or grid[i][j+1] == "d"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j), dirn, key)] = 1

                            elif (grid[i][j+2] == "W" or grid[i][j+2] == "d"):
                                if grid[i][j+1] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+1), dirn, key+1)] = 1
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+1), dirn, key)] = 1
                            
                            elif (grid[i][j+3] == "W" or grid[i][j+3] == "d"):
                                if grid[i][j+1] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+1), dirn, key+1)] = 0.5
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+1), dirn, key)] = 0.5
                                if grid[i][j+2] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+2), dirn, key+1)] = 0.5
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+2), dirn, key)] = 0.5

                            else:
                                if grid[i][j+1] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+1), dirn, key+1)] = 0.5
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+1), dirn, key)] = 0.5
                                if grid[i][j+2] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+2), dirn, key+1)] = 0.3
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+2), dirn, key)] = 0.3
                                if grid[i][j+3] == "k":
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+3), dirn, key+1)] = 0.2
                                else:
                                    T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+3), dirn, key)] = 0.2
                    #Transition values for action 1, 2 and 3:
                    T[statemap(pos(i, j), dirn, key), 1, statemap(pos(i, j), (dirn+1)%4, key)] = 0.9
                    T[statemap(pos(i, j), dirn, key), 1, statemap(pos(i, j), (dirn+2)%4, key)] = 0.1
                    T[statemap(pos(i, j), dirn, key), 2, statemap(pos(i, j), (dirn+3)%4, key)] = 0.9
                    T[statemap(pos(i, j), dirn, key), 2, statemap(pos(i, j), (dirn+2)%4, key)] = 0.1
                    T[statemap(pos(i, j), dirn, key), 3, statemap(pos(i, j), (dirn+1)%4, key)] = 0.1
                    T[statemap(pos(i, j), dirn, key), 3, statemap(pos(i, j), (dirn+2)%4, key)] = 0.8
                    T[statemap(pos(i, j), dirn, key), 3, statemap(pos(i, j), (dirn+3)%4, key)] = 0.1
                elif key == 1:
                    if grid[i][j] == "_" or grid[i][j] == "s" or grid[i][j] == ">" or grid[i][j] == "v" or grid[i][j] == "<" or grid[i][j] == "^":
                        #Giving Transition Values for 0 action
                        if dirn == 0: #Facing up
                            if (grid[i-1][j] == "W"):
                                T[statemap(pos(i,j), dirn, key), 0, statemap(pos(i,j), dirn, key)] = 1

                            elif (grid[i-2][j] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-1, j), dirn, key)] = 1
                            
                            elif (grid[i-3][j] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-1, j), dirn, key)] = 0.5
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-2, j), dirn, key)] = 0.5

                            else:
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-1, j), dirn, key)] = 0.5
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-2, j), dirn, key)] = 0.3
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-3, j), dirn, key)] = 0.2

                        elif dirn == 1: #Facing left
                            if (grid[i][j-1] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j), dirn, key)] = 1

                            elif (grid[i][j-2] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-1), dirn, key)] = 1
                            
                            elif (grid[i][j-3] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-1), dirn, key)] = 0.5
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-2), dirn, key)] = 0.5

                            else:
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-1), dirn, key)] = 0.5
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-2), dirn, key)] = 0.3
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-3), dirn, key)] = 0.2

                        elif dirn == 2: #Facing Down
                            if (grid[i+1][j] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j), dirn, key)] = 1

                            elif (grid[i+2][j] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+1, j), dirn, key)] = 1
                            
                            elif (grid[i+3][j] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+1, j), dirn, key)] = 0.5
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+2, j), dirn, key)] = 0.5

                            else:
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+1, j), dirn, key)] = 0.5
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+2, j), dirn, key)] = 0.3
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+3, j), dirn, key)] = 0.2
                        
                        elif dirn == 3: #Facing Right
                            if (grid[i][j+1] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j), dirn, key)] = 1

                            elif (grid[i][j+2] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+1), dirn, key)] = 1
                            
                            elif (grid[i][j+3] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+1), dirn, key)] = 0.5
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+2), dirn, key)] = 0.5

                            else:
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+1), dirn, key)] = 0.5
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+2), dirn, key)] = 0.3
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+3), dirn, key)] = 0.2

                    elif grid[i][j] == "k": #If he comes to the key block, Any action taken will lead to going from key to key+1
                        #For action value 0
                        if dirn == 0: #Facing up
                            if (grid[i-1][j] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j), dirn, key)] = 1

                            elif (grid[i-2][j] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-1, j), dirn, key)] = 1
                            
                            elif (grid[i-3][j] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-1, j), dirn, key)] = 0.5
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-2, j), dirn, key)] = 0.5

                            else:
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-1, j), dirn, key)] = 0.5
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-2, j), dirn, key)] = 0.3
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i-3, j), dirn, key)] = 0.2

                        elif dirn == 1: #Facing left
                            if (grid[i][j-1] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j), dirn, key)] = 1

                            elif (grid[i][j-2] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-1), dirn, key)] = 1
                            
                            elif (grid[i][j-3] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-1), dirn, key)] = 0.5
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-2), dirn, key)] = 0.5

                            else:
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-1), dirn, key)] = 0.5
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-2), dirn, key)] = 0.3
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j-3), dirn, key)] = 0.2

                        elif dirn == 2: #Facing Down
                            if (grid[i+1][j] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j), dirn, key)] = 1

                            elif (grid[i+2][j] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+1, j), dirn, key)] = 1
                            
                            elif (grid[i+3][j] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+1, j), dirn, key)] = 0.5
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+2, j), dirn, key)] = 0.5

                            else:
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+1, j), dirn, key)] = 0.5
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+2, j), dirn, key)] = 0.3
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i+3, j), dirn, key)] = 0.2
                        
                        elif dirn == 3: #Facing Right
                            if (grid[i][j+1] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j), dirn, key)] = 1

                            elif (grid[i][j+2] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+1), dirn, key)] = 1

                            elif (grid[i][j+3] == "W"):
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+1), dirn, key)] = 0.5
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+2), dirn, key)] = 0.5

                            else:
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+1), dirn, key)] = 0.5
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+2), dirn, key)] = 0.3
                                T[statemap(pos(i, j), dirn, key), 0, statemap(pos(i, j+3), dirn, key)] = 0.2
                    #Transition values for action 1, 2 and 3:
                    T[statemap(pos(i, j), dirn, key), 1, statemap(pos(i, j), (dirn+1)%4, key)] = 0.9
                    T[statemap(pos(i, j), dirn, key), 1, statemap(pos(i, j), (dirn+2)%4, key)] = 0.1
                    T[statemap(pos(i, j), dirn, key), 2, statemap(pos(i, j), (dirn+3)%4, key)] = 0.9
                    T[statemap(pos(i, j), dirn, key), 2, statemap(pos(i, j), (dirn+2)%4, key)] = 0.1
                    T[statemap(pos(i, j), dirn, key), 3, statemap(pos(i, j), (dirn+1)%4, key)] = 0.1
                    T[statemap(pos(i, j), dirn, key), 3, statemap(pos(i, j), (dirn+2)%4, key)] = 0.8
                    T[statemap(pos(i, j), dirn, key), 3, statemap(pos(i, j), (dirn+3)%4, key)] = 0.1
                            
gamma = 1

print("numStates", numStates)
print("numActions", numActions)
print("end", pos(end[0], end[1]))
for i in range(0, numStates):
    for j in range(0, numStates):
        for actions in range(0, numActions):
            if T[i, actions, j] > 0:
                print("transition",i, actions, j, R[i,actions,j],T[i,actions,j])
print("mdptype episodic")
print("discount", gamma)