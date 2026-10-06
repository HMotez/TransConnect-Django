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

## Entrée 2026-10-06 (2)
- Outil IA utilisé : assistant IA
- Prompt : Corriger les modèles Utilisateur, Entreprise, Vehicule et Expedition selon le cahier des charges
- Sortie obtenue (résumé) : Mise en conformité des 4 modèles avec le diagramme de classe et la section III
- Écarts identifiés vs cahier des charges :
  1. Classe `Utilisteur` (faute de frappe), `user_id` en max_length=10 et jamais généré
  2. Entreprise : `raison_social` et `gerant` au lieu de `raison_sociale` et `utilisateur`
  3. Vehicule : choix `type_vehicule` incomplets, `capacite_kg` en PositiveBigIntegerField
  4. Expedition : `reference` non générée, `status` avec clés accentuées, `date_souhaite`, `update_at`
  5. `created_at` / `updated_at` en DateField au lieu de DateTimeField
- Correction apportée et justification :
  1. `Utilisateur` + `AUTH_USER_MODEL` mis à jour, `user_id` (8 caractères) généré dans `save()`, `UtilisateurManager` pour donner le rôle `admin` aux superusers
  2. Champs renommés comme dans le diagramme
  3. Choix camionnette / fourgon / camion porteur / semi-remorque, `PositiveIntegerField` comme demandé
  4. `reference` générée automatiquement (`EXP-XXXXXXXX`), `statut` avec les clés `publiee / attribuee / en_cours / livree / annulee`, noms corrigés
  5. DateTimeField car le diagramme indique `datetime`
- Problème rencontré : un premier jet générait `user_id` via `default=` avec une requête en base, ce qui faisait planter `manage.py check` → génération déplacée dans `save()`
