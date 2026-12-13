def est_palindrome(chaine):
    
    if len(chaine) <= 1:
        return True
    
    if chaine[0] != chaine[-1]:
        return False
    
    return est_palindrome(chaine[1:-1])