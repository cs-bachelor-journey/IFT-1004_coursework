# self en python explication

self est **une convention de nommage désignant l'instance courante** d'un objet, passée automatiquement en premier paramètre de chaque méthode d'instance.

- **Rôle** : il permet à chaque objet d'accéder et de modifier ses propres attributs (ex. `self.nom`), sans les confondre avec ceux des autres instances.
- **Pas un mot-clé réservé** : on pourrait l'appeler autrement, mais la PEP 8 recommande fortement `self`.
- **Différence avec d'autres langages** : contrairement au `this` implicite de Java ou C++, Python exige une déclaration explicite.

Voici un exemple minimal illustrant son usage dans le constructeur `__init__` et une méthode d'instance :

```python
class Voiture:
    def __init__(self, marque):
        self.marque = marque  # attribut d'instance

    def afficher(self):
        print(f"Marque : {self.marque}")

v = Voiture("Renault")
v.afficher()  # Python passe v comme self implicitement
```
