def PAD(n):
    if n == 0 or n == 1 or n== 2:
        return 1
    else:
        return PAD(n-2)+PAD(n-3)

def SUMS(n):
    #notice the number of additions will always be equal to pad(n)-1 as pad(n) is broken down into base cases equal to 1
    if n == 0 or n == 1 or n== 2:
        return 0
    else:
        #this is the recursive function equal to PAD(n) - 1 
        return SUMS(n-2)+SUMS(n-3)+1

def ANON(TREE):
    retval = ()
    if type(TREE) is not tuple:
        return '?'
    else:
        for i in range(len(TREE)):
            retval += (ANON(TREE[i]),)
        return retval

def TREE_HEIGHT(TREE):
    currdepth = 0
    maxdepth = 0
    s = str(TREE)
    for i in range(len(s)):
        if s[i]=='(':
            currdepth += 1
            if currdepth > maxdepth:
                maxdepth = currdepth
        elif s[i] == ')':
            currdepth -= 1
    return maxdepth
    retval = ()
    midpt = len(TREE)//2
    curr = TREE[midpt]
    if type(curr) is not tuple:
        return TREE[curr]
    else:
        retval += TREE_ORDER2(TREE[curr])
        return retval
    
def TREE_ORDER(TREE):
    retval = ()
    if type(TREE) is tuple:
        midpt = len(TREE) // 2
        L = TREE[0]
        if type(L) is tuple:
            retval += TREE_ORDER(L)
        else:
            retval += (L,)
        
        #this if may be unnecessary but it is incase the input is 2 values (1,2)
        if len(TREE)>2:
            R = TREE[2]
            if type(R) is tuple:
                retval += TREE_ORDER(R)
            else:
                retval += (R,)
        
        retval += (TREE[midpt],)
    else:
        retval+=(TREE,)
    
    return retval