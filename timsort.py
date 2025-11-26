min_run = 32

def tri_insertion(T, a, b) :

def calculer_min_run(taille) : def fusionner(T, a, m, b):
def timsort(tableau):

n = len(tableau)
min_run = calculer_min_run(n)
# Étape 1 : tri de chaque run par insertion for debut in range(0, n, min_run) :
fin = min(debut + min_run, n) tri_insertion(tableau, debut, fin)


# Étape 2 : fusion progressive des runs taille_run = min_run
while (taille_run < n) :
 for debut in range(0, n, 2 * taille_run): milieu = min(debut + taille_run - 1, n - 1) fin = min(debut + 2 * taille_run - 1, n - 1)
if (milieu < fin) :
fusionner(tableau, debut, milieu, fin) taille_run *= 2
return tableau
