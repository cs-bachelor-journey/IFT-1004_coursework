# polymorphisme en python explication

Le **polymorphisme** (du grec « plusieurs formes ») est la capacité d'un même appel de méthode à produire un comportement différent selon le type réel de l'objet.

- **Surcharge de méthodes** : une sous-classe redéfinit une méthode héritée du parent, avec la même signature mais une implémentation propre.
- **Dispatch dynamique** : Python choisit la méthode à exécuter au moment de l'exécution, selon la classe réelle de l'objet, sans mot-clé dédié comme virtual.
- **Duck typing** : approach structurelle — si un objet possède la méthode attendue, il fonctionne, même sans héritage commun (« si ça cancane comme un canard… »).

Les opérateurs sont aussi polymorphes grâce aux méthodes _dunder_ ; voici un exemple minimal :

```python
class Chien:
    def parler(self): return "Wouf !"

class Chat:
    def parler(self): return "Miaou !"

def faire_parler(animal):  # pas besoin de connaître le type
    print(animal.parler())

faire_parler(Chien())  # Wouf !
faire_parler(Chat())   # Miaou !
```
