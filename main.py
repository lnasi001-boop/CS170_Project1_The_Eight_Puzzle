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
import heuristics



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
impossible = [
    [0, 7, 2],
    [4, 6, 1],
    [3, 5, 8]
    ]

def main():
    puzzle_mode = input("Welcome to an 8-Puzzle Solver. Type '1' to use a default puzzle, or '2' to create your own." + '\n')
    
    if puzzle_mode == "1":
        #select_and_init_algorithm(init_default_puzzle_mode())
        print("************ OPTION 1 SELECTED - DEFAULT/PRE-BUILT PUZZLE ************" + '\n')

        algorithmNum = input("Select algorithm. " + '\n'
                    "(1) for Uniform Cost Search, " + '\n'
                    "(2) for the Misplaced Tile Heuristic, " + '\n'
                    "(3) the Manhattan Distance Heuristic." + '\n')

        blank_puzzle = init_default_puzzle_mode()
        general_search(blank_puzzle, eight_goal_state, algorithmNum)
    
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

        algorithmNum = input("Select algorithm. " + '\n'
                    "(1) for Uniform Cost Search, " + '\n'
                    "(2) for the Misplaced Tile Heuristic, " + '\n'
                    "(3) the Manhattan Distance Heuristic." + '\n')

        general_search(user_puzzle, eight_goal_state, algorithmNum)
        
    return





def general_search(firstState, finishState, algorithmNumber):

    # create starting node 
    startingNode = TreeNode.TreeNode(firstState, 0, 0, None)

    # create q and start pushing nodes 
    que_arr = []
    heap_que.heappush(que_arr, startingNode)

    # keep track of visisted states
    visited_states_arr = []

    num_of_nodes_expanded = 0
    max_que_size = 0

    while True: 
        # keep triack of max q size 
        max_que_size = max(max_que_size, len(que_arr))

        # if q is empty, print fail
        if len(que_arr) == 0:
            print("failure")
            return None
        
        # pop cheapest node [in front ]
        cheapest_node = heap_que.heappop(que_arr)
        cheapest_node_tuple = cheapest_node.convert_2D_array_to_tuple()

        # check if poped node is visited, if it is, skip it iwth continue 
        if cheapest_node_tuple in visited_states_arr: 
            continue


        visited_states_arr.append(cheapest_node_tuple)

        # PRINTING 
        print("The best state to expand with a g(n) =", cheapest_node.treeNode_g_n, 
              "and h(n) =", cheapest_node.treeNode_h_n, "is..." + "\n")
        for row in cheapest_node.treeNode_current_state:
            print(row)
        print()

            

        # if that node matches goal -> we're done 
        if problem.goal_test(cheapest_node.treeNode_current_state, finishState):
            print("Goal state!" + "\n")
            print("Solution depth was ", cheapest_node.treeNode_g_n)
            print("Number of nodes expanded: ", num_of_nodes_expanded)
            print("Max queue size: ", max_que_size)
            return cheapest_node
        
        # ELSE IF NOT FOUND: 
        #expand node/screenshot --> get more children 
        allChildrenOfCurrentState = problem.expand(cheapest_node.treeNode_current_state)


        # for each child, if child is not visited, calcualte h(n) and push into que 
        for eachChild in allChildrenOfCurrentState:
            # convt from 2d -> tuple

            # use this list to compare with visited list 
            tuple_converted_arr = []
            
            # convt each square in the child to tuple 
            for row in eachChild: 
                for sqaure in row: 
                    tuple_converted_arr.append(sqaure)
        

            
            tempChild = TreeNode.TreeNode(eachChild, 0, 0, None)
            child = tempChild.convert_2D_array_to_tuple()


                # only process if not visisted 
            if child not in visited_states_arr:
                h = 0  # calc h(n) based on selec algorithm
                if algorithmNumber == "1": 
                    #Uniform Cost Search 
                    h = heuristics.uniform_cost(eachChild, finishState)
                elif algorithmNumber == "2": 
                    #Misplaced Tile Heuristic,
                    h = heuristics.misplaced_tile(eachChild, finishState)
                elif algorithmNumber == "3": 
                    #Manhattan Distance Heuristic
                    h = heuristics.manhattan_distance(eachChild, finishState)

                # Based on Michal TA's instruction we: 
                # create new child node 
                # g = parents g + 1 --> 1 more move deeper from 
                # h = heristic val calcualted from ifs aboce 
                # parent = chepaest node --> the node that we exapnded 
                child_g = cheapest_node.treeNode_g_n + 1
                child_node = TreeNode.TreeNode(eachChild, child_g, h, cheapest_node)
                # push child in que 
                heap_que.heappush(que_arr, child_node)
        
        # add expansion - we took 1 node and genrated all its chilren - 
        # 1 expansion reagardless of number of children 
        num_of_nodes_expanded = num_of_nodes_expanded + 1

    
    
        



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