# skeelton code for class came from https://www.geeksforgeeks.org/python/python-classes-and-objects/


class TreeNode:

    def __init__(self, treeNode_current_state, treeNode_g_n, treeNode_h_n, treeNode_parent):
        self.treeNode_current_state = treeNode_current_state  
        self.treeNode_g_n = treeNode_g_n  # depth
        self.treeNode_h_n = treeNode_h_n
        self.treeNode_parent = treeNode_parent
        

# According to # https://www.geeksforgeeks.org/python/python-__lt__-magic-method/
# "We can return any type of value from the __lt__ method and 
# later we can convert it into a boolean value by the built-in method bool(), i.e."
# since we need to compare nodes to eachother, we needs this function 
    def __lt__(self, other):
        #total_cost = g + h
        #if selfs total cost < others total cost --> return true 
        self_total_cost = self.treeNode_g_n + self.treeNode_h_n
        other_total_cost = other.treeNode_g_n + other.treeNode_h_n
        if (self_total_cost < other_total_cost): 
            return True
        return False

# givn a list of integers [[1,2,3],[4,5,6],[7,8,9]]-> convt to tuple liek this (1,2,3,4,5,6,7,8,0)
    def convert_2D_array_to_tuple(self): 
        tuple_arr = []
        
        for row in self.treeNode_current_state: 
            for element in row: 
                tuple_arr.append(element)
        
        return tuple(tuple_arr)



'''
# Creating an object of the Dog class
dog1 = Dog("Buddy", 3)

print(dog1.name)  
print(dog1.species)

'''