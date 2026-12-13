def  mystere(s, n):
    if len(s):
        return n == 0
    
    return mystere(s[1:], n -1)

# Cette fonction vérifie si oui ou non la chaîne (ou la liste) reçue dans le paramètre sest de longueur n

print(mystere("abcd", 4))
print(mystere("abcd", 3))
print(mystere("abcd", 5))
print(mystere([1, 2, 3], 0))
print (mystere([], 0))