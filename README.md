# Énergie Belgique

Site statique gratuit GitHub Pages. Le mix est récupéré depuis Elia dans le navigateur ; les prix Day-Ahead sont mis à jour par GitHub Actions depuis ENTSO-E.

## Installation
1. Créer un dépôt GitHub public `energie-belgique`.
2. Ajouter `index.html`, `update_prices.py`, `prices.json` et `.github/workflows/prices.yml` (respecter les chemins).
3. Dans Settings > Secrets and variables > Actions, créer le secret `ENTSOE_TOKEN`.
4. Dans Settings > Actions > General > Workflow permissions, autoriser Read and write permissions.
5. Dans Actions > Actualiser les prix ENTSO-E > Run workflow, lancer le script.
6. Dans Settings > Pages, choisir Deploy from a branch, `main`, `/(root)`, Save.
7. Ouvrir `https://VOTRE-PSEUDO.github.io/energie-belgique/`.

## Limites
- Le calcul de contrat extrapole un échantillon de prix récents sur un an : il ne constitue pas une estimation fiable des économies annuelles.
- Pour une comparaison robuste, importer plus tard une année de prix et le profil quart-horaire de consommation.
- Les prix de déséquilibre ne sont pas les prix de fourniture résidentielle.
- Les données Elia peuvent être retardées ; le site affiche la date de mesure.
- Le chargement direct d'Elia nécessite que l'API autorise CORS ; si elle le refuse, prévoir une récupération via Actions.
- Vérifier les formules exactes et frais sur la fiche tarifaire de chaque fournisseur.
- Aucune donnée synthétique n'est utilisée pour représenter des prix réels : tant que le workflow n'a pas tourné, les prix sont absents.
## liens utiles

données du réseau Elia 'https://www.elia.be/donnees-de-reseau'
