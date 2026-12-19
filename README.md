# Le dernier bloc · V0.4b
Ouvrir index.html dans un navigateur. Aucun serveur requis. Le moteur est autonome. Conserver plan-1865.jpg, plan-2008.jpg et lipa-19bc.jpg à côté de la page pour consulter les cartes et la figure.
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

## Angle de levage
Le mode strict impose la verticale. Les modes accompagné (±5°) et oblique (±15°) autorisent une translation rectiligne vers le haut, sans rotation. Le navigateur teste la verticale puis les angles entiers par écart croissant, vers la droite puis vers la gauche. Pour chaque direction, il transforme les coordonnées par x′ = x + y tan(θ) afin de ramener le contrôle des obstacles à un balayage vertical. Le remontage reprend les trajectoires en sens inverse. Le dénombrement des ordres concerne uniquement la verticale stricte.

Pour reproduire le test, choisir le tracé détaillé de Sacsayhuamán et lancer le démontage à 0°. Après 8 retraits, passer à ±5° et relancer. Les 35 blocs sortent, dont quatre en diagonale dans cet ordre automatique. Ce résultat porte sur les silhouettes en deux dimensions et les angles échantillonnés.


## V0.3 • Comprendre les blocages
La sélection est distincte du levage. Le curseur teste une direction signée, indépendamment du plafond du mode automatique. Pour étudier le bloc 20, lancer le démontage à 0° sur le grand pan détaillé, puis le sélectionner après les huit retraits. Les hachures identifient les obstacles sur le trajet entier. Un anneau par premier obstacle indique un point représentatif du contact. Dans le repère cisaillé, la différence de hauteur entre deux segments est affine sur leur intervalle commun. On en minimise la partie positive en excluant les contacts sans pénétration. Les tolérances du moteur sont de 1e-7 en largeur et 1e-6 en hauteur dans les unités du tracé.

Sur HTTPS ou localhost, le service worker conserve la page et les icônes pour une réouverture hors connexion après chargement complet. La partie en cours reste en mémoire vive. Pour tester, lancer python3 build.py puis python3 -m http.server 8080 et, depuis un autre terminal, python3 test_v03.py avec Playwright et Chromium installés. La variable CHROME permet de préciser le chemin de Chromium.

## V0.4 • Mesurer les angles

Ouvrir « Quel angle suffit pour démonter le mur ? ». La simulation repart du mur intact, même après un retrait manuel. Les trois modes règlent la partie. Le curseur de mesure ne change que la simulation. Une nouvelle sélection sur le mur rétablit le diagnostic individuel.

Un Web Worker intégré à la page exécute les 16 essais avec les mêmes obstacles et priorités que la lecture automatique. À 0°, il suit l’ordre vertical de référence. À chaque plafond, il vérifie les poses dans l’ordre inverse, en conservant les blocs restés sur place. Cette vérification utilise le même modèle géométrique. Elle ne constitue pas une validation physique indépendante. Un résultat incomplet à 15° ne permet pas de conclure au-delà des directions testées.

| Tracé | 0° | 1° | 2° | 3° | 4° | 5° à 15° | Verticaux à ±5° |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Grand pan détaillé | 8 | 8 | 9 | 9 | 12 | 35 | 31/35 |
| Lipa et al. | 40 | 40 | 40 | 40 | 40 | 40 | 40/40 |
| Cusco | 4 | 4 | 4 | 5 | 12 | 12 | 10/12 |

Les trois autres vues se démontent dès 0°. Le pourcentage de verticales porte uniquement sur les retraits de la séquence affichée.

## Validation proportionnée

- Texte ou lien modifié, vérifier le passage ou la destination.
- Interface, vérifier le parcours touché sur mobile et ordinateur. Pour le sélecteur, lancer `python3 test_v04.py --interface` sur le site recompilé et servi localement.
- Commandes, vérifier les gestes et les états concernés.
- Moteur, géométrie ou version majeure, lancer les suites V0.3 et V0.4 complètes. Les quinze vues publiques couvrent 240 couples relevé et plafond. Le tracé simplifié reste un témoin dans geo.py (variable a, blocs X), hors du site public.

Pour test_v04.py, utiliser les conditions de test de la V0.3. La variable SITE permet de tester une autre adresse HTTPS. Les imports de test comprennent deux pierres emboîtées, seules puis avec une troisième pierre libre. Lors d’une publication, changer la version du cache dans sw.js et vérifier la réouverture hors ligne.

## V0.4b • Cartes et relevés de Sacsayhuamán • 19 décembre 2026

- « Comparer les 15 tracés » affiche les retraits verticaux et le seuil de démontage réversible depuis le mur intact. La vérification rapide compare ce tableau aux séries de référence sans relancer les simulations.
- Plans de contexte conservés hors connexion. Mariano Felipe Paz Soldán, 1865, extrait de la [planche de l’atlas](https://commons.wikimedia.org/wiki/File:Fortaleza_de_Sacsahuaman%3B_Plano_antiguo_del_Cuzco.png), David Rumsey Historical Map Collection. Scarton, 2008, [schéma des remparts](https://commons.wikimedia.org/wiki/File:Sacsayhuman-map.jpg). Domaine public. Les plans n’ont pas été géoréférencés entre eux.
- Cartes complémentaires accessibles en ligne dans la rubrique Cartes. SETOPANT, figures 75, 76 et 78. INGEMMET, géologie et drainage. UNSAAC, annexe 6. Les modèles du ministère péruvien de la Culture et du Smithsonian sont consultables à la source. Aucun de ces liens ne vaut segmentation des trois remparts.
- Leonel Lipa, Nicola Tarque, Luca Pelà et José María Goicolea (2024), [Seismic numerical analysis of an Inca stone wall in Sacsayhuaman using rigid body dynamics within a finite element framework](https://doi.org/10.1016/j.engfailanal.2024.108254), Engineering Failure Analysis 161, 108254, p. 11, fig. 19b et 19c. Extrait JPEG et adaptation des contours par Le dernier bloc sous [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/), usage non commercial et attribution à conserver pour les réutilisations et exports de ce tracé.
- Le fichier lipa.py conserve les points de la figure 19c et la correction affine. La base est ramenée à l’horizontale et la hauteur est ajustée aux proportions publiées de 8,64 m × 4 m. Le cisaillement estimé vaut 0,04. Les coordonnées sont en unités graphiques. Les bords de coupe, le pied masqué par les flèches et les inflexions des joints sont incertains. Les pierres 7 et 8 sont particulièrement petites. Les 40 faces forment une surface continue sans recouvrement. Aucun encastrement et aucune rotation. Ce calcul de levage ne reproduit pas l’étude sismique.
- Essai de sensibilité. Pour les valeurs de cisaillement 0, 0,02, 0,03, 0,04, 0,05, 0,06 et 0,08, la verticale suffit sur le dessin. Ce contrôle ne teste ni les erreurs locales des joints ni les faces cachées. Ne pas déduire une technique de construction du seul résultat.

## V0.4b • Profils photographiques

Le dossier profils doit accompagner la page et le service worker. Il contient les dix JPEG originaux intégrés aux figures 14 à 23 de la thèse d’Esther Pumaccahua Rocca, *Efectos de Lecidea sp. (Liquenobionta) en elementos líticos del sector de Baluartes-Saqsaywaman-Cusco*, UNSAAC, 2018, pages imprimées 57 à 59, [notice](https://repositorio.unsaac.edu.pe/handle/20.500.12918/4204) et [PDF, page 69](https://repositorio.unsaac.edu.pe/server/api/core/bitstreams/1fb9cd81-b5cf-41dc-b453-fd56a6f5ef71/content#page=69). Les photographies sont reproduites sans modification sous [CC BY-NC-ND 2.5 Pérou](https://creativecommons.org/licenses/by-nc-nd/2.5/pe/). Conserver le crédit et la licence. Usage non commercial, sans diffusion d’adaptations.

Les profils I-3, I-8, I-16, II-2, II-17, II-18, II-19, III-11, III-14 et III-15 sont accessibles dans la galerie. La mise en évidence rouge concerne les lichens. Les raccords et la perspective ne permettent pas de mesurer les angles de levage de manière fiable. Chaque photo donne accès à un schéma indépendant via « Simuler ce tronçon ». Depuis le sélecteur principal, « Voir la photo » permet de consulter la source puis de revenir au même état.

## V0.4b • Simulations exploratoires

Dans parements.py, chaque modèle isole une zone contiguë identifiable de la figure. Les sommets sont placés à vue, sans échelle ni correction photogrammétrique. Les joints sont simplifiés en segments et les contours masqués sont supposés. Les bords sont libres. Les coordonnées ne constituent pas un relevé de terrain. Le repère vertical correspond à la page. La vue III-11 est particulièrement oblique.

| Figure | Tronçon | Blocs | Emplacement |
|---|---|---:|---|
| 14 | I · Tronçon 3 | 11 | Face B, à gauche, deux rangs sous les petites pierres. |
| 15 | I · Tronçon 8 | 11 | Face B, à droite du raccord, du soubassement au rang en V. |
| 16 | I · Tronçon 16 | 10 | Partie gauche, grands blocs au sol et pierres qui les surmontent. |
| 17 | II · Tronçon 2 | 11 | Face B, au centre, au-dessus du petit bloc en forme de coin. |
| 18 | II · Tronçon 17 | 12 | Face B, au centre, pointe descendante et joints en pente. |
| 19 | II · Tronçon 18 | 13 | Face B, au centre, grande pointe tournée vers la droite. |
| 20 | II · Tronçon 19 | 13 | Face B, à gauche, joint en escalier sous le sommet marqué de rouge. |
| 21 | III · Tronçon 11 | 8 | Premier plan, à gauche des étais. Vue très oblique, contours particulièrement incertains. |
| 22 | III · Tronçon 14 | 11 | À droite de l’escalier, grand bloc à épaulement et pierres voisines. |
| 23 | III · Tronçon 15 | 12 | Face A, moitié droite, long joint oblique au pied du mur. |

Sur les dix schémas, les 112 blocs au total sortent à 0° et se reposent dans l’ordre inverse, une pierre à la fois. Les tronçons sont simulés séparément. La simplification peut faire disparaître des blocages. Vérifier les joints et élargir le voisinage avant toute interprétation sur les remparts. Un contre-exemple reste accessible sur le grand pan détaillé, bloqué après huit retraits à 0°.
