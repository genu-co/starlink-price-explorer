# Passation — veille des promotions Starlink Roam (3 nov. 2026)

Tu reprends un chantier en cours avec l'utilisateur (au Cameroun, données mobiles limitées, répond en français). Objectif : **payer le Roam Starlink le moins cher possible** en repérant les pays et les promotions avantageux. Lis d'abord, dans cet ordre :

1. `CLAUDE.md` (projet) — règles, gotchas, workflow « commiter au fur et à mesure, sans attribution ».
2. `STARLINK_PERSONAL_CASE.md` — sa situation (kit Mini enregistré en Bolivie, utilisé au Cameroun).
3. `PROMOTIONS_ROAM.md` — tout ce qu'on sait des promotions (cas italien, historique du catalogue).
4. `STARLINK_VS_FTTH_CAMTEL.md` — comparatif avec la fibre Camtel (bloc « Mise à jour du 2 novembre » en tête).

## Ce qui tourne déjà

| Outil | Rôle | Où |
|---|---|---|
| `scripts/promo_watch.py` | Catalogue public quotidien → top 5 Roam limité / Illimité, essais, baisses, kit Mini, détection d'affichage HT ; alerte Telegram ; point hebdo le lundi ; message en cas d'échec | timer systemd utilisateur `starlink-watch.timer` (8 h, installé) ; état `~/.local/share/starlink-watch/` |
| `scripts/gmail_watch.py` | E-mails Starlink de abrico.shal@gmail.com en **lecture seule** (`gmail.readonly`), classés par alias `+<pays en anglais>` | jeton `~/.config/starlink-watch/gmail_token.json` (600) ; unités `scripts/systemd/gmail-watch.*` **pas encore installées** |
| Bot Telegram `@starlink_analytics_bot` | Canal d'alerte, testé et fonctionnel | `~/.config/starlink-watch/telegram.env` (600) — ne jamais afficher son contenu |

Projet Google Cloud `starlink-price-tracker` (propriétaire naeljodi@gmail.com, mode Testing, utilisateur test abrico.shal@gmail.com, API Gmail activée).

## Constats clés

- **Le catalogue public ne contient pas les remises ciblées.** Le « 40 000 XAF/mois » d'un ami en Italie venait d'un coupon de compte « EUR 27 off Service » ×6 (89 − 27 = 62 €) ; il n'apparaît que dans Facturation → Coupons du compte. Prochaine facture de ce compte : 89 € plein tarif ; paiements en échec depuis le 20 oct.
- Le test rétroactif sur les archives Wayback montre de vraies baisses Roam publiques (Roumanie −36 % fév. 2025, Malaisie −39 % juin 2025, essais 7 jours Chili/Japon août 2025) et un faux signal : le 4 → 17 mars 2026, prix affichés **hors taxe**.
- `backfill` Gmail sur abrico.shal : 2 e-mails Starlink seulement (août 2026, aucune offre). Les anciens comptes `+bolivia` etc. sont sur **une autre adresse**, encore inconnue.

## Travail restant

1. **Résultat de l'agent Wayback** (lancé le 3 nov., pas encore rendu à la passation) : il devait télécharger les 244 captures manquantes et compléter `PROMOTIONS_ROAM.md`. Vérifie `git log` ; s'il n'a rien commité, relance-le (cache des captures probablement effacé avec `/tmp`).
2. **Gmail multi-boîtes** : obtenir l'adresse du compte bolivien, l'ajouter en utilisateur test du projet, adapter `gmail_watch.py` pour plusieurs jetons, puis `--auth` (fait par l'utilisateur) et `--backfill`.
3. **Installer le timer `gmail-watch`** (8 h 05) quand l'utilisateur dit oui.
4. **Comptes par pays** : l'utilisateur les crée lui-même à la main (`abrico.shal+chile`, `+philippines`, `+indonesia`, `+argentina`, `+japan`, `+romania`, `+malaysia`, `+italy`, par priorité). Ton rôle : suivre leurs e-mails et coupons. Réserve à lui rappeler : les coupons semblent liés à une ligne de service active, un compte vide reçoit peut-être seulement la publicité.
5. **Vérifier la remise de parrainage** (compte Italie : 45 € chacun, crédit de service, 0 filleul ; détails dans `PROMOTIONS_ROAM.md`). Lire les conditions officielles (lien « Learn more here » de la page Referrals) et répondre : ce qu'est un parrainage « éligible » (Roam compris ? nouveau kit obligatoire ?) ; si le parrain et le filleul doivent être dans le même pays ou la même devise (lien italien en € vers un compte bolivien en BOB ?) ; quand le crédit tombe (2e facture ?) ; s'il existe un plafond par an ; si le montant varie selon le pays (comparer avec le compte bolivien). Idée à évaluer : parrainages croisés entre les comptes de l'utilisateur et ceux de ses proches — vérifier d'abord que les conditions l'autorisent.
6. **Kit d'occasion pour l'ouest du pays** (idée de l'utilisateur, 3 nov.) : racheter un kit dont l'ancien propriétaire se détache, et l'activer sur un nouveau compte avec parrainage. Réponse donnée : le parrainage ne s'applique pas, car l'utilisateur est déjà client (la règle porte sur la personne, pas sur l'e-mail) et un kit qui ne vient pas de Starlink est probablement inéligible (règle explicite seulement pour les kits de revendeur ; occasion non documentée). Ce qui marche : l'ancien propriétaire retire le kit de son compte (preuve + numéro de série avant paiement), puis activation sur le compte existant (2e ligne de service) ou un nouveau compte, sans parrainage. Variante légitime : un proche jamais client ouvre le compte à son nom avec le lien ; éligibilité du kit d'occasion à confirmer auprès du support Starlink avant l'achat. Rappeler le coût d'un 2e abonnement ; déplacer le Mini actuel (déjà en Roam) suffit peut-être.
7. Question ouverte à l'utilisateur : mettre en pause les mises à jour automatiques `apt` (~3 Go/semaine).

## Garde-fous (décidés avec l'utilisateur)

- Accès aux comptes Starlink uniquement **dans le Chrome de l'utilisateur, connecté par lui**, en lecture seule ; s'arrêter avant tout bouton de validation, paiement ou changement de forfait.
- Création de comptes, saisie de codes SMS/vérification, numéros de téléphone : l'utilisateur s'en charge lui-même.
- Pas d'outillage qui reproduit une session hors navigateur, imite un humain ou contourne l'anti-fraude de Starlink (Forter) — cf. `CLAUDE.md`.
- Jetons, secrets, numéros de téléphone et données de carte restent hors du dépôt et hors des messages.
