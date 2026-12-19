# Le dernier bloc
Ouvrir index.html dans un navigateur. Aucun serveur requis. La page est autonome.
Pour GitHub Pages, placer index.html à la racine d’un dépôt et sélectionner la branche de publication avec le dossier racine dans Settings > Pages.
https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site

## Données
Deux pans de Sacsayhuamán redessinés manuellement à partir de la figure 37 de J.-P. Protzen, 1985, https://doi.org/10.2307/990027. Le détail de quatre blocs et la variante simplifiée ne sont pas des murs supplémentaires.
Cusco, Hatun Rumiyoc : interprétation de 12 silhouettes partielles de la photographie de David Stanley, 12-Angled Stone, https://commons.wikimedia.org/wiki/File:12-Angled_Stone_(7640968610).jpg CC BY 2.0 https://creativecommons.org/licenses/by/2.0/
Tracés exploratoires, pas de relevé des faces cachées. Vérifier les autorisations de réutilisation des relevés avant publication. Aucune donnée Smithsonian n'est distribuée.
Pistes complémentaires : https://3d.si.edu/collections/inkaroad et https://restaurosac.com/assets/brochure-laser-scanner.pdf#page=5

## Reproduction
Depuis ce dossier, python3 build.py régénère index.html et exemple.json avec la bibliothèque standard. geo.py contient les coordonnées et le calcul des obstacles. source.htm est le gabarit. Chaque verticale traversant deux intérieurs ordonne le retrait des blocs. Les limites sont libres. Les contacts sans chevauchement sont permis. Les ordres sont dénombrés par récursion avec mémorisation pour les tracés intégrés.
Importer un JSON comme exemple.json pour calculer les obstacles d'une nouvelle façade sans recompilation. Chaque identifiant entier positif correspond à une liste ordonnée de sommets en pixels, y croissant vers le bas. Polygones simples, non superposés, sans trous. Vérifier ces conditions avant import, le programme ne valide pas toute la géométrie. Les imports restent locaux jusqu’au rechargement. Le nombre d’ordres n’est pas calculé pour les imports.
