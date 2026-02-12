# https://www.geeksforgeeks.org/artificial-intelligence/uniform-cost-search-ucs-in-ai/

'''
all 3 algorithms use the same sudo code format, the only difference is what h(n) returns: 

* uniform cost -> h(n) = 0
* misplaced tile -> h(n) = # of tiles in wrong spot 
* manhattan -> h(n) = sums how far each tile is from where it belongs

general_search(problem, queueing_function):
    nodes = make_queue(make_node(problem.initial_state))
    loop:
        if empty(nodes) → return failure
        node = remove_front(nodes)
        if goal_test(node.state) → return node
        nodes = queueing_function(nodes, expand(node, operators))


"the only difference is how the nodes are placed into the que"
Prof slides BlindSearch P2, page #6 

'''

# from Prof report 
# "Recall that Uniform Cost Search is just A* with h(n) hardcoded to equal zero."

def uniform_cost(curr_state, goal_state):
    return 0




# counts how many tiles are in wrong spot - ignores the blank 
# A* with the Misplaced Tile Heuristic.
# logoc taken from report and https://www.geeksforgeeks.org/artificial-intelligence/8-puzzle-problem-in-ai/
# 1. Misplaced Tile Heuristic (h1)
'''
"
This heuristic counts the number of tiles that are not in 
their correct position compared to the goal state.
"
from geeks for geeks 
AND from Prof report 
"g(n) is set to the number
of tiles not in their current goal state position are counted; in this example, g(n) = 3.
This assigns a number, where lower is better, to node expansion based on how
many misplaced tiles there are after any given position change of the space."
'''

def misplaced_tile(curr_state, goal_state):
    counter = 0
    for row in range(len(curr_state)): 
        for col in range(len(curr_state[row])): 
            current_square = curr_state[row][col]
            goal_sqaure = goal_state[row][col]

            if current_square != 0 and current_square != goal_sqaure: 
                counter = counter + 1
    
    return counter



# https://www.geeksforgeeks.org/dsa/sum-manhattan-distances-pairs-points/
# "The idea is to use two loops: the outer loop picks a point, and the inner loop calculates the Manhattan distance between that point and all other points."
# "The idea for this approach is to decompose the Manhattan distance into two independent sums, one for the difference between x coordinates and the second between y coordinates."

# based on the sudo code from geeksforgeeks this is how manhattan distance works: 
# sums how far each tile from where it belongs 
# counter measures total Dist 
# using nested loop, look at each squre[row][col]
# if square is blank --> skip 
# calcualte where this square should be in goal by searching thru every pos in goal state 
# and save row and col #


def manhattan_distance(curr_state, goal_state):
    distance_btwn_current_and_goal_square = 0
    total_distance = 0
    for row in range(len(curr_state)): 
        for col in range(len(curr_state[row])): 
            current_square = curr_state[row][col]

            if current_square != 0: 
                # find where this square SHOULD BE IN GOAL STATE BY DOING ANOTHER SEARCH 
                for goal_row in range(len(goal_state)): 
                    for goal_col in range(len(goal_state[goal_row])):
                        goal_square = goal_state[goal_row][goal_col]
                        if goal_square == current_square:
                            distance_btwn_current_and_goal_square = abs(row - goal_row) + abs(col - goal_col)
                            total_distance = total_distance + distance_btwn_current_and_goal_square
            
    return total_distance