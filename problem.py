'''
- check if solved 
- expand with children 
'''
import copy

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



'''
# Prof Report : "A tile that is next to the
empty grid square can be moved into the empty space, leaving its previous position
empty in turn. "

# EXPAND FUNCTION --> EXPAND(node, problem.OPERATORS) => generate all valid children

- operators = valid moves: up, down, left, right 
- Expand function --> applies a valid operator to curr state and returns new chidren nodes 


General Alg./Idea 
- *** THINK IN TERMS OF THE BLANK MOVING, LEFT, RIGHT UP, OR DOWN
- locate blank space [0]
- Try applying operators
- if movement causes out of bounds -> skip 
- else if it's a valid position -> create a new TreeNode child
- return all valid children

'''

'''
row 0: [1, 2, 3]
row 1: [4, _, 6]
row 2: [7, 5, 8]
'''
def expand(curr_state):

    valid_node_snapshots_arr = []
    blank_row = 0
    blank_col = 0 

    # 1st locate blank space [0]
    for row in range(len(curr_state)): 
        for col in range(len(curr_state[row])): 
            current_square = curr_state[row][col]
            if current_square == 0: 
                blank_row = row
                blank_col = col
                break

    #2nd -  Try applying operators


    # to move blank right, u slide the tile on the right of it to the left 
    
    # move blank right 
    blank_row_right = blank_row; 
    blank_col_right = blank_col + 1; 

    if blank_row_right <= 2 and blank_col_right <=2 and blank_row_right >=0 and blank_col_right >= 0: 
        curr_state_before_swap_RIGHT = copy.deepcopy(curr_state)
        # swap blank with pos x and y + 1
        temp = curr_state_before_swap_RIGHT[blank_row][blank_col+1]
        curr_state_before_swap_RIGHT[blank_row][blank_col] = temp
        curr_state_before_swap_RIGHT[blank_row][blank_col+1] = 0
        valid_node_snapshots_arr.append(curr_state_before_swap_RIGHT)

 

    # move blank left
    blank_row_left = blank_row; 
    blank_col_left = blank_col - 1; 
    if blank_row_left <= 2 and blank_col_left <=2 and blank_row_left >=0 and blank_col_left >= 0: 
        curr_state_before_swap_LEFT = copy.deepcopy(curr_state)
        # swap blank with -> x, y - 1
        temp = curr_state_before_swap_LEFT[blank_row][blank_col-1]
        curr_state_before_swap_LEFT[blank_row][blank_col] = temp
        curr_state_before_swap_LEFT[blank_row][blank_col-1] = 0
        valid_node_snapshots_arr.append(curr_state_before_swap_LEFT)

   

    # move blank up 
    blank_row_up = blank_row - 1 ; 
    blank_col_up = blank_col; 
    if blank_row_up <= 2 and blank_col_up <=2 and blank_row_up >=0 and blank_col_up >= 0: 
        curr_state_before_swap_UP = copy.deepcopy(curr_state) 
        temp = curr_state_before_swap_UP[blank_row-1][blank_col]
        curr_state_before_swap_UP[blank_row][blank_col] = temp
        curr_state_before_swap_UP[blank_row-1][blank_col] = 0
        valid_node_snapshots_arr.append(curr_state_before_swap_UP)

    


    # move blank down 
    blank_row_down = blank_row + 1; 
    blank_col_down = blank_col; 
    if blank_row_down <= 2 and blank_col_down <=2 and blank_row_down >=0 and blank_col_down >= 0: 
        curr_state_before_swap_DOWN = copy.deepcopy(curr_state) 
        temp = curr_state_before_swap_DOWN[blank_row+1][blank_col]
        curr_state_before_swap_DOWN[blank_row][blank_col] = temp
        curr_state_before_swap_DOWN[blank_row+1][blank_col] = 0
        valid_node_snapshots_arr.append(curr_state_before_swap_DOWN)
    
    
    # return all valid children 
    return valid_node_snapshots_arr





    
    



