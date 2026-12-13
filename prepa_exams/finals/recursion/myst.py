"""
La fonction myst fait la somme des éléments contenus dans la liste x, mais compte seulement
les éléments plus grands ou égaux à la valeur contenue dans la variable a.
"""

def myst(x, a):
    
    if len(x) == 0:
        return 0
    
    if x[0] >= a:
        return x[0] + myst(x[1:], a)
    else:
        return 0 + myst(x[1:], a)
    
    
print(myst([0, 1, 2, 3, 4], 0))         # 10
print(myst([0, 1, 2, 3, 4], 3))         # 7
print(myst([0, 1, 2, 3, 4], 5))         # 0
print(myst([0, 1, 2, 3, 4, 5], 5))      # 5
print(myst([], 0))                      # 0