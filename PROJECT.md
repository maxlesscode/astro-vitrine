# MaxLessCode

Vitrine personnelle de Maxime Petitpas. Public prioritaire : clients qui veulent un site, notamment indépendants et petites entreprises. Création de site vitrine en premier, refonte en second. Direction : atelier graphique, crème chaud, encre et bleu électrique. Ton direct et concret.

Premier lot : maquette d’accueil responsive, aperçu de projet basculable entre maquette et rendu, avec filtre et carte interactive, amorces des offres et du contact. Le portfolio détaillé, le contact réel et le labo technique ne sont pas inclus. Astro-immo et astro-home sont des démonstrations, pas des références clients. L’image de rue de la maquette provient de la démo astro-immo, c’est un visuel généré.

La composition reprend des feuilles de travail légèrement décalées qui se rapprochent au défilement sans perdre leur biais. Le texte et les contrôles ne bougent pas ; le décor reste fixe en mouvement réduit.

Maquette des offres : site monopage, site multipage (jusqu’à cinq pages), socle commun et refonte sur devis. Le simulateur est local au navigateur : aucun envoi ni stockage. Les montants de `src/config/offer-pricing.ts` sont illustratifs et à remplacer par le barème validé avant toute publication.

Le récapitulatif du simulateur ajoute un pense-bête décoratif par option cochée, sans modifier le total ni déplacer le bloc. L’animation est supprimée en mode mouvements réduits.

Démo IMMO : fond réel de Rennes généré depuis les données OpenStreetMap (ODbL) avec `scripts/render-rennes-map.py`, sans téléchargement de tuiles. Source : extrait Ille-et-Vilaine d'OpenStreetMap France (13 décembre 2026). Les repères fictifs suivent le filtre et sélectionnent l’annonce correspondante. Zoom, déplacement et retour à la vue initiale fonctionnent hors ligne, sans recherche de ville ni requête réseau.

Contact de maquette : le formulaire construit un prédevis détaillé en reprenant les choix du simulateur de création. La refonte reste sur devis. Validation locale uniquement (aucun e-mail, aucune conservation côté serveur) ; le récapitulatif est copiable. Animation de la fiche désactivée en mouvement réduit.
