def BFS(TREE):
    #initialize
    queue = []
    retval = ()
    #if node
    if type(TREE) is not tuple:
        return (TREE,)
    else:
        queue.append(TREE)
        while len(queue) != 0:
            curr = queue[0]
            queue.pop(0)
            #if leaf
            if type(curr) is not tuple:
                retval += (curr,)
                #explore left to right
            else:
                #add children left to right
                for i in range(len(curr)):
                    queue.append(curr[i])
        return retval


def DFS(TREE):
    #initialize
    retval = ()
    #recurse
    if isinstance(TREE, tuple):
        for i in range(len(TREE)):
            retval+= DFS(TREE[i])
    #base case
    else:
        retval += (TREE,)
    return retval


def DFID_SINGLE(TREE, D):
    #initialize
    retval = ()
    #check depth
    if D > 0:
        #recurse
        if type(TREE) is tuple:
            #right to left
            for i in reversed(range(len(TREE))):
                if type(TREE[i]) is not tuple:
                    retval += (TREE[i],)
                else:
                    #call helper
                    retval += DFID_SINGLE(TREE[i],D-1)
        #base case
        else:
            retval += (TREE,)
    #if cant go deeper
    else:
        if type(TREE) is not tuple:
            retval += (TREE,)
    return retval

def DFID(TREE,D):
    #initialze
    retval = ()
    #base case
    if type(TREE) is not tuple:
        retval += (TREE,)
    else:
        #recurse
        for i in range(1,D+1):
            retval += DFID_SINGLE(TREE,i)
    return retval


# These functions implement a depth-first solver for the homer-baby-dog-poison
# problem. In this implementation, a state is represented by a single tuple
# (homer, baby, dog, poison), where each variable is True if the respective entity  is
# on the west side of the river, and False if it is on the east side.
# Thus, the initial state for this problem is (False False False False) (everybody
# is on the east side) and the goal state is (True True True True).
# The main entry point for this solver is the function DFS_SOL, which is called
# with (a) the state to search from and (b) the path to this state. It returns
# the complete path from the initial state to the goal state: this path is a
# list of intermediate problem states. The first element of the path is the
# initial state and the last element is the goal state. Each intermediate state
# is the state that results from applying the appropriate operator to the
# preceding state. If there is no solution, DFS_SOL returns [].
# To call DFS_SOL to solve the original problem, one would call
# DFS_SOL((False, False, False, False), [])
# However, it should be possible to call DFS_SOL with any intermediate state (S)
# and the path from the initial state to S (PATH).
# First, we define the helper functions of DFS_SOL.
# FINAL_STATE takes a single argument S, the current state, and returns True if it
# is the goal state (True, True, True, True) and False otherwise.
def FINAL_STATE(S):
    if S == (True, True, True, True):
        return True
    else:
        return False
    
# NEXT_STATE returns the state that results from applying an operator to the
# current state. It takes two arguments: the current state (S), and which entity
# to move (A, equal to "h" for homer only, "b" for homer with baby, "d" for homer
# with dog, and "p" for homer with poison).
# It returns a list containing the state that results from that move.
# If applying this operator results in an invalid state (because the dog and baby,
# or poisoin and baby are left unsupervised on one side of the river), or when the
# action is impossible (homer is not on the same side as the entity) it returns [].
# NOTE that NEXT_STATE returns a list containing the successor state (which is
# itself a tuple)# the return should look something like [(False, False, True, True)].
def NEXT_STATE(S, A):
    retval = list(S)
    #move only homer
    if A == 'h':
        retval[0] = not S[0]
    #if homer and baby together, move both
    elif A == 'b':
        if S[0]==S[1]:
            retval[0] = not S[0]
            retval[1] = not S[1]
        else:
            return []
    #if homer and dog together, move both
    elif A == 'd':
        if S[0]==S[2]:
            retval[0] = not S[0]
            retval[2] = not S[2]
        else:
            return []
    #if A == p
    else:
        #if homer and poison together move both
        if S[0]==S[3]:
            retval[0] = not S[0]
            retval[3] = not S[3]
        else:
            return []
    #if homer not with baby, and baby with poison or dog
    if len(retval) >= 4 and retval[0] != retval[1]:
        if retval[1] == retval[2] or retval[1] == retval[3]:
            return []
    
    return [tuple(retval)]

# SUCC_FN returns all of the possible legal successor states to the current
# state. It takes a single argument (S), which encodes the current state, and
# returns a list of each state that can be reached by applying legal operators
# to the current state.
def SUCC_FN(S):
    retval = []
    moves = ['h', 'b', 'd','p']
    for move in moves:
        #copy to avoid editing origional
        next_val = NEXT_STATE(S, move)
        if len(next_val) != 0:
            #my code was not working i was making lists of lists of lists,this fixed it
            for state in next_val:
                retval.append(state)
    return retval


# ON_PATH checks whether the current state is on the stack of states visited by
# this depth-first search. It takes two arguments: the current state (S) and the
# stack of states visited by DFS (STATES). It returns True if S is a member of
# STATES and False otherwise.
def ON_PATH(S, STATES):
    for i in range(len(STATES)):
        if S == STATES[i]:
            return True
    return False

# MULT_DFS is a helper function for DFS_SOL. It takes two arguments: a list of
# states from the initial state to the current state (PATH), and the legal
# successor states to the last, current state in the PATH (STATES). PATH is a
# first-in first-out list of states# that is, the first element is the initial
# state for the current search and the last element is the most recent state
# explored. MULT_DFS does a depth-first search on each element of STATES in
# turn. If any of those searches reaches the final state, MULT_DFS returns the
# complete path from the initial state to the goal state. Otherwise, it returns
# [].
def MULT_DFS(STATES, PATH):
    for S in STATES:
        retval = DFS_SOL(S,PATH)
        if retval != []:
            return retval
    return []


# DFS_SOL does a depth first search from a given state to the goal state. It
# takes two arguments: a state (S) and the path from the initial state to S
# (PATH). If S is the initial state in our search, PATH is set to []. DFS_SOL
# performs a depth-first search starting at the given state. It returns the path
# from the initial state to the goal state, if any, or [] otherwise. DFS_SOL is
# responsible for checking if S is already the goal state, as well as for
# ensuring that the depth-first search does not revisit a node already on the
# search path (i.e., S is not on PATH).
def DFS_SOL(S, PATH):
    # if S initial state, override path
    if S == (False, False, False, False):
        PATH = []
    # goal check
    if FINAL_STATE(S):
        return PATH + [S]
    # generate successors
    next_moves = SUCC_FN(S)
    legal = []
    #make sure no loops
    for i in range(len(next_moves)):
        found = False
        for j in range(len(PATH)):
            if next_moves[i] == PATH[j]:
                found = True
                break
        if not found:
            legal += [next_moves[i]]
    # recurse
    return MULT_DFS(legal, PATH + [S])

print(DFS_SOL((False,False,False,False),[]))

