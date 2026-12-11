# Éval retrieval : `rag-codes.py`

- Date : 2026-12-11 15:15
- K : 8
- Chunks dans l'index : 13345

## Résumé

| type | questions | trouvé@8 | MRR |
|---|---:|---:|---:|
| numero | 4 | 50% | 0.50 |
| reformulation | 35 | 77% | 0.60 |
| TOTAL | 39 | 74% | 0.59 |

## Détail par question

| # | type | question | attendu | rang |
|---:|---|---|---|---:|
| 1 | reformulation | Mon voisin a abîmé ma voiture par sa faute, doit-il payer les réparations ? | Code civil, art. 1240, Code civil, art. 1241 | — |
| 2 | reformulation | Peut-on être tenu responsable d'un accident causé par simple imprudence, sans intention de nuire ? | Code civil, art. 1241 | 2 |
| 3 | reformulation | Suis-je responsable des dégâts causés par un objet dont j'ai la garde ? | Code civil, art. 1242 | 3 |
| 4 | reformulation | Quel est l'âge minimum pour se marier en France ? | Code civil, art. 144 | 2 |
| 5 | reformulation | Quels devoirs les personnes mariées ont-elles l'une envers l'autre ? | Code civil, art. 212 | 1 |
| 6 | reformulation | Quels sont les différents cas de divorce ? | Code civil, art. 229 | 1 |
| 7 | reformulation | Comment le mariage prend-il fin ? | Code civil, art. 227 | 1 |
| 8 | reformulation | À partir de quel âge devient-on majeur ? | Code civil, art. 414 | 1 |
| 9 | reformulation | Qu'est-ce que l'autorité parentale et à quoi sert-elle ? | Code civil, art. 371-1 | 1 |
| 10 | reformulation | Comment est répartie entre les deux parents la pension pour l'entretien des enfants ? | Code civil, art. 371-2 | 2 |
| 11 | reformulation | Un magazine peut-il publier des photos de ma vie privée sans mon accord ? | Code civil, art. 9 | 3 |
| 12 | reformulation | Est-il légal de vendre un de ses organes ? | Code civil, art. 16-1 | 1 |
| 13 | reformulation | Dans quels cas un médecin peut-il porter atteinte au corps d'un patient ? | Code civil, art. 16-3 | 1 |
| 14 | reformulation | Que signifie être propriétaire d'un bien ? | Code civil, art. 544 | 2 |
| 15 | reformulation | L'État peut-il m'obliger à lui céder mon terrain ? | Code civil, art. 545 | — |
| 16 | reformulation | Où et quand s'ouvre une succession ? | Code civil, art. 720 | 2 |
| 17 | reformulation | Mon frère et moi avons hérité d'une maison ensemble, puis-je le forcer à la vendre ? | Code civil, art. 815 | — |
| 18 | reformulation | Puis-je déshériter complètement mes enfants ? | Code civil, art. 912 | — |
| 19 | reformulation | Quelles conditions faut-il réunir pour qu'un contrat soit valable ? | Code civil, art. 1128 | 1 |
| 20 | reformulation | Le vendeur m'a menti pour me faire signer, le contrat est-il valable ? | Code civil, art. 1137 | — |
| 21 | reformulation | Un vendeur doit-il me signaler une information importante qu'il connaît ? | Code civil, art. 1112-1 | 1 |
| 22 | reformulation | Les prix des matières premières ont explosé, puis-je renégocier mon contrat ? | Code civil, art. 1195 | 1 |
| 23 | reformulation | La bonne foi est-elle obligatoire dans les relations contractuelles ? | Code civil, art. 1104 | 2 |
| 24 | reformulation | J'ai acheté une voiture d'occasion avec un défaut caché, quels sont mes recours ? | Code civil, art. 1641, Code civil, art. 1648 | 1 |
| 25 | reformulation | Combien de temps ai-je pour agir après avoir découvert un vice caché ? | Code civil, art. 1648 | 1 |
| 26 | reformulation | Quel est le délai de prescription de droit commun pour agir en justice ? | Code civil, art. 2224 | 1 |
| 27 | reformulation | Qui doit prouver qu'une dette a été payée ? | Code civil, art. 1353 | 1 |
| 28 | reformulation | J'ai trouvé un objet perdu, en deviens-je propriétaire ? | Code civil, art. 2276 | 1 |
| 29 | numero | Que dit l'article 1240 du Code civil ? | Code civil, art. 1240 | 1 |
| 30 | numero | Que prévoit l'article 1103 ? | Code civil, art. 1103 | — |
| 31 | numero | Que dit l'article 1101 du code civil sur le contrat ? | Code civil, art. 1101 | 1 |
| 32 | numero | Résume l'article 1582. | Code civil, art. 1582 | — |
| 33 | reformulation | Quelles conditions faut-il remplir pour se dire artisan ? | Code de l'artisanat, art. L211-1 | — |
| 34 | reformulation | Comment obtenir le titre de maître artisan ? | Code de l'artisanat, art. L221-1 | 4 |
| 35 | reformulation | Qu'est-ce qu'un compagnon dans l'artisanat ? | Code de l'artisanat, art. L214-1 | 1 |
| 36 | reformulation | Une entreprise de métier d'art a-t-elle droit à un avantage fiscal ? | Code de l'artisanat, art. L212-3 | 1 |
| 37 | reformulation | Ma grand-mère n'est plus autonome, à quelle aide a-t-elle droit ? | Code de l'action sociale et des familles, art. L232-1 | 4 |
| 38 | reformulation | Faut-il solliciter les enfants avant d'accorder l'APA à une personne âgée ? | Code de l'action sociale et des familles, art. L232-24 | — |
| 39 | reformulation | Quand on demande l'aide sociale, la famille est-elle mise à contribution ? | Code de l'action sociale et des familles, art. L132-6 | — |

## Échecs (10)

- **Mon voisin a abîmé ma voiture par sa faute, doit-il payer les réparations ?**
  - attendu : Code civil, art. 1240, Code civil, art. 1241
  - obtenu (top 3) : Code civil, art. 658, Code civil, art. 1244, Code civil, art. 1760
- **L'État peut-il m'obliger à lui céder mon terrain ?**
  - attendu : Code civil, art. 545
  - obtenu (top 3) : Code civil, art. 910, Code civil, art. 598, Code civil, art. 713
- **Mon frère et moi avons hérité d'une maison ensemble, puis-je le forcer à la vendre ?**
  - attendu : Code civil, art. 815
  - obtenu (top 3) : Code civil, art. 1671, Code civil, art. 1668, Code civil, art. 1515
- **Puis-je déshériter complètement mes enfants ?**
  - attendu : Code civil, art. 912
  - obtenu (top 3) : Code civil, art. 378-1, Code civil, art. 379-1, Code civil, art. 379
- **Le vendeur m'a menti pour me faire signer, le contrat est-il valable ?**
  - attendu : Code civil, art. 1137
  - obtenu (top 3) : Code civil, art. 1642, Code civil, art. 1356, Code civil, art. 1127-2
- **Que prévoit l'article 1103 ?**
  - attendu : Code civil, art. 1103
  - obtenu (top 3) : Code de l'artisanat, art. L111-3, Code de l'artisanat, art. R124-3, Code de l'artisanat, art. L111-2
- **Résume l'article 1582.**
  - attendu : Code civil, art. 1582
  - obtenu (top 3) : Code de l'artisanat, art. R521-5, Code de l'action sociale et des familles, art. L522-9, Code de l'artisanat, art. R123-15
- **Quelles conditions faut-il remplir pour se dire artisan ?**
  - attendu : Code de l'artisanat, art. L211-1
  - obtenu (top 3) : Code de l'artisanat, art. R221-5, Code de l'artisanat, art. R221-6, Code de l'artisanat, art. L124-1
- **Faut-il solliciter les enfants avant d'accorder l'APA à une personne âgée ?**
  - attendu : Code de l'action sociale et des familles, art. L232-24
  - obtenu (top 3) : Code de l'action sociale et des familles, art. R322-3, Code de l'action sociale et des familles, art. L422-5-1, Code de l'action sociale et des familles, art. L322-1
- **Quand on demande l'aide sociale, la famille est-elle mise à contribution ?**
  - attendu : Code de l'action sociale et des familles, art. L132-6
  - obtenu (top 3) : Code de l'action sociale et des familles, art. L222-2, Code de l'action sociale et des familles, art. R228-2, Code de l'action sociale et des familles, art. D214-18
