# Promotions Starlink Roam — ce qu'on sait

## Le cas « Italie à 40 000 XAF » (compte Roam enregistré en Italie, relevé le 3 nov. 2026)

Lu dans le compte, en lecture seule (Facturation) :

| Période | Facture mensuelle | Explication |
|---|---|---|
| nov. 2025 → fév. 2026 | 62,00 € (≈ 40 670 XAF) | coupon **« EUR 27 off Service »**, 6 utilisations, « valid for select customers » : 89 − 27 = 62 € |
| août → oct. 2026 | 56,06 € | non expliqué (autre remise ? à lire sur les factures détaillées) |
| à partir du 20 nov. 2026 | **89,00 €** (72,95 € HT + 22 % TVA) | aperçu de facture : plus aucune remise |

Conclusion : le prix bas venait d'un **coupon attribué au compte**, pas d'un prix de catalogue.
Ce type de remise est **invisible dans le catalogue public** : la veille (`scripts/promo_watch.py`)
ne peut pas le voir. Seuls le compte (onglet Facturation → Coupons) ou une communication de
Starlink le révèlent.

Autres constats sur ce compte :
- parrainage (page Referrals, 3 nov. 2026) : **45 € pour chacun, parrain et filleul, par parrainage éligible**, versés en espèces ou en crédit de service au choix ; réglage actuel « Service credit », déduit automatiquement de la facture mensuelle ; 0 personne parrainée, 0 € gagné. À 89 €/mois, un parrainage ≈ un demi-mois d'Illimité offert à chacun ;
- dépassement de données affiché : 1,91 €/Go (non appliqué en Illimité) ;
- consommation du cycle 20 oct. → 19 nov. : 1,6 To.

## Promotions Roam visibles dans le catalogue public (test rétroactif sur les captures Wayback)

- fév. 2025 : Roumanie Illimité −36 %
- juin 2025 : Malaisie −39 %, Islande −28 %, Danemark −22 %
- août 2025 : Albanie −27 %, Macédoine du Nord −24 %, Bulgarie −24 % ; essais 7 jours Roam Illimité au Chili (1 000 CLP) et au Japon (100 JPY)
- 4 → 17 mars 2026 : prix affichés **hors taxe** (pas une promotion)
- juin 2025 : hausse zone euro de l'Illimité 72 € → 89 €

## Parrainage : règles (recherche web du 3 nov. 2026, sources secondaires en partie)

- Le filleul doit n'avoir **jamais été client Starlink** : impossible de parrainer après coup un compte déjà actif, ni ses propres comptes existants.
- Crédit versé environ 60 jours après l'activation du filleul (sources secondaires) ; crédit de service par défaut, espèces sur option.
- Kit acheté chez un revendeur : non éligible. Forfaits couverts : Résidentiel et Roam.
- L'abus (diffusion massive, usage commercial) peut entraîner la suspension du compte.
- Sources : support Starlink (article eee7e99e-a736-f16e-9506-c446dd70fb16), dishytech.com, basenor.com, teslanorth.com.

## Offre des fêtes 2026 (relevé du 3 déc. 2026, bundle public `PersonalLanding-DM7ae-oz.js`)

Source : le bandeau promo de la page d'accueil est **codé en dur dans le JS public** (tables `Or` = Résidentiel, `kr` = Roam), pas dans `landing-prices.json` (inchangé depuis le 20 oct.).
Affichage si : pays dans la liste ET date ≤ fin de l'offre ET drapeau de test « Landing Promo Banner » ≠ Hidden (peut masquer le bandeau à certains visiteurs).
Fin par défaut : 30 nov. 2026 ; **prolongée au 31 déc. 2026** pour :
- Résidentiel : VN, BR, AR, MX, CO, PE, KR, JP
- Roam : US, CA, VN, PH, BR, AR, AU, MX, GB, DE, CO, CL, FR, ID, IT, ES, PE, NO, PL, NZ, GR, KR, JP

Offres Roam (textes anglais par défaut, la traduction locale peut différer) :
- **KR, JP : −50 % matériel ET forfaits (maison et voyage), jusqu'au 31 déc.** — seule remise sur l'abonnement Roam lui-même.
- Kit Mini à −30 % : DE, FR, IT, ES, GR 139,30 € (au lieu de 199) ; GB 125,30 £ ; NO 1 665,30 kr ; PL 608,30 zł ; AU 202,30 A$ ; NZ 244,30 NZ$ ; PH 8 750 ₱.
- Kit Mini moins cher : US 99 $ (249) ; BR 299 R$ ; AR 175 900 ARS ; MX 2 399 MXN ; CO 369 900 COP ; CL 69 990 CLP ; PE 279 PEN ; VN 4 327 650 ₫ (−50 %).
- CA : Mini sans frais de matériel ; ID : remises matériel « dans certaines zones ».
Les bandeaux Résidentiel −30/−50 % (US, AU, CA, GB, DE, FR, IT, ES, NO, PL, NZ, GR, CL, ID) ont pris fin le 30 nov.

### Prix promo réels par pays (API publique `GET /api/webagg/v1/public/marketing/availability?invitationTypeCode=8&isoCountryCode=XX`, 146 pays Roam, 3 déc. 2026)

Champs utiles : `customerFacingPrice` (prix normal), `adjustedPrice` (prix promo), `promoEndDate`, `durationInMonths`, `promotionReferenceId`. Taux : open.er-api.com du 3 déc.
**Forfaits Roam en promo : uniquement JP et KR** (PROMO-DF-2637-67651-45, −50 %, souscription avant le 31 déc., `durationInMonths` = null → durée de la remise inconnue) :
- JP Roam 100GB 3 460 JPY ≈ 13 000 XAF ; JP Roam Unlimited 7 800 JPY ≈ **29 300 XAF**
- KR Roam 100GB 38 500 KRW ≈ 17 500 XAF ; KR Roam Unlimited 76 500 KRW ≈ 34 800 XAF
- Unlimited JP/KR : « International travel 160+ countries (30 Days) » ; le 100GB est national.
Hors promo, Unlimited le moins cher : CL ≈ 51 100, AR ≈ 52 300, BG ≈ 56 400 XAF ; 100GB : BO ≈ 22 300, AR ≈ 23 600 XAF.
Kits en promo : ~140 offres (−15 à −60 %), fin 01/01/2027 en général ; Mini le moins cher BR 299 BRL ≈ 32 300 XAF, CL ≈ 37 000, PY/DO/UY/EC/PA/HN/PE/CR ≈ 40–43 000 XAF.
