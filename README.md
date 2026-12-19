# Freebox Custom Integration for Home Assistant

[![Release](https://img.shields.io/github/v/release/noiwid/freebox_custom)](https://github.com/noiwid/freebox_custom/releases)

L'intégration **Freebox officielle** de Home Assistant 2026.12.2, avec ce qui lui manque encore pour la Freebox Delta (v7) et son pack sécurité :

- **Portes de garage et stores** (`cover`, catégorie `opener`) : ouvrir, fermer, stop et position. Le code s'appuie sur le relevé d'une porte Somfy io et n'a pas encore été essayé sur du vrai matériel : faites les premiers essais devant la porte.
- **Pause Internet par profil** (`switch`) : un interrupteur « Accès Internet <profil> » par profil du contrôle parental. Éteint, il met le profil en pause comme le bouton Pause de Freebox OS ; rallumé, le profil reprend son planning. L'application Home Assistant doit avoir le droit « Contrôle parental » dans Freebox OS (Paramètres, Gestion des accès, Applications), puis recharger l'intégration. L'option « Utilisateurs autorisés à mettre un profil en pause » (bouton Configurer de l'intégration) réserve ces interrupteurs aux utilisateurs cochés et aux administrateurs ; les automatisations ne sont pas concernées.
- **Détecteurs de mouvement et d'ouverture réactifs** : la Freebox ne pousse pas les détections, et l'intégration officielle ne les lit que toutes les 30 secondes. Ici ils sont interrogés toutes les 2 secondes.

Tout le reste vient de l'intégration officielle, sans modification : volets roulants, alarme, caméras, suivi des appareils du réseau, état de la connexion, débits, ports réseau, températures, ventilateurs, disques, Wi-Fi, appels manqués, redémarrage de la box.

**Version actuelle : 2026.12.2.1**, basée sur l'intégration officielle de Home Assistant 2026.12.2 (`freebox-api` 1.3.1). Il faut Home Assistant 2026.12 ou plus récent ; avant, prenez la 2026.10.4.8.

## Installation

1. Copiez les fichiers de ce dépôt dans `custom_components/freebox/` de votre Home Assistant.
2. Redémarrez Home Assistant. Le dossier remplace l'intégration officielle Freebox, qui porte le même nom.
3. Si la Freebox n'est pas encore configurée : Paramètres > Appareils et services > Ajouter une intégration > Freebox, puis appuyez sur la flèche droite de la box pour valider.
4. Dans Freebox OS, `Paramètres > Gestion des accès`, donnez à l'application Home Assistant les droits « Gestion de l'alarme et maison connectée », « Accès aux caméras » et « Provisionnement des équipements ».

### Venir de l'ancienne version (2025.01)

L'ancienne version de ce dépôt reposait sur un fork de 2020 de l'intégration. La nouvelle repart de la version officielle à jour :

- les identifiants d'entités (`cover.volet_salon`, `alarm_control_panel.…`) sont conservés ;
- remplacez simplement le contenu de `custom_components/freebox/` puis redémarrez ;
- l'option « use_home_api » disparaît : les équipements Freebox Home sont toujours chargés quand les droits sont donnés.

## Limitations

- **Pas de position pour les volets RTS** : le protocole RTS n'envoie aucun retour. Home Assistant connaît le dernier ordre envoyé, pas la position réelle du volet.
- **À chaque mise à jour de Home Assistant**, ce dossier continue de remplacer l'intégration officielle. Une nouvelle version de ce dépôt suit les versions de Home Assistant qui modifient l'intégration Freebox.
- Si vous n'avez que des volets et Home Assistant 2026.12 ou plus récent, l'intégration officielle suffit.

## Fichiers modifiés par rapport à l'intégration officielle

Le dépôt repart à chaque fois de l'intégration officielle : un commit « Base » la reprend telle quelle, le suivant ajoute ce qui suit.

| Fichier | Changement |
|---|---|
| `cover.py`, `const.py` | Portes de garage et stores (catégorie `opener`) |
| `binary_sensor.py` | Détecteurs de mouvement et d'ouverture interrogés toutes les 2 s |
| `switch.py`, `router.py` | Interrupteur « Accès Internet <profil> » par profil du contrôle parental (API `profile/` et `network_control/`) |
| `config_flow.py`, `const.py` | Option `allowed_users` : utilisateurs autorisés à mettre un profil en pause |
| `__init__.py` | Une session fermée pendant une mise à jour n'est plus une erreur non gérée |
| `manifest.json` | Champ `version` requis pour une intégration personnalisée |
| `translations/` | `en.json` et `fr.json` complets (les traductions de l'officielle ne sont pas reprises automatiquement) |

## Support

Ouvrez une issue sur ce dépôt.

---

Basé sur l'intégration Freebox de Home Assistant, de [Quentame](https://github.com/Quentame) et des contributeurs [hacf-fr](https://github.com/hacf-fr), et sur le travail de [gvigroux](https://github.com/gvigroux) pour les volets.

**Auteur :** [noiwid](https://github.com/noiwid)
