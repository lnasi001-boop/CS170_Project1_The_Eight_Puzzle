'''
- check if solved 
- expand with children 
'''

# check if curr_state = goal_state
# go thru each [row,col] for curr state and goal state and check if matching 
# if any one does not match, return false

def goal_test(curr_state, goal_state):
    for row in range(len(curr_state)): 
        for col in range(len(curr_state[row])): 
            current_square = curr_state[row][col]
            goal_sqaure = goal_state[row][col]

            if current_square != goal_sqaure: 
                return False
    
    return True

