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

## Entrée 2026-10-11
- Outil IA utilisé : assistant IA
- Prompt : Vérifier les contraintes manquantes de la section III, puis compléter les modèles et implémenter les règles métier de la section IV
- Sortie obtenue (résumé) : Contraintes de la section III complétées sur les 5 entités, règles métier 1 à 7 implémentées dans `Offre.clean()` / `Offre.save()`, migrations 0002 générées et appliquées
- Écarts identifiés vs cahier des charges :
  1. `RegexValidator` importé depuis `django.core.exceptions` (ImportError) et `MinValueValidator` non importé dans Offre (NameError)
  2. `user_id` aléatoire au lieu du format `AAuserNN`
  3. `Vehicule.clean()` défini hors de la classe (jamais appelé)
  4. Expedition : `reference` régénérée à chaque `save()` et `str + int` dans le compteur ; pas de validateur sur `poids_kg` ; règle « chargeur » absente
  5. Offre : validateur du délai placé sur `statut` ; pas de validateur sur `prix` ; aucune règle de la section IV
- Correction apportée et justification :
  1. Imports corrigés
  2. `user_id` = 2 derniers chiffres de l'année + `user` + compteur 00–99 remis à zéro chaque année (+ RegexValidator de format)
  3. `clean()` indenté dans la classe, `save()` appelle `full_clean()` pour que la règle s'applique aussi hors formulaire
  4. Référence générée uniquement à la création (`if not self.reference`), `int()` sur le compteur, `MinValueValidator(0.01)` sur `poids_kg`, `clean()` vérifiant `type_entreprise == 'chargeur'`
  5. `MinValueValidator` sur `prix` (> 0) et `delai_jours` (>= 1) ; `clean()` couvre les règles 1, 2, 3, 4, 6, 7 (table `CAPACITE_MAX_KG` par type de véhicule) ; `save()` applique la cascade de la règle 5 dans une transaction (expédition → `attribuee`, autres offres `proposee` → `refusee`)
- Vérification : script exécuté dans le shell Django (transaction annulée) — chaque contrainte et chaque règle 1 à 7 lève bien l'erreur attendue, la cascade fonctionne

## Entrée 2026-11-01
- Outil IA utilisé : assistant IA
- Prompt : Compléter l'app Expedition avec le CRUD complet (formulaire, création, modification, suppression) et un template de base
- Sortie obtenue (résumé) : `ExpeditionForm` (ModelForm), `ExpeditionCreateView` / `UpdateView` / `DeleteView`, URLs `ajouter/`, `<reference>/modifier/`, `<reference>/supprimer/`, `base.html` avec navigation et messages, templates `form.html` et `confirm_delete.html`, tests du CRUD
- Écarts identifiés :
  1. Le dossier `templates/Expeditions` ne correspondait pas au chemin `expeditions/...` utilisé par les vues (fonctionne sous Windows, `TemplateDoesNotExist` sous Linux)
  2. Les templates liste et détail n'avaient pas de structure commune
- Correction apportée et justification :
  1. Dossier renommé en `templates/expeditions`
  2. `base.html` + `{% extends %}` dans tous les templates
  3. `reference` exclue du formulaire (générée dans `save()`), `statut` exclu (géré par la cascade des offres, règle 5), liste des entreprises limitée au type `chargeur`
  4. URL `ajouter/` placée avant `<str:reference>/` pour ne pas être interprétée comme une référence
- Vérification : `manage.py check` sans erreur, 6 tests (`ExpeditionApp/tests.py`) passent : création, refus transporteur, refus poids nul, modification, suppression, affichage des pages

## Entrée 2026-11-25
- Outil IA utilisé : assistant IA
- Prompt : Ajouter une page d'accueil et rendre le design plus professionnel et dynamique (motion design, effets 3D)
- Sortie obtenue (résumé) : vue `accueil` (statistiques réelles depuis la base) sur `/`, template `home.html` avec un camion 3D en CSS pur sur une route animée (suit la souris et le scroll), compteurs animés, cartes 3D inclinables, étapes, défilement des dernières expéditions ; `base.html` modernisé (barre de navigation en verre avec pastille animée, logo cube 3D, fond animé, barre de progression, effet d'onde au clic)
- Choix et justification :
  1. 3D en CSS (transform-style: preserve-3d) plutôt qu'une bibliothèque : aucune dépendance, page légère
  2. Les styles existants des tableaux, formulaires et boutons sont conservés : les pages CRUD n'ont pas eu à être modifiées
  3. Animations désactivées si l'utilisateur a choisi « réduire les animations » ; la scène 3D ne s'anime que lorsqu'elle est visible
- Vérification : `manage.py check` sans erreur, les 6 tests passent, toutes les pages répondent 200, rendu vérifié par capture d'écran
