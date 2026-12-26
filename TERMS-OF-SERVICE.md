# Conditions d'utilisation d'IrisBot

**Dernière mise à jour : 26 décembre 2026**

Ces conditions encadrent l'utilisation du bot Discord **Iris** (« IrisBot », « le
bot »),
développé et exploité par **hassanpacary** (« l'exploitant », « nous »).

En ajoutant Iris à un serveur Discord ou en utilisant ses fonctionnalités, vous acceptez
ces conditions. Si vous ne les acceptez pas, n'utilisez pas le bot et, si vous
administrez un serveur, retirez-le.

## 1. À quoi s'appliquent ces conditions

Elles s'appliquent à l'instance d'Iris exploitée par hassanpacary.

Le [code source](https://github.com/hassanpacary/IrisBot) est distribué séparément sous
[licence MIT](LICENCE.md). Si une autre personne héberge sa propre copie du bot, elle en
est seule responsable, et ces conditions ne nous engagent pas pour cette copie.

## 2. Qui peut utiliser Iris

Vous devez avoir au moins 13 ans, ou l'âge minimum requis pour utiliser Discord dans
votre
pays s'il est plus élevé. Vous devez aussi respecter les
[conditions d'utilisation](https://discord.com/terms) et la
[charte d'utilisation](https://discord.com/guidelines) de Discord.

Pour ajouter Iris à un serveur, vous devez avoir l'autorisation de le gérer.

## 3. Ce que fait le bot

Iris est gratuit et dépendamment de la configuration du serveur, il propose :

- **Citations** : republication d'un message ou d'une capture d'écran dans un salon
  dédié, par commande, menu contextuel ou réaction, et annonce mensuelle de la citation 
  ayant reçu le plus de réactions ;
- **Niveaux** : points d'expérience (« Warmas ») gagnés en discutant, profil et
  classement ;
- **Personnalisation** : rôle de couleur et affichage d'avatar ;
- **Reddit** : aperçu enrichi des publications Reddit et de leurs médias, sur commande
  ou dès qu'un lien est posté ;
- **Promotions** : annonces de réductions sur des jeux vidéo ;
- **Gestion du serveur** : messages d'arrivée et de départ, journal des messages
  modifiés et supprimés, suppression de messages en lot ;
- **Divertissement** : `/say`, `/roll`, `/quoi` et réponses automatiques ;
- **Suggestions** : envoi de vos retours à l'équipe d'Iris avec `/suggestion`.

Les fonctionnalités peuvent évoluer, être limitées ou être retirées.

## 4. Utilisation acceptable

Vous vous engagez à ne pas utiliser Iris pour :

- enfreindre la loi, les règles de Discord ou les droits d'autrui ;
- harceler, menacer, humilier ou usurper l'identité de quelqu'un ;
- diffuser des contenus illégaux, haineux ou des informations privées sans
  autorisation ;
- diffuser des contenus réservés aux adultes hors des salons soumis à une limite d'âge ;
- envoyer du spam ou des mentions abusives, notamment avec `/say` ;
- perturber le bot, contourner ses limites ou exploiter une faille. Merci de nous
  signaler les failles plutôt que de les utiliser.

### Citations

Une citation affiche publiquement le nom, l'avatar et les propos d'une personne, ainsi
que le nom de celle qui la cite. Ne citez pas de propos privés, sensibles ou
susceptibles de nuire à leur auteur, et ne publiez pas de capture truquée. Si une
personne citée demande le retrait d'une citation, les administrateurs du serveur 
doivent la supprimer.

### Commande `/say`

Les messages envoyés avec la commande `/say` apparaitront sous le nom d'Iris, et leur
auteur n'est pas toujours révélé sur le serveur. Cette commande n'est pas anonyme pour 
autant : votre nom d'utilisateur et le texte envoyé sont enregistrés dans nos journaux 
techniques. Vous restez responsable de ce que vous faites dire au bot.

## 5. Responsabilités des administrateurs de serveur

Si vous ajoutez ou configurez Iris, il vous appartient de :

- n'accorder au bot que les permissions nécessaires ;
- choisir les salons utilisés avec `/setup` et contrôler leur accès. Le salon de logs
  reçoit le **contenu des messages modifiés et supprimés** : réservez-le à la 
- modération ;
- informer vos membres que le bot est présent, et que ce journal de logs existe si vous
  l'activez ;
- modérer les contenus publiés sur votre serveur par l'intermédiaire du bot ;
- utiliser `/purge` avec précaution : les messages supprimés **ne peuvent pas être
  restaurés** par Iris.

## 6. Contenus

Vous conservez vos droits sur les contenus que vous publiez. Vous nous autorisez
uniquement à les traiter dans la mesure nécessaire au fonctionnement du bot, par exemple
pour publier une citation ou répéter un message.

Vous devez disposer des droits nécessaires sur les contenus que vous transmettez à Iris.
Vos suggestions peuvent être utilisées librement pour améliorer le bot, sans
contrepartie
et sans garantie qu'elles soient retenues.

## 7. Services tiers

Iris s'appuie sur Discord, [Reddit](https://www.reddit.com),
[IsThereAnyDeal](https://isthereanydeal.com) et [AniList](https://anilist.co), et peut
partager des liens vers YouTube ou des boutiques de jeux. Ces services ont leurs propres
conditions. Iris n'est ni affilié à eux, ni approuvé par eux, et nous ne contrôlons ni
leurs contenus ni leur disponibilité.

Les prix, devises, réductions et dates de fin sont donnés à titre indicatif et peuvent
être inexacts ou périmés. Vérifiez toujours l'offre sur le site du vendeur avant 
d'acheter. Nous ne sommes pas partie à vos achats.

## 8. Niveaux et rôles

Les Warmas, niveaux, leaderboard et rôles n'ont aucune valeur monétaire. Ils ne peuvent
être ni échangés ni remboursés, et peuvent être modifiés, réinitialisés ou perdus.

Votre progression est **commune à tous les serveurs** qui utilisent cette instance
d'Iris. Votre niveau peut donc apparaître dans le classement d'un autre serveur
utilisant le bot.

## 9. Données traitées

Pour fonctionner, Iris lit les messages des salons auxquels il a accès. Il enregistre :

| Données                                                                        | Utilité                                |
|--------------------------------------------------------------------------------|----------------------------------------|
| Identifiant Discord, expérience et niveau                                      | Niveaux, profil, classement            |
| Identifiant Discord et identifiant du rôle de couleur                          | Couleur personnalisée                  |
| Identifiant et réglages du serveur                                             | Configuration                          |
| logs techniques : noms d'utilisateur, commandes utilisées et certains contenus | Fonctionnement, sécurité et diagnostic |

Les contenus présents dans les journaux techniques sont le texte des commandes `/say`,
les options de `/roll`, `/color` et `/waf`, et les messages qui déclenchent une réponse
automatique (message se terminant par « quoi » ou contenant un lien Reddit). Les
journaux ont une taille limitée, et les entrées les plus anciennes sont écrasées au 
fil du temps.

Les citations, les messages du journal de modération et les suggestions sont publiés
dans des salons Discord. Ils y restent jusqu'à leur suppression. Une suggestion est 
transmise au serveur d'Iris avec votre nom d'utilisateur, votre avatar et le nom de 
votre serveur.

Nous ne vendons pas vos données. Retirer le bot d'un serveur ou quitter ce serveur
**n'efface pas automatiquement** les données enregistrées. Pour demander l'accès à vos
données ou leur suppression, contactez-nous (section 13).

## 10. Disponibilité et garanties

Iris est un projet bénévole, fourni « en l'état » et selon sa disponibilité. Nous ne
garantissons pas un fonctionnement continu, sans erreurs ou sans perte de données. Ne
comptez pas sur Iris comme unique outil de modération ou de sauvegarde.

## 11. Responsabilité

Dans les limites permises par la loi, nous ne sommes pas responsables des dommages
indirects, des pertes de données, des contenus publiés par les utilisateurs, des
décisions des administrateurs de serveur ni des défaillances de services tiers.

Rien dans ces conditions n'exclut une responsabilité qui ne peut légalement l'être, ni
ne réduit les droits que la loi vous accorde, notamment en tant que consommateur ou en
matière de données personnelles.

## 12. Fin d'utilisation et modifications

Vous pouvez cesser d'utiliser Iris à tout moment. Un administrateur peut retirer le bot
depuis les paramètres du serveur.

Nous pouvons restreindre l'accès d'un utilisateur ou d'un serveur qui ne respecte pas
ces conditions, ou arrêter le bot.

Ces conditions peuvent être mises à jour. La version en vigueur est celle publiée sur le
dépôt GitHub, avec sa date en haut de page. Si vous continuez à utiliser Iris après une
modification, vous acceptez la nouvelle version.

## 13. Contact

- Sur Discord : @Camptbel ;
- Depuis un serveur dans lequel Iris est présent : commande `/suggestion` ;
- Sur GitHub : [ouvrir un ticket](https://github.com/hassanpacary/IrisBot/issues).

Les tickets GitHub sont publics et les suggestions sont lues dans un salon Discord :
n'y indiquez aucune information sensible.

## 14. Droit applicable

Ces conditions sont régies par le droit français, sous réserve des dispositions
impératives plus protectrices de votre pays de résidence. En cas de désaccord,
contactez-nous d'abord afin de chercher une solution amiable.
