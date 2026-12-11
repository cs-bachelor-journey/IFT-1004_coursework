# Héritage en python explication

L'héritage en Python est un mécanisme qui permet à une **classe enfant d'hériter automatiquement des attributs et méthodes d'une classe parente**, favorisant la réutilisation du code.

- **Syntaxe** : le nom de la classe parente s'écrit entre parenthèses après le nom de la nouvelle classe, comme dans `class Chien(Animal):`.
- **super()** : fonction intégrée qui appelle la méthode de la classe mère sans connaître son nom, principalement utilisée dans `__init__` pour initialiser les attributs hérités avant d'ajouter ceux spécifiques à l'enfant.
- **Héritage multiple** : Python autorise qu'une classe hérite de plusieurs classes parentes ; les conflits sont résolus par le MRO (Method Resolution Order), consultable via `.__mro__`.

Voici un exemple minimal illustrant l'héritage simple avec super() :

```python
class Animal:
    def __init__(self, nom):
        self.nom = nom

    def se_presenter(self):
        return f"Je suis {self.nom}"

class Chien(Animal):
    def __init__(self, nom, race):
        super().__init__(nom)  # appelle le constructeur de Animal
        self.race = race

mon_chien = Chien("Médor", "Labrador")
print(mon_chien.se_presenter())  # Je suis Médor
```
