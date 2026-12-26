# Politique de confidentialité d'IrisBot

**Dernière mise à jour : 26 décembre 2026**

Cette politique explique quelles données le bot Discord **Iris** (« IrisBot », « le
bot ») traite, pourquoi, combien de temps, et comment les faire supprimer. Elle complète
les [conditions d'utilisation](TERMS-OF-SERVICE.md).

## 1. En bref

- Iris enregistre surtout des identifiants Discord, des niveaux et des réglages ;
- il lit les messages pour fonctionner, mais n'en conserve le texte que dans les cas
  décrits en section 4 ;
- vos données ne sont ni vendues, ni utilisées pour de la publicité ou pour entraîner
  des modèles d'IA ;
- vous pouvez demander leur suppression à tout moment (section 9).

## 2. Qui est responsable de vos données

L'instance officielle d'Iris est exploitée par **hassanpacary** (« nous »), responsable
du traitement des données décrites ici. Pour le contacter, voir la section 12.

Le code d'Iris est libre. Si une autre personne héberge sa propre copie du bot, elle est
seule responsable des données que cette copie traite.

Discord traite aussi vos données de son côté, selon sa propre
[politique de confidentialité](https://discord.com/privacy).

## 3. Données enregistrées dans nos bases

| Données                                                                     | Utilité                               |
|-----------------------------------------------------------------------------|---------------------------------------|
| Identifiant Discord, expérience, niveau et seuil du prochain niveau         | Niveaux, profil, leaderboard, couleur |
| Identifiant Discord et identifiant du rôle de couleur                       | Couleur personnalisée                 |
| Identifiant du serveur, salons et rôle choisis, autres réglages de `/setup` | Configuration du serveur              |

Votre niveau est créé dès votre premier message dans un serveur dans lequel Iris est 
présent et où il peut lire ce message. Il est commun à tous les serveurs utilisant 
cette instance.

Ces bases ne contiennent ni le texte de vos messages, ni votre nom, ni votre avatar.

## 4. Messages et logs techniques

### Lecture des messages

Iris reçoit les messages des salons auxquels il a accès. Il s'en sert pour attribuer de
l'expérience, repérer les liens Reddit et les messages finissant par « quoi », créer les
citations et signaler les messages modifiés ou supprimés. Les messages récents sont
gardés temporairement en mémoire vive, et disparaissent au redémarrage du bot.

### Contenu des logs

Les logs techniques servent au fonctionnement, au diagnostic et à la sécurité du bot.
Ils contiennent, avec la date et l'heure :

- votre nom d'utilisateur et les commandes que vous utilisez, ainsi que, le cas échéant,
  le membre visé ;
- votre identifiant Discord et votre expérience, notamment lorsque vous envoyez un
  message (sans le texte de ce message) ;
- les arrivées et départs de membres ;
- le nom du salon et de l'auteur quand un message est modifié ou supprimé (sans son
  texte) ;
- le nom des serveurs et leurs réglages.

Le **texte** saisi n'y figure que dans ces cas :

- le message envoyé avec `/say` ;
- les options de `/roll`, `/color` et `/waf` ;
- les messages finissant par « quoi » ou contenant un lien Reddit, en entier.

## 5. Contenus publiés sur Discord

Certaines fonctionnalités publient des données dans des salons Discord :

| Fonctionnalité          | Ce qui est publié                                                                           | Où                                      |
|-------------------------|---------------------------------------------------------------------------------------------|-----------------------------------------|
| Citations               | Nom, avatar, message ou capture de la personne citée, et mention de celle qui la cite       | Salon de citations du serveur           |
| Logs de modération      | Nom, avatar et texte des messages modifiés (avant et après) ou supprimés                    | Salon de logs du serveur                |
| Arrivées et départs     | Mention du membre                                                                           | Salons choisis par le serveur           |
| Profil, avatar, niveaux | Nom, avatar, expérience et niveau                                                           | Salon où la fonctionnalité est utilisée |
| `/suggestion`           | Votre suggestion, votre nom d'utilisateur, votre avatar, le nom et l'icône de votre serveur | Salon de suggestions du serveur d'Iris  |

Les citations, les logs de modération et les messages d'arrivée et de départ ne sont
actifs que si un administrateur du serveur a configuré le salon correspondant.

Dans le leaderboard, une personne qui n'est pas membre du serveur consulté apparaît comme
utilisateur inconnu, avec son niveau, mais sans son nom.

## 6. Pourquoi nous pouvons traiter ces données ?

Lorsque le Règlement général sur la protection des données (RGPD) s'applique, ces
traitements reposent sur notre **intérêt légitime** à fournir les fonctionnalités du bot,
à le maintenir et à prévenir les abus. Vous pouvez vous y opposer (section 9).

Iris n'a pas besoin de données sensibles (santé, religion, opinions politiques, etc.).
Évitez d'en transmettre au bot.

## 7. Partage des données

Nous ne vendons pas vos données et ne les louons pas. Iris communique avec ces services :

| Service                                      | Ce qu'Iris leur transmet                           |
|----------------------------------------------|----------------------------------------------------|
| [Discord](https://discord.com)               | Les messages, images et rôles qu'il publie ou crée |
| [Reddit](https://www.reddit.com)             | Le lien de la publication à afficher               |
| [IsThereAnyDeal](https://isthereanydeal.com) | Le pays et le filtre choisis par le serveur        |
| [AniList](https://anilist.co)                | Aucune donnée d'utilisateur ou de serveur          |

Iris ne transmet pas votre identité à Reddit, IsThereAnyDeal ou AniList. Si vous ouvrez 
un lien partagé par le bot, la politique du site concerné s'applique.

Nous pouvons aussi communiquer des données si la loi nous y oblige.

## 8. Durée de conservation

- **Niveaux, couleurs et réglages** : jusqu'à votre demande de suppression, oo l'arrêt 
  du bot. Quitter un serveur ou en retirer Iris ne les efface **pas automatiquement**. 
  La commande `/reset` remet un niveau à zéro, mais ne supprime pas l'identifiant ;
- **Fichiers de logs** : leur taille est limitée, et les entrées les plus anciennes sont
  écrasées au fil du temps. La durée dépend donc de l'activité du bot. Une copie peut
  subsister dans les logs de l'hébergement jusqu'à la réinstallation du bot ;
- **Contenus publiés sur Discord** : jusqu'à leur suppression sur Discord ;
- **Médias Reddit** : les vidéos sont traitées dans un dossier temporaire, supprimé
  ensuite.

## 9. Vos droits

Vous pouvez nous demander :

- l'accès à vos données et une copie de celles-ci ;
- leur correction ou leur suppression ;
- la limitation de leur traitement ou alors, vous pouvez opposer à celui-ci.

**Comment faire :** contactez-nous (section 12) en indiquant votre nom d'utilisateur et,
si possible, votre identifiant Discord. Nous pourrons vérifier que le compte vous
appartient. La demande est gratuite, et nous répondons sous un mois au plus.

La suppression efface votre expérience, votre niveau et votre couleur enregistrée. Si
vous continuez à écrire dans un serveur dans lequel Iris est présent, un nouveau niveau 
sera créé.

**Citations et logs de modération :** ces messages se trouvent sur le serveur concerné.
Adressez-vous d'abord à ses administrateurs, qui peuvent les supprimer directement.

**Administrateurs :** vous pouvez demander la suppression des réglages de votre serveur,
notamment après avoir retiré Iris.

Si notre réponse ne vous convient pas, vous pouvez saisir l'autorité de protection des
données de votre pays. En France, il s'agit de la [CNIL](https://www.cnil.fr).

## 10. Sécurité et mineurs

Nous limitons l'accès aux bases et aux logs aux personnes chargées d'exploiter le bot.
Aucun système n'étant infaillible, nous ne pouvons pas garantir une sécurité absolue. En
cas d'incident touchant vos données, nous préviendrons Discord ainsi que, lorsque la loi
l'exige, les personnes concernées et l'autorité compétente.

Iris n'est pas destiné aux personnes de moins de 13 ans, ou n'ayant pas l'âge minimum
requis pour utiliser Discord dans leur pays. Si vous pensez que nous avons enregistré les
données de l'une d'elles, contactez-nous pour les faire supprimer.

## 11. Modifications

Cette politique peut évoluer avec le bot. La version en vigueur est celle publiée sur le
[dépôt GitHub](https://github.com/hassanpacary/IrisBot), avec sa date en haut de page.

## 12. Contact

- Sur Discord : @Camptbel ;
- Depuis un serveur dans lequel Iris est présent : commande `/suggestion` ;
- Sur GitHub : [ouvrir un ticket](https://github.com/hassanpacary/IrisBot/issues).

Les tickets GitHub sont publics et les suggestions sont lues dans un salon Discord :
n'y indiquez aucune information sensible.
