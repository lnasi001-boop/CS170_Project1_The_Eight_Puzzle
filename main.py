#main.py — the user interface and search driver:
#The main() function (puzzle mode selection, user input)
#init_default_puzzle_mode() (picking default puzzles)
#select_and_init_algorithm() (picking which heuristic)
#general_search() (the pseudocode search algorithm)
#The default puzzle states (trivial, veryEasy, easy, etc.)
#The eight_goal_state


import TreeNode
import heapq as heap_que
import problem 



# because it sort of acts like a min heap
# Below are some built-in puzzles to allow quick testing.
trivial = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
    ]


veryEasy = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 0, 8]
    ]

easy = [
    [1, 2, 0],
    [4, 5, 3],
    [7, 8, 6]
    ]

doable = [
    [0, 1, 2],
    [4, 5, 3],
    [7, 8, 6]
    ]

oh_boy = [
    [8, 7, 1],
    [6, 0, 2],
    [5, 4, 3]
    ]

eight_goal_state = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
    ]


def main():
    puzzle_mode = input("Welcome to an 8-Puzzle Solver. Type '1' to use a default puzzle, or '2' to create your own." + '\n')
    
    if puzzle_mode == "1":
        #select_and_init_algorithm(init_default_puzzle_mode())
         print("************ OPTION 1 SELECTED - DEFAULT/PRE-BUILT PUZZLE ************" + '\n')
    
    if puzzle_mode == "2": 
        print("************ OPTION 2 SELECTED - CUSTOM PUZZLE ************ " + '\n')
        print("Enter your puzzle, using a zero to represent the blank. " +
        "Please only enter valid 8-puzzles. Enter the puzzle demilimiting " +
        "the numbers with a space. RET only when finished." + '\n')
        
        
        puzzle_row_one = input("Enter the first row: ") # "1 9 7" <-- passed as string 
        puzzle_row_two = input("Enter the second row: ")
        puzzle_row_three = input("Enter the third row: ")

        puzzle_row_one = puzzle_row_one.split() # ["1", "9", "7"] --> list of strings 
        puzzle_row_two = puzzle_row_two.split()
        puzzle_row_three = puzzle_row_three.split()

        for i in range(0, 3):
            puzzle_row_one[i] = int(puzzle_row_one[i])  # [1, 9, 7] --> convt list of strings to list of integers 
            puzzle_row_two[i] = int(puzzle_row_two[i])
            puzzle_row_three[i] = int(puzzle_row_three[i])
        
        user_puzzle = [puzzle_row_one, puzzle_row_two, puzzle_row_three]

        algorithm = input("Select algorithm. " + '\n'
                    "(1) for Uniform Cost Search, " + '\n'
                    "(2) for the Misplaced Tile Heuristic, " + '\n'
                    "(3) the Manhattan Distance Heuristic." + '\n')

        general_search(user_puzzle, eight_goal_state, algorithm)
        
    return





def general_search(firstState, finishState, algorithmNumber):

    # create starting node 
    startingNode = TreeNode.TreeNode(firstState, 0, 0, None)

    # create q and start pushing nodes 
    q_arr = []
    heap_que.heappush(q_arr, startingNode)

    # keep track of visisted states
    visited_states_arr = []

    num_of_nodes_expanded = 0
    max_que_size = 0

    while True: 
        # if q is empty, print fail
        if len(q_arr) == 0:
            print("failure")
            return None
        
        # pop cheapest node [in front ]
        cheapest_node = heap_que.heappop(q_arr)
        cheapest_node_tuple = cheapest_node.convert_2D_array_to_tuple()

        # check if poped node is visited
        if cheapest_node_tuple in visited_states_arr: 
            continue

        visited_states_arr.append(cheapest_node_tuple)
            

        # if that node matches goal -> we're done 
        if problem.goal_test(cheapest_node.treeNode_current_state, finishState):
            print("Goal reached!" + "\n")
            print("Nodes expanded:", num_of_nodes_expanded)
            print("Max queue size:", max_que_size)
            return cheapest_node
        
        # ELSE IF NOT FOUND: 
        #expand node/screenshot --> get more children 
        allChildrenOfCurrentState = problem.expand(cheapest_node.treeNode_current_state)


        # for each child, if child is not visited, calcualte h(n) and push into que 
        for c in allChildrenOfCurrentState:
            # convt from 2d -> tuple

            # BE
            tuple_converted_arr = []
            
            tempChild = TreeNode.TreeNode(c, 0, 0, None)
            child = tempChild.convert_2D_array_to_tuple()

            if child not in visited_states_arr:
                if algorithmNumber == "1": 
                    #Uniform Cost Search 
                    
                
                elif algorithmNumber == "2": 
                    #Misplaced Tile Heuristic,

                elif algorithmNumber == "3": 
                    #Manhattan Distance Heuristic







       





    


def init_default_puzzle_mode():
    selected_difficulty = input(
        "You wish to use a default puzzle. Please enter a desired difficulty on a scale from 0 to 5." + '\n')
    if selected_difficulty == "0":
        print("Difficulty of level 0 'Trivial' selected.")
        return trivial
    if selected_difficulty == "1":
        print("Difficulty of level 1 'Very Easy' selected.")
        return veryEasy
    if selected_difficulty == "2":
        print("Difficulty of level 2 'Easy' selected.")
        return easy
    if selected_difficulty == "3":
        print("Difficulty of level 3 'Doable' selected.")
        return doable
    if selected_difficulty == "4":
        print("Difficulty of level 4 'Oh Boy' selected.")
        return oh_boy
    if selected_difficulty == "5":
        print("Difficulty of level 5 'Impossible' selected.")
        return impossible



if __name__ == "__main__":
    main()