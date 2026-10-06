## Entrée 2026-10-06
- Outil IA utilisé : assistant IA
- Prompt : Corriger le Bug Hunt de l'entité Offre (section IV du workshop)
- Sortie obtenue (résumé) : Identification des 4 anomalies dans le code Offre et correction du modèle
- Écarts identifiés vs cahier des charges :
  1. `prix` en CharField au lieu de DecimalField
  2. `delai_jours` en IntegerField au lieu de PositiveIntegerField
  3. `date_proposition` avec `auto_now=True` au lieu de `auto_now_add=True`
  4. `vehicule` avec `null=True` alors qu'une offre doit avoir un véhicule
- Correction apportée et justification :
  1. `prix` → DecimalField : un prix doit être numérique pour être comparé et calculé
  2. `delai_jours` → PositiveIntegerField : un délai ne peut pas être négatif
  3. `auto_now_add=True` : la date de proposition est fixée à la création et ne change plus
  4. Suppression de `null=True` : le véhicule est obligatoire pour une offre
