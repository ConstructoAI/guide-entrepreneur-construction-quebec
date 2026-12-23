## gpc3-001 | calcul | notion
= 10*8*0.1*1.05 => 8.4
FR Vous coulez une dalle de 10 m sur 8 m, d'une épaisseur de 100 mm. Vous ajoutez 5 % de pertes. Quel volume de béton commandez-vous?
+ 8,4 m³
- 8 m³
- 8,8 m³
- 84 m³
> 10 × 8 × 0,1 = 8 m³, puis 8 × 1,05 = 8,4 m³. L'erreur classique est d'oublier de convertir 100 mm en 0,1 m, ou d'oublier les pertes.
EN You are pouring a slab 10 m by 8 m, with a thickness of 100 mm. You add 5% for waste. What volume of concrete do you order?
+ 8.4 m³
- 8 m³
- 8.8 m³
- 84 m³
> 10 × 8 × 0.1 = 8 m³, then 8 × 1.05 = 8.4 m³. The classic mistake is forgetting to convert 100 mm to 0.1 m, or forgetting the waste.

## gpc3-002 | calcul | notion
= 24*30*(4/12)/27 => 8.9
FR Une dalle mesure 24 pi sur 30 pi et a 4 po d'épaisseur. Combien de verges cubes de béton faut-il, sans compter les pertes?
+ Environ 8,9 v³
- Environ 6,7 v³
- Environ 26,7 v³
- Environ 80 v³
> 24 × 30 × 4 ÷ 12 = 240 pi³. Une verge cube contient 27 pi³ : 240 ÷ 27 = 8,9 v³. Diviser par 9, comme pour une surface, donne 26,7.
EN A slab measures 24 ft. by 30 ft. and is 4 in. thick. How many cubic yards of concrete are needed, not counting waste?
+ About 8.9 cu. yd.
- About 6.7 cu. yd.
- About 26.7 cu. yd.
- About 80 cu. yd.
> 24 × 30 × 4 ÷ 12 = 240 cu. ft. A cubic yard contains 27 cu. ft.: 240 ÷ 27 = 8.9 cu. yd. Dividing by 9, as you would for an area, gives 26.7.

## gpc3-003 | calcul | notion
= ceil(2300*1.10/(4*12)) => 53
FR Les murs et les plafonds d'un logement totalisent 2 300 pi² de surface nette. Vous prévoyez 10 % de pertes et des panneaux de gypse de 4 pi sur 12 pi. Combien de panneaux commandez-vous?
+ 53
- 48
- 52
- 58
> 2 300 × 1,10 = 2 530 pi², et un panneau couvre 48 pi² : 2 530 ÷ 48 = 52,7. On arrondit toujours vers le haut, donc 53 panneaux. Sans les pertes, on en trouve 48.
EN The walls and ceilings of a dwelling total 2,300 sq. ft. of net area. You allow 10% for waste and use drywall sheets of 4 ft. by 12 ft. How many sheets do you order?
+ 53
- 48
- 52
- 58
> 2,300 × 1.10 = 2,530 sq. ft., and one sheet covers 48 sq. ft.: 2,530 ÷ 48 = 52.7. Always round up, so 53 sheets. Without the waste, you get 48.

## gpc3-004 | calcul | notion
= ceil(1200*1.12*1.10/33) => 45
FR Vu de dessus, un toit couvre 1 200 pi², débords compris. Sa pente donne un facteur de 1,12. Vous prévoyez 10 % de pertes, et un paquet de bardeaux couvre 33 pi². Combien de paquets commandez-vous?
+ 45
- 37
- 40
- 41
> La surface réelle est de 1 200 × 1,12 = 1 344 pi². Avec les pertes : environ 1 478 pi². Puis 1 478 ÷ 33 = 44,8, arrondi à 45 paquets. Oublier la pente donne 40 paquets : la couverture reste inachevée.
EN Seen from above, a roof covers 1,200 sq. ft., overhangs included. Its slope gives a factor of 1.12. You allow 10% for waste, and one bundle of shingles covers 33 sq. ft. How many bundles do you order?
+ 45
- 37
- 40
- 41
> The real area is 1,200 × 1.12 = 1,344 sq. ft. With waste: about 1,478 sq. ft. Then 1,478 ÷ 33 = 44.8, rounded up to 45 bundles. Forgetting the slope gives 40 bundles: the roofing is left unfinished.

## gpc3-005 | calcul | notion
= sqrt(4**2+3**2)*12*2 => 120
FR Un toit a deux versants identiques de 12 m de longueur. Chaque versant couvre 4 m à l'horizontale et monte de 3 m. Quelle surface faut-il couvrir en tout, sans débords ni pertes?
+ 120 m²
- 60 m²
- 84 m²
- 96 m²
> Le côté en pente forme un triangle rectangle : √(4² + 3²) = 5 m. Donc 5 × 12 = 60 m² par versant, et 120 m² pour les deux. Le résultat de 96 m² est la surface vue de dessus, sans la pente.
EN A roof has two identical slopes, each 12 m long. Each slope covers 4 m horizontally and rises 3 m. What total area must be covered, without overhangs or waste?
+ 120 m²
- 60 m²
- 84 m²
- 96 m²
> The sloped side forms a right triangle: √(4² + 3²) = 5 m. So 5 × 12 = 60 m² per slope, and 120 m² for both. The result of 96 m² is the area seen from above, without the slope.

## gpc3-006 | calcul | notion
= ceil(300*1.25/15) => 25
FR Vous devez excaver et transporter 300 m³ de sol mesuré en place. Une fois creusé, ce sol foisonne de 25 %. Chaque camion transporte 15 m³ de sol foisonné. Combien de voyages prévoyez-vous?
+ 25
- 16
- 20
- 30
> Le sol creusé prend plus de place : 300 × 1,25 = 375 m³, et 375 ÷ 15 = 25 voyages. Compter sur le volume en place donne 20 voyages, donc un transport sous-estimé.
EN You must excavate and haul away 300 m³ of soil measured in place. Once dug up, this soil swells by 25%. Each truck carries 15 m³ of loose soil. How many trips do you plan for?
+ 25
- 16
- 20
- 30
> Excavated soil takes up more room: 300 × 1.25 = 375 m³, and 375 ÷ 15 = 25 trips. Counting on the volume in place gives 20 trips, so the hauling is underestimated.

## gpc3-007 | calcul | notion
= 40*(2*6*12/12)/1000*1200 => 576
FR Vous achetez 40 pièces de bois de 2 po × 6 po × 12 pi (dimensions nominales), à 1 200 $ les 1 000 pieds mesure de planche (PMP). Un PMP équivaut à 1 po × 12 po × 1 pi. Quel est le coût avant taxes?
+ 576 $
- 288 $
- 480 $
- 691,20 $
> Chaque pièce contient 2 × 6 × 12 ÷ 12 = 12 PMP, donc 40 pièces font 480 PMP. À 1,20 $ le PMP, le coût est de 576 $. Le 480 est une quantité de bois, pas un prix.
EN You are buying 40 pieces of lumber, 2 in. × 6 in. × 12 ft. (nominal dimensions), at $1,200 per 1,000 board feet. One board foot equals 1 in. × 12 in. × 1 ft. What is the cost before taxes?
+ $576
- $288
- $480
- $691.20
> Each piece contains 2 × 6 × 12 ÷ 12 = 12 board feet, so 40 pieces make 480 board feet. At $1.20 per board foot, the cost is $576. The 480 is a quantity of lumber, not a price.

## gpc3-008 | calcul | guide ch09
= 60/1500*2300*72 => 6624
FR Sur votre dernier chantier, la pose de 1 500 pi² de gypse a pris 60 heures. Le prochain en compte 2 300 pi², dans les mêmes conditions. Une heure vous coûte 72 $. Quel coût de main-d'œuvre prévoyez-vous?
+ 6 624 $
- 4 320 $
- 7 200 $
- 9 936 $
> Votre rendement est de 60 ÷ 1 500 = 0,04 heure par pied carré. Pour 2 300 pi², il faut 92 heures, et 92 × 72 $ = 6 624 $. Reprendre les 60 heures sans les ajuster donne 4 320 $.
EN On your last job, hanging 1,500 sq. ft. of drywall took 60 hours. The next one has 2,300 sq. ft., under the same conditions. One hour costs you $72. What labour cost do you plan for?
+ $6,624
- $4,320
- $7,200
- $9,936
> Your production rate is 60 ÷ 1,500 = 0.04 hours per square foot. For 2,300 sq. ft., you need 92 hours, and 92 × $72 = $6,624. Reusing the 60 hours without adjusting them gives $4,320.

## gpc3-009 | calcul | notion
= 42*1.40*80 => 4704
FR Le salaire d'un charpentier est de 42 $ l'heure. Les cotisations et les avantages payés par l'employeur ajoutent 40 % de ce salaire. Quel coût de main-d'œuvre prévoyez-vous pour 80 heures?
+ 4 704 $
- 3 360 $
- 5 600 $
- 6 048 $
> 42 $ × 1,40 = 58,80 $ l'heure, et 58,80 $ × 80 = 4 704 $. Oublier les charges de l'employeur donne 3 360 $ : il manque alors 1 344 $ dans votre prix.
EN A carpenter's wage is $42 per hour. The contributions and benefits paid by the employer add 40% of that wage. What labour cost do you plan for 80 hours?
+ $4,704
- $3,360
- $5,600
- $6,048
> $42 × 1.40 = $58.80 per hour, and $58.80 × 80 = $4,704. Forgetting the employer's charges gives $3,360: your price is then $1,344 short.

## gpc3-010 | calcul | guide ch09
= 120000/800000*100 => 15
FR Vos frais généraux sont de 120 000 $ par année et vous prévoyez 800 000 $ de ventes. Quelle part du prix de vente de chaque contrat doit servir à payer ces frais?
+ 15 %
- 6,7 %
- 12 %
- 17,6 %
> 120 000 $ ÷ 800 000 $ = 15 % des ventes. Si vos ventes tombent à 600 000 $, la même dépense pèse 20 % : refaites ce calcul chaque année.
EN Your overhead is $120,000 per year and you expect $800,000 in sales. What share of the selling price of each contract must go to paying this overhead?
+ 15%
- 6.7%
- 12%
- 17.6%
> $120,000 ÷ $800,000 = 15% of sales. If your sales drop to $600,000, the same expense weighs 20%: redo this calculation every year.

## gpc3-011 | calcul | guide ch09
= 42000*1.05/(1-0.18-0.12) => 63000
FR Le coût direct d'un projet est de 42 000 $. Vous ajoutez 5 % de ce coût pour les imprévus. Vos frais généraux représentent 18 % du prix de vente et votre profit, 12 % du prix de vente. Quel prix demandez-vous, avant taxes?
+ 63 000 $
- 54 600 $
- 57 330 $
- 60 000 $
> 42 000 $ × 1,05 = 44 100 $. Il reste 70 % du prix pour couvrir ce montant : 44 100 $ ÷ 0,70 = 63 000 $. Ajouter 30 % au coût donne 57 330 $, donc un profit bien plus mince que prévu.
EN The direct cost of a project is $42,000. You add 5% of that cost for contingency. Your overhead represents 18% of the selling price and your profit, 12% of the selling price. What price do you ask, before taxes?
+ $63,000
- $54,600
- $57,330
- $60,000
> $42,000 × 1.05 = $44,100. That leaves 70% of the price to cover this amount: $44,100 ÷ 0.70 = $63,000. Adding 30% to the cost gives $57,330, so a much thinner profit than planned.

## gpc3-012 | calcul | notion
= 80000*1.15 => 92000
FR Le coût de revient complet d'un projet est de 80 000 $. Vous voulez un bénéfice égal à 15 % du coût, et non du prix de vente. Quel prix demandez-vous, avant taxes?
+ 92 000 $
- 94 118 $
- 95 000 $
- 96 000 $
> Une majoration se calcule sur le coût : 80 000 $ × 1,15 = 92 000 $. Le montant de 94 118 $ correspond à une marge de 15 % sur le prix de vente, soit 80 000 $ ÷ 0,85.
EN The full cost of a project is $80,000. You want a profit equal to 15% of the cost, not of the selling price. What price do you ask, before taxes?
+ $92,000
- $94,118
- $95,000
- $96,000
> A markup is calculated on the cost: $80,000 × 1.15 = $92,000. The amount of $94,118 corresponds to a 15% margin on the selling price, or $80,000 ÷ 0.85.

## gpc3-013 | calcul | guide ch09
= 25/125*100 => 20
FR Vous fixez tous vos prix en ajoutant 25 % au coût de revient complet. Quelle marge obtenez-vous, en pourcentage du prix de vente?
+ 20 %
- 22,5 %
- 25 %
- 33,3 %
> Pour un coût de 100 $, le prix est de 125 $ et le bénéfice de 25 $ : 25 ÷ 125 = 20 %. La majoration se calcule sur le coût et la marge sur le prix, donc la marge est toujours plus petite.
EN You set all your prices by adding 25% to the full cost. What margin do you get, as a percentage of the selling price?
+ 20%
- 22.5%
- 25%
- 33.3%
> For a cost of $100, the price is $125 and the profit is $25: 25 ÷ 125 = 20%. Markup is calculated on the cost and margin on the price, so the margin is always smaller.

## gpc3-014 | calcul | notion
= 150*45 => 6750
FR Un contrat à prix unitaires prévoit environ 120 m³ de roc à 45 $ le mètre cube, sans clause de révision de ce prix. Vous en enlevez 150 m³, mesurés et acceptés. Combien facturez-vous pour ce poste, avant taxes?
+ 6 750 $
- 5 400 $
- 6 075 $
- 8 100 $
> À prix unitaires, on paie la quantité réelle : 150 × 45 $ = 6 750 $. Les 120 m³ ne sont qu'une prévision. À forfait, vous auriez reçu 5 400 $ et absorbé la différence.
EN A unit price contract provides for about 120 m³ of rock at $45 per cubic metre, with no clause to revise this price. You remove 150 m³, measured and accepted. How much do you bill for this item, before taxes?
+ $6,750
- $5,400
- $6,075
- $8,100
> With unit prices, the actual quantity is paid: 150 × $45 = $6,750. The 120 m³ is only a forecast. With a fixed price, you would have received $5,400 and absorbed the difference.

## gpc3-015 | calcul | notion
= 12000*(1-0.02) => 11760
FR Un fournisseur vous facture 12 000 $. Il accorde un escompte de 2 % si vous payez dans les 10 jours. Sinon, tout est dû dans 30 jours. Vous payez le 8e jour. Combien versez-vous, sans tenir compte des taxes?
+ 11 760 $
- 11 880 $
- 11 940 $
- 12 000 $
> L'escompte s'applique, car le paiement arrive dans les 10 jours : 12 000 $ × 0,98 = 11 760 $. Gagner 2 % en payant au jour 10 plutôt qu'au jour 30 est très rentable, si vos liquidités le permettent.
EN A supplier invoices you $12,000. They grant a 2% discount if you pay within 10 days. Otherwise, the full amount is due in 30 days. You pay on the 8th day. How much do you pay, leaving taxes aside?
+ $11,760
- $11,880
- $11,940
- $12,000
> The discount applies because the payment arrives within 10 days: $12,000 × 0.98 = $11,760. Earning 2% by paying on day 10 instead of day 30 is very worthwhile, if your cash flow allows it.

## gpc3-016 | calcul | notion
= min(505000-480000, 0.10*480000) => 25000
FR Le plus bas soumissionnaire, à 480 000 $, refuse de signer. Le suivant demande 505 000 $. La garantie de soumission couvre l'écart entre les deux prix, jusqu'à 10 % de la soumission retirée. Combien le client peut-il réclamer sur cette garantie?
+ 25 000 $
- 48 000 $
- 50 500 $
- 73 000 $
> L'écart est de 505 000 - 480 000 = 25 000 $. C'est moins que le plafond de 48 000 $, donc le client réclame l'écart seulement. Déposer un prix trop bas par erreur peut donc coûter très cher.
EN The lowest bidder, at $480,000, refuses to sign. The next one asks $505,000. The bid security covers the difference between the two prices, up to 10% of the withdrawn bid. How much can the client claim on this security?
+ $25,000
- $48,000
- $50,500
- $73,000
> The difference is 505,000 - 480,000 = $25,000. That is less than the ceiling of $48,000, so the client claims only the difference. Submitting a price that is too low by mistake can therefore be very costly.

## gpc3-017 | calcul | guide ch09
= min(38000, 35500+1200+1800, 36900+900) => 37800
FR Trois sous-traitants vous donnent un prix. Le premier : 38 000 $, tout inclus. Le deuxième : 35 500 $, sans le nettoyage (1 200 $) ni les percements (1 800 $). Le troisième : 36 900 $, sans l'échafaudage (900 $). Lequel est le plus bas une fois complété?
+ Le troisième, à 37 800 $
- Le premier, à 38 000 $
- Le deuxième, à 35 500 $
- Le deuxième, à 36 700 $
> Le premier reste à 38 000 $. Le deuxième devient 35 500 + 1 200 + 1 800 = 38 500 $. Le troisième devient 36 900 + 900 = 37 800 $. On compare d'abord les exclusions, ensuite les montants.
EN Three subcontractors give you a price. The first: $38,000, all included. The second: $35,500, without cleanup ($1,200) or drilling ($1,800). The third: $36,900, without scaffolding ($900). Which one is the lowest once completed?
+ The third, at $37,800
- The first, at $38,000
- The second, at $35,500
- The second, at $36,700
> The first stays at $38,000. The second becomes 35,500 + 1,200 + 1,800 = $38,500. The third becomes 36,900 + 900 = $37,800. Compare the exclusions first, then the amounts.

## gpc3-018 | calcul | notion
= 200*6*1.57 => 1884
FR Un plan demande 200 barres d'armature de 6 m chacune. Selon la fiche du fournisseur, cette barre pèse 1,57 kg par mètre. Quelle masse d'acier commandez-vous, sans pertes ni chevauchements?
+ 1 884 kg
- 314 kg
- 942 kg
- 1 256 kg
> La longueur totale est de 200 × 6 = 1 200 m, et 1 200 × 1,57 = 1 884 kg. Le résultat de 314 kg oublie que chaque barre a 6 m de longueur.
EN A drawing calls for 200 reinforcing bars of 6 m each. According to the supplier's data sheet, this bar weighs 1.57 kg per metre. What mass of steel do you order, without waste or laps?
+ 1,884 kg
- 314 kg
- 942 kg
- 1,256 kg
> The total length is 200 × 6 = 1,200 m, and 1,200 × 1.57 = 1,884 kg. The result of 314 kg forgets that each bar is 6 m long.

## gpc3-019 | calcul | notion
= 1200*0.3048**2 => 111
FR Un plan donne une surface de 1 200 pi². Votre fournisseur vend au mètre carré. Sachant que 1 pi = 0,3048 m, à combien de mètres carrés correspond cette surface?
+ Environ 111 m²
- Environ 37 m²
- Environ 366 m²
- Environ 394 m²
> Pour une surface, le facteur s'applique deux fois : 1 200 × 0,3048 × 0,3048 = 111 m². L'appliquer une seule fois, comme pour une longueur, donne 366.
EN A plan gives an area of 1,200 sq. ft. Your supplier sells by the square metre. Knowing that 1 ft. = 0.3048 m, how many square metres is this area?
+ About 111 m²
- About 37 m²
- About 366 m²
- About 394 m²
> For an area, the factor applies twice: 1,200 × 0.3048 × 0.3048 = 111 m². Applying it only once, as you would for a length, gives 366.

## gpc3-020 | calcul | notion
= min(15*450, 3*1600, 4500) => 4500
FR Une nacelle se loue 450 $ par jour, 1 600 $ par semaine ou 4 500 $ par mois. Vous en avez besoin pendant 3 semaines d'affilée, soit 15 jours ouvrables. Quel est le coût de location le plus bas?
+ 4 500 $
- 4 800 $
- 6 000 $
- 6 750 $
> Au jour : 15 × 450 = 6 750 $. À la semaine : 3 × 1 600 = 4 800 $. Le tarif au mois, à 4 500 $, coûte moins cher, même si vous rendez la nacelle plus tôt.
EN A boom lift rents for $450 per day, $1,600 per week or $4,500 per month. You need it for 3 weeks in a row, or 15 working days. What is the lowest rental cost?
+ $4,500
- $4,800
- $6,000
- $6,750
> By the day: 15 × 450 = $6,750. By the week: 3 × 1,600 = $4,800. The monthly rate, at $4,500, costs less, even if you return the lift early.

## gpc3-021 | calcul | notion
= (300+60+40*75)*14 => 47040
FR Un chantier doit durer 14 semaines. Chaque semaine, vous payez 300 $ pour la roulotte, 60 $ pour les toilettes et 40 heures de contremaître à 75 $ l'heure. Combien prévoyez-vous pour ces frais de chantier?
+ 47 040 $
- 3 360 $
- 5 040 $
- 42 000 $
> Par semaine : 300 + 60 + 3 000 = 3 360 $. Pour 14 semaines : 47 040 $. Ces frais suivent la durée : chaque semaine de retard ajoute 3 360 $ à vos coûts.
EN A project should last 14 weeks. Each week, you pay $300 for the site trailer, $60 for the toilets and 40 hours of a foreperson at $75 per hour. How much do you allow for these site costs?
+ $47,040
- $3,360
- $5,040
- $42,000
> Per week: 300 + 60 + 3,000 = $3,360. For 14 weeks: $47,040. These costs follow the duration: every week of delay adds $3,360 to your costs.

## gpc3-022 | calcul | notion
= 324000/1800*2100*1.05 => 396900
FR L'an dernier, une maison de 1 800 pi² vous a coûté 324 000 $. Vous préparez une estimation préliminaire pour une maison de 2 100 pi² de même qualité. Vos coûts ont monté de 5 % depuis. Quel coût prévoyez-vous?
+ 396 900 $
- 340 200 $
- 378 000 $
- 415 800 $
> Le coût passé est de 324 000 ÷ 1 800 = 180 $ le pied carré. Ensuite, 180 × 2 100 = 378 000 $, et 378 000 × 1,05 = 396 900 $. Cette méthode sert à valider un budget, pas à signer un forfait.
EN Last year, an 1,800 sq. ft. house cost you $324,000. You are preparing a preliminary estimate for a 2,100 sq. ft. house of the same quality. Your costs have risen by 5% since then. What cost do you expect?
+ $396,900
- $340,200
- $378,000
- $415,800
> The past cost is 324,000 ÷ 1,800 = $180 per square foot. Then 180 × 2,100 = $378,000, and 378,000 × 1.05 = $396,900. This method is for checking a budget, not for signing a fixed price.

## gpc3-023 | calcul | notion
= (5200+4000+800)/200*1.25 => 62.5
FR Pour poser 200 m² de pavé, vous prévoyez 5 200 $ de matériaux, 4 000 $ de main-d'œuvre et 800 $ d'équipement. Vous ajoutez 25 % de ce coût pour les frais généraux et le profit. Quel prix unitaire soumettez-vous, avant taxes?
+ 62,50 $ le mètre carré
- 50,00 $ le mètre carré
- 57,50 $ le mètre carré
- 66,67 $ le mètre carré
> Le coût total est de 10 000 $, soit 50 $ le mètre carré. Avec 25 % du coût en plus : 50 × 1,25 = 62,50 $. Diviser par 0,75 donne 66,67 $ : ce serait 25 % du prix de vente, pas du coût.
EN To lay 200 m² of pavers, you plan for $5,200 of materials, $4,000 of labour and $800 of equipment. You add 25% of that cost for overhead and profit. What unit price do you submit, before taxes?
+ $62.50 per square metre
- $50.00 per square metre
- $57.50 per square metre
- $66.67 per square metre
> The total cost is $10,000, or $50 per square metre. With 25% of the cost added: 50 × 1.25 = $62.50. Dividing by 0.75 gives $66.67: that would be 25% of the selling price, not of the cost.

## gpc3-024 | calcul | notion
= 52000-3000+3850 => 52850
FR Votre contrat de 52 000 $ comprend une allocation de 3 000 $ pour la céramique. Selon le contrat, l'écart avec le coût réel s'ajoute au prix ou s'en retranche, sans majoration. La cliente choisit une céramique à 3 850 $. Quel est le nouveau prix, avant taxes?
+ 52 850 $
- 51 150 $
- 52 000 $
- 55 850 $
> L'allocation est déjà dans le prix. On ajoute donc seulement l'écart : 3 850 - 3 000 = 850 $, et 52 000 + 850 = 52 850 $. Ajouter les 3 850 $ au complet ferait payer la céramique deux fois.
EN Your $52,000 contract includes a $3,000 allowance for ceramic tile. Under the contract, the difference with the actual cost is added to or deducted from the price, without markup. The client chooses tile at $3,850. What is the new price, before taxes?
+ $52,850
- $51,150
- $52,000
- $55,850
> The allowance is already in the price. You therefore add only the difference: 3,850 - 3,000 = $850, and 52,000 + 850 = $52,850. Adding the full $3,850 would charge for the tile twice.

## gpc3-025 | regle | CCQ-1991 1390
FR Votre soumission dit : « Valide 30 jours. » Dix jours après que le client l'a reçue, le prix du bois grimpe. Il ne l'a pas encore acceptée. Pouvez-vous retirer votre prix?
+ Non, l'offre vous lie jusqu'à la fin du délai
- Oui, tant que le client n'a pas signé
- Oui, si une facture prouve la hausse du bois
- Non, une soumission ne se retire jamais
> Une offre assortie d'un délai est irrévocable jusqu'à la fin de ce délai. Sans délai, vous pourriez la retirer tant que l'acceptation ne vous est pas parvenue. Quand les prix montent, donnez un délai court.
EN Your bid says: “Valid for 30 days.” Ten days after the client received it, the price of lumber jumps. They have not accepted it yet. Can you withdraw your price?
+ No, the offer binds you until the end of the period
- Yes, as long as the client has not signed
- Yes, if an invoice proves the increase in lumber
- No, a bid can never be withdrawn
> An offer with a time limit cannot be revoked before that limit expires. Without a time limit, you could withdraw it until the acceptance reaches you. When prices are rising, give a short period.

## gpc3-026 | regle | CCQ-1991 1393
FR Un client signe votre soumission et vous la renvoie. Il a toutefois rayé votre prix de 18 000 $ et écrit 16 500 $. Vous n'avez encore rien accepté. Quelle est la situation?
+ Aucun contrat : le client vous fait une nouvelle offre
- Un contrat au prix de 16 500 $, car le client a signé
- Un contrat au prix de 18 000 $, car vous avez signé
- Un contrat à mi-chemin entre les deux prix
> Une acceptation qui change un élément essentiel, comme le prix, ne vaut pas acceptation. Elle peut constituer une nouvelle offre, que vous êtes libre d'accepter ou de refuser. Ne commencez rien avant d'avoir réglé ce point.
EN A client signs your bid and returns it. However, they crossed out your price of $18,000 and wrote $16,500. You have not accepted anything yet. What is the situation?
+ No contract: the client is making you a new offer
- A contract at the price of $16,500, because the client signed
- A contract at the price of $18,000, because you signed
- A contract halfway between the two prices
> An acceptance that changes an essential element, such as the price, is not an acceptance. It can be a new offer, which you are free to accept or refuse. Start nothing until this point is settled.

## gpc3-027 | regle | CCQ-1991 1385, 1386, 1388
FR Votre soumission décrit les travaux, le prix et les délais, et elle est encore valide. L'entreprise cliente vous écrit « Nous acceptons votre soumission », sans rien changer. Aucun autre document n'est signé. Y a-t-il un contrat?
+ Oui, l'acceptation d'une offre complète forme le contrat
- Non, il faut d'abord qu'un acompte soit versé
- Non, il faut un contrat signé devant notaire
- Oui, mais seulement à partir du début des travaux
> Une soumission complète est une offre de contracter. Le contrat se forme dès que l'autre partie l'accepte telle quelle. Relisez donc votre soumission comme un contrat avant de l'envoyer.
EN Your bid describes the work, the price and the deadlines, and it is still valid. The client company writes to you “We accept your bid” without changing anything. No other document is signed. Is there a contract?
+ Yes, accepting a complete offer forms the contract
- No, a deposit must be paid first
- No, a contract signed before a notary is needed
- Yes, but only once the work starts
> A complete bid is an offer to contract. The contract is formed as soon as the other party accepts it as is. So reread your bid as if it were a contract before you send it.

## gpc3-028 | regle | CCQ-1991 1392
FR Votre offre était valide 30 jours, sans prolongation. La cliente vous fait parvenir son acceptation le 45e jour. Entre-temps, vos prix ont monté. Êtes-vous obligé d'exécuter les travaux au prix offert?
+ Non, l'offre est devenue caduque à la fin du délai
- Oui, car vous ne l'avez jamais retirée par écrit
- Oui, car une offre reste valable au moins 60 jours
- Non, sauf si la cliente verse un acompte
> L'offre tombe si l'acceptation n'est pas reçue avant la fin du délai. L'acceptation tardive peut valoir comme nouvelle offre de la cliente : à vous de l'accepter ou de proposer un nouveau prix.
EN Your offer was valid for 30 days, with no extension. The client sends you their acceptance on the 45th day. In the meantime, your prices have gone up. Must you do the work at the price offered?
+ No, the offer lapsed at the end of the period
- Yes, because you never withdrew it in writing
- Yes, because an offer stays valid for at least 60 days
- No, unless the client pays a deposit
> An offer lapses if the acceptance is not received before the period ends. The late acceptance can count as a new offer from the client: it is up to you to accept it or propose a new price.

## gpc3-029 | regle | CCQ-1991 2109
FR Vous signez un contrat à forfait de 85 000 $. Grâce à une bonne organisation, vous terminez avec 60 heures de moins que prévu. Le client exige une baisse de prix. Que prévoit le Code civil?
+ Le client doit payer le prix convenu au complet
- Le client peut déduire le coût des 60 heures
- Le client peut déduire la moitié de l'économie
- Le prix doit être fixé de nouveau par un expert
> À forfait, le prix ne baisse pas si l'ouvrage a coûté moins cher que prévu. En revanche, il ne monte pas non plus si vous avez mal calculé, sauf entente contraire.
EN You sign a fixed price contract for $85,000. Thanks to good organization, you finish with 60 fewer hours than planned. The client demands a lower price. What does the Civil Code provide?
+ The client must pay the full price agreed
- The client can deduct the cost of the 60 hours
- The client can deduct half of the savings
- The price must be set again by an expert
> With a fixed price, the price does not go down if the work cost less than expected. On the other hand, it does not go up either if you miscalculated, unless otherwise agreed.

## gpc3-030 | regle | CCQ-1991 2107
FR Au moment de signer, vous avez donné une estimation de 20 000 $, sans prix ferme. Le coût final est de 24 000 $. Dans quel cas le client doit-il payer la hausse?
+ Seulement si elle vient de travaux imprévisibles
- Dans tous les cas, car une estimation n'engage à rien
- Dans aucun cas, car une estimation fixe un maximum
- Seulement si elle reste sous 25 % du montant estimé
> Vous devez justifier la hausse, et le client la paie seulement si elle vient de travaux ou de dépenses imprévisibles à la signature. Notez donc chaque surprise, avec photos et date, et avisez le client aussitôt.
EN When signing, you gave an estimate of $20,000, with no firm price. The final cost is $24,000. In which case must the client pay the increase?
+ Only if it results from work that could not be foreseen
- In every case, because an estimate commits no one
- In no case, because an estimate sets a maximum
- Only if it stays under 25% of the estimated amount
> You must justify the increase, and the client pays it only if it results from work or expenses that could not be foreseen when signing. So record every surprise, with photos and a date, and notify the client right away.

## gpc3-031 | notion | guide ch09
FR Un client veut faire excaver un terrain où personne ne connaît la quantité de roc. Quel mode de prix vous évite d'avoir à deviner cette quantité dans votre soumission?
+ Un prix unitaire par mètre cube de roc enlevé
- Un prix forfaitaire pour toute l'excavation
- Un prix forfaitaire avec 10 % de réserve
- Un prix maximum garanti pour tout le projet
> À prix unitaires, le client paie la quantité réelle et porte ce risque. Vous gardez celui du rendement. Un forfait, même avec une réserve, vous oblige à parier sur la quantité.
EN A client wants to excavate a lot where no one knows the quantity of rock. Which pricing method saves you from having to guess this quantity in your bid?
+ A unit price per cubic metre of rock removed
- A fixed price for the whole excavation
- A fixed price with a 10% reserve
- A guaranteed maximum price for the whole project
> With unit prices, the client pays for the actual quantity and bears that risk. You keep the risk of your production rate. A fixed price, even with a reserve, makes you gamble on the quantity.

## gpc3-032 | cas | guide ch09
FR Votre contrat est à coût majoré, sans plafond ni prix estimé. Les travaux demandent 20 % plus d'heures que prévu, sans faute de votre part. Qui en supporte le coût?
+ Le client, qui paie les coûts réels
- Vous, car le prix est ferme dès la signature
- Vous et le client, chacun pour la moitié
- La compagnie de cautionnement, au-delà du budget
> À coût majoré, le client paie ce que les travaux coûtent vraiment, plus la majoration convenue. Si vous aviez donné un prix estimé, il paierait seulement les hausses que vous ne pouviez pas prévoir. À forfait, ces heures seraient à votre charge.
EN Your contract is cost plus, with no ceiling and no estimated price. The work takes 20% more hours than planned, through no fault of yours. Who bears the cost?
+ The client, who pays the actual costs
- You, because the price is firm once signed
- You and the client, half each
- The surety company, beyond the budget
> With cost plus, the client pays what the work really costs, plus the agreed markup. If you had given an estimated price, they would pay only the increases you could not foresee. With a fixed price, these hours would be yours to absorb.

## gpc3-033 | notion | guide ch09
FR Une cliente accepte de payer vos coûts réels et votre majoration, mais elle exige un plafond qu'elle ne dépassera pas. Comment s'appelle ce type de contrat?
+ Un prix maximum garanti
- Un contrat à forfait
- Un contrat à prix unitaires
- Un contrat à coût majoré simple
> Avec un prix maximum garanti, vous absorbez ce qui dépasse le plafond. Les économies sont souvent partagées, si le contrat le prévoit. À coût majoré simple, il n'y a pas de plafond.
EN A client agrees to pay your actual costs and your markup, but demands a ceiling that they will not exceed. What is this type of contract called?
+ A guaranteed maximum price
- A fixed price contract
- A unit price contract
- A simple cost plus contract
> With a guaranteed maximum price, you absorb whatever goes over the ceiling. Savings are often shared, if the contract provides for it. With simple cost plus, there is no ceiling.

## gpc3-034 | notion | guide ch10
FR Un propriétaire et un entrepreneur général s'entendent sur un prix forfaitaire pour un bâtiment commercial. Quel contrat type de l'industrie est conçu pour cette situation?
+ Le CCDC 2
- Le CCDC 3
- Le CCDC 4
- L'ACC 1
> Le CCDC 2 sert au prix forfaitaire. Le CCDC 3 vise le coût majoré, le CCDC 4 les prix unitaires et l'ACC 1 le sous-contrat. Au Québec, vérifiez que vous avez la version adaptée au Code civil.
EN An owner and a general contractor agree on a fixed price for a commercial building. Which standard industry contract is designed for this situation?
+ CCDC 2
- CCDC 3
- CCDC 4
- CCA 1
> CCDC 2 is for a fixed price. CCDC 3 covers cost plus, CCDC 4 covers unit prices and CCA 1 covers the subcontract. In Québec, check that you have the version adapted to the Civil Code.

## gpc3-035 | regle | guide ch09
FR Votre entreprise est engagée au Bureau des soumissions déposées du Québec (BSDQ). Vous avez pris possession des prix d'électricité. Pouvez-vous demander un rabais de 3 % au plus bas soumissionnaire conforme?
+ Non, un prix déposé au BSDQ ne se négocie pas
- Non, sauf si le projet est privé
- Oui, si l'électricien accepte par écrit
- Oui, si le rabais est remis au client
> Le but du BSDQ est de mettre fin au marchandage après l'ouverture des prix. Une violation de ses règles peut coûter 5 % de la valeur du sous-contrat, et les règles valent aussi au privé.
EN Your company is committed to the Bureau des soumissions déposées du Québec (BSDQ). You have taken possession of the electrical bids. Can you ask the lowest compliant bidder for a 3% discount?
+ No, a price deposited with the BSDQ is not negotiated
- No, unless the project is private
- Yes, if the electrician agrees in writing
- Yes, if the discount is passed on to the client
> The purpose of the BSDQ is to end haggling after the prices are opened. Breaking its rules can cost 5% of the value of the subcontract, and the rules also apply to private projects.

## gpc3-036 | regle | guide ch09
FR Des prix sont déposés au BSDQ pour une spécialité que vos propres employés exécuteront sur ce projet. Que devez-vous faire de ces prix?
+ Ne pas les ouvrir
- Les ouvrir pour vérifier votre propre prix
- Les ouvrir, puis choisir l'option la moins chère
- Les remettre au client, qui choisira
> On n'ouvre pas les prix d'une spécialité qu'on garde pour ses employés : ce serait se servir du travail des soumissionnaires pour ajuster son propre prix. Décidez avant le dépôt qui fera ces travaux.
EN Tenders are filed with the BSDQ for a trade that your own employees will carry out on this project. What must you do with these tenders?
+ Not open them
- Open them to check your own price
- Open them, then choose the cheapest option
- Give them to the client, who will choose
> You do not open the tenders for a trade you are keeping for your own employees: that would be using the bidders' work to adjust your own price. Decide who will do this work before the tenders are filed.

## gpc3-037 | regle | guide ch09
FR Vous avez ouvert trois soumissions de plomberie conformes, toutes déposées au BSDQ avec garantie. À qui devez-vous accorder le sous-contrat?
+ Au plus bas des trois soumissionnaires conformes
- À celui des trois que vous connaissez le mieux
- À celui du milieu, pour éviter un prix trop bas
- À un quatrième plombier, s'il offre mieux par courriel
> En ouvrant les prix, vous vous engagez envers le plus bas soumissionnaire conforme. Un prix reçu en dehors du BSDQ ne peut pas servir. Si vous doutez d'un plombier, décidez avant d'ouvrir son enveloppe.
EN You have opened three compliant plumbing bids, all deposited with the BSDQ with security. To whom must you award the subcontract?
+ To the lowest of the three compliant bidders
- To the one of the three you know best
- To the middle one, to avoid a price that is too low
- To a fourth plumber, if they offer a better price by email
> By opening the prices, you commit yourself to the lowest compliant bidder. A price received outside the BSDQ cannot be used. If you have doubts about a plumber, decide before you open their envelope.

## gpc3-038 | regle | guide ch09
FR Votre entreprise est engagée au BSDQ. Vous préparez un prix pour un immeuble de bureaux privé et demandez plusieurs prix comparables pour une spécialité visée, au-dessus du seuil. Les règles du BSDQ s'appliquent-elles?
+ Oui, elles valent aussi pour les projets privés
- Oui, à condition que l'architecte le demande
- Non, elles sont réservées aux projets publics
- Non, sauf si le client est une municipalité
> Ce qui compte, c'est le lieu des travaux, le fait de demander plus d'un prix, des documents comparables et le seuil de prix. Le fait que le client soit privé n'y change rien.
EN Your company is committed to the BSDQ. You are preparing a price for a private office building and ask for several comparable prices for a covered trade, above the threshold. Do the BSDQ rules apply?
+ Yes, they also apply to private projects
- Yes, provided the architect asks for it
- No, they are reserved for public projects
- No, unless the client is a municipality
> What counts is the location of the work, asking for more than one price, comparable documents and the price threshold. The fact that the client is private changes nothing.

## gpc3-039 | regle | guide ch08
FR Votre soumission pour la rénovation d'une école publique arrive 5 minutes après l'heure limite, à cause d'un accident sur la route. Votre prix est le plus bas. Que fait l'organisme public?
+ Il la rejette, même si un accident a causé le retard
- Il l'accepte, car le retard ne vient pas de vous
- Il l'accepte, avec une pénalité par minute de retard
- Il demande l'accord des autres soumissionnaires
> Une soumission publique en retard est rejetée, sauf si le retard vient uniquement de l'organisme lui-même. Une garantie exigée qui manque mène aussi au rejet. Déposez la veille : le prix le plus bas ne sauve pas un dossier incomplet ou en retard.
EN Your bid for the renovation of a public school arrives 5 minutes after the deadline because of a road accident. Your price is the lowest. What does the public body do?
+ It rejects it, even if an accident caused the delay
- It accepts it, because the delay is not your fault
- It accepts it, with a penalty per minute of delay
- It asks the other bidders for their consent
> A late public bid is rejected, unless the delay comes only from the public body itself. A missing required security also leads to rejection. Submit the day before: the lowest price does not save a late or incomplete bid.

## gpc3-040 | regle | guide ch08
FR Vous répondez à un appel d'offres public pour un contrat de construction de 60 000 $. À quel moment votre attestation de Revenu Québec doit-elle avoir été délivrée?
+ Avant la clôture de l'appel d'offres
- Avant la première demande de paiement
- Avant la fin des travaux
- Dans les 30 jours qui suivent la signature
> L'attestation est exigée pour un contrat public de construction de 25 000 $ ou plus, et elle doit exister avant la clôture. L'obtenir après la date limite ne corrige pas votre dossier.
EN You are responding to a public call for tenders for a $60,000 construction contract. By when must your Attestation de Revenu Québec have been issued?
+ Before the call for tenders closes
- Before the first request for payment
- Before the end of the work
- Within 30 days after the signing
> The attestation is required for a public construction contract of $25,000 or more, and it must exist before closing. Getting it after the deadline does not fix your file.

## gpc3-041 | cas | guide ch09
FR Un concurrent vous propose de déposer un prix volontairement trop haut sur un projet privé. En échange, il vous laissera gagner le prochain. Que faites-vous?
+ Vous refusez, car c'est un crime, même au privé
- Vous acceptez, car la loi vise les contrats publics
- Vous acceptez, à condition de ne rien mettre par écrit
- Vous acceptez, si votre prix reste réaliste
> Déposer une fausse offre ou se partager les contrats est un crime, même au privé et même verbalement. La peine peut aller jusqu'à la prison, et une condamnation met en péril la licence RBQ.
EN A competitor suggests that you submit a price that is too high on purpose for a private project. In exchange, they will let you win the next one. What do you do?
+ You refuse, because it is a crime, even on private projects
- You accept, because the law covers public contracts
- You accept, provided nothing is put in writing
- You accept, if your price stays realistic
> Submitting a fake bid or sharing contracts is a crime, even on private projects and even verbally. The penalty can go as far as prison, and a conviction puts the RBQ licence at risk.

## gpc3-042 | cas | RBQ sous-categories ; B-1.1 46 ; CNB 1.3.3.2
FR Votre licence comprend seulement la sous-catégorie « Entrepreneur en petits bâtiments ». On vous invite à soumissionner comme entrepreneur général pour une école neuve d'un étage. Que faites-vous?
+ Vous obtenez d'abord la sous-catégorie « Bâtiments de tout genre »
- Vous soumissionnez, car l'école a moins de 3 étages
- Vous soumissionnez, puis vous changez votre licence après la signature
- Vous soumissionnez avec le numéro de licence d'un collègue
> La sous-catégorie des petits bâtiments suit la partie 9 du Code, qui exclut les écoles : ce sont des établissements de réunion, peu importe leur taille. Il faut la bonne licence dès la soumission.
EN Your licence includes only the subclass “Contractor - small buildings.” You are invited to bid as general contractor on a new one-storey school. What do you do?
+ You first obtain the subclass “Contractor - all buildings”
- You bid, because the school has fewer than 3 storeys
- You bid, then change your licence after signing
- You bid using a colleague's licence number
> The small buildings subclass follows Part 9 of the Code, which excludes schools: they are assembly occupancies, whatever their size. You need the right licence from the time you bid.

## gpc3-043 | notion | notion
FR Un client signe un seul contrat avec une entreprise, qui fournit à la fois les plans et les travaux. Comment s'appelle ce mode de réalisation?
+ La conception-construction
- La gérance de construction
- L'entreprise générale à forfait
- La régie intéressée
> En conception-construction, une seule entreprise répond des plans et des travaux. Une assurance contre les erreurs de conception devient alors utile. En mode traditionnel, le client engage ses professionnels, puis lance l'appel d'offres.
EN A client signs a single contract with one company, which provides both the plans and the work. What is this project delivery method called?
+ Design-build
- Construction management
- General contracting at a fixed price
- Cost plus with a fee
> In design-build, a single company is responsible for both the plans and the work. Insurance against design errors then becomes useful. In the traditional method, the client hires the professionals, then calls for tenders.

## gpc3-044 | notion | guide ch09
FR Lequel de ces coûts fait partie des frais généraux de l'entreprise, à répartir sur tous ses contrats?
+ Le salaire de la commis-comptable du bureau
- La location d'une grue pour lever des poutres
- Le salaire du contremaître d'un chantier
- Le permis de construction d'un projet
> Les frais généraux se paient même sans contrat : bureau, comptabilité, assurances, licence. La grue, le contremaître et le permis existent à cause d'un projet précis : on les met dans le prix de ce projet.
EN Which of these costs is part of the company's overhead, to be spread over all its contracts?
+ The salary of the office bookkeeper
- The rental of a crane to lift beams
- The salary of the foreperson on a job site
- The building permit for a project
> Overhead is paid even without a contract: office, accounting, insurance, licence. The crane, the foreperson and the permit exist because of a specific project: they go into the price of that project.

## gpc3-045 | notion | notion
FR Lequel de ces coûts classez-vous dans les frais de chantier d'un projet, aussi appelés conditions générales?
+ La roulotte et les toilettes temporaires
- Le loyer et l'électricité du siège social
- Le béton et l'armature des fondations
- La publicité et le site Web de l'entreprise
> Les frais de chantier servent à tout le projet sans entrer dans l'ouvrage : roulotte, clôture, chauffage temporaire. Le béton est un coût de matériaux. Le loyer et la publicité sont des frais généraux de l'entreprise.
EN Which of these costs do you classify as site costs for a project, also called general conditions?
+ The site trailer and temporary toilets
- The rent and electricity of the head office
- The concrete and rebar for the foundation
- The company's advertising and website
> Site costs serve the whole project without becoming part of the work: trailer, fence, temporary heating. Concrete is a material cost. Rent and advertising are company overhead.

## gpc3-046 | notion | notion
FR Une cliente n'a qu'un croquis et une superficie approximative. Elle veut savoir si son budget est réaliste avant de payer des plans. Que lui préparez-vous?
+ Une estimation préliminaire, au pied carré
- Une estimation détaillée, avec métré complet
- Une soumission à forfait, valide 30 jours
- Un décompte final, selon les coûts réels
> Avec si peu d'information, seul un ordre de grandeur est honnête. Dites par écrit que ce n'est pas un prix ferme. Le métré détaillé et le forfait demandent des plans et un devis complets.
EN A client has only a sketch and an approximate floor area. They want to know if their budget is realistic before paying for plans. What do you prepare for them?
+ A preliminary estimate, per square foot
- A detailed estimate, with a full takeoff
- A fixed price bid, valid for 30 days
- A final account, based on actual costs
> With so little information, only an order of magnitude is honest. State in writing that it is not a firm price. A detailed takeoff and a fixed price require complete drawings and specifications.

## gpc3-047 | notion | guide ch09
FR À quoi sert le montant ajouté pour les imprévus dans un prix à forfait?
+ À couvrir ce qui ne se chiffre pas d'avance
- À payer les changements demandés par le client
- À payer le loyer et les salaires du bureau
- À augmenter le profit sans que le client le voie
> Les imprévus couvrent les petites surprises normales du métier. Un changement demandé par le client se paie par un avenant. Le loyer et les salaires du bureau sont des frais généraux.
EN What is the contingency amount in a fixed price for?
+ To cover what cannot be priced in advance
- To pay for changes requested by the client
- To pay the rent and office salaries
- To increase the profit without the client seeing it
> Contingency covers the small surprises that are normal in the trade. A change requested by the client is paid through a change order. Rent and office salaries are overhead.

## gpc3-048 | cas | guide ch09
FR Dans une maison de 1955, vous soupçonnez de l'amiante au-dessus d'un plafond qu'on vous interdit d'ouvrir avant la signature. Comment traitez-vous ce risque dans votre soumission à forfait?
+ Vous l'excluez par écrit, avec un prix fixé d'avance s'il se présente
- Vous l'incluez dans les imprévus sans en parler au client
- Vous n'écrivez rien et en discuterez si vous en trouvez
- Vous l'incluez au prix fort, sans dire pourquoi le total est élevé
> Un risque précis et coûteux se nomme : exclusion claire, et prix unitaire ou taux horaire convenu d'avance. Se taire mène à un litige, et gonfler le prix sans explication fait perdre le contrat.
EN In a 1955 house, you suspect asbestos above a ceiling that you are not allowed to open before signing. How do you handle this risk in your fixed price bid?
+ You exclude it in writing, with a price set in advance if it turns up
- You include it in the contingency without telling the client
- You write nothing and will discuss it if you find any
- You include it at full cost, without saying why the total is high
> A specific and costly risk must be named: a clear exclusion, and a unit price or hourly rate agreed in advance. Saying nothing leads to a dispute, and inflating the price without explanation loses the contract.

## gpc3-049 | cas | guide ch09
FR Hors BSDQ, trois sous-traitants vous donnent 41 000 $, 39 500 $ et 27 000 $ pour les mêmes travaux. Vous déposez votre prix demain. Que faites-vous du prix de 27 000 $?
+ Vous appelez ce sous-traitant pour vérifier ce qu'il inclut
- Vous l'utilisez tel quel, car l'erreur serait la sienne
- Vous le remplacez vous-même par 39 000 $ sans l'appeler
- Vous l'utilisez et gardez l'écart comme profit supplémentaire
> Un prix aussi bas cache souvent un oubli. Si le sous-traitant abandonne ou réclame des extras en cours de route, c'est vous qui devrez finir au prix promis au client.
EN Outside the BSDQ, three subcontractors give you $41,000, $39,500 and $27,000 for the same work. You submit your price tomorrow. What do you do with the $27,000 price?
+ You call this subcontractor to check what it includes
- You use it as is, because the error would be theirs
- You replace it yourself with $39,000 without calling
- You use it and keep the difference as extra profit
> A price that low often hides an oversight. If the subcontractor walks away or claims extras along the way, you are the one who must finish at the price promised to the client.

## gpc3-050 | cas | guide ch09
FR Votre fournisseur de fermes de toit garantit son prix 15 jours. Le client demande une soumission valide 60 jours. Que faites-vous avant de vous engager pour 60 jours?
+ Vous obtenez du fournisseur un prix garanti 60 jours
- Vous vous engagez, car les prix bougent peu en 60 jours
- Vous vous engagez, et le fournisseur absorbera la hausse
- Vous laissez la durée en blanc et en parlerez plus tard
> Votre prix ne doit jamais tenir plus longtemps que ceux de vos fournisseurs et sous-traitants. Si le fournisseur refuse, donnez un délai plus court ou prévoyez une clause d'ajustement.
EN Your roof truss supplier guarantees their price for 15 days. The client asks for a bid valid for 60 days. What do you do before committing for 60 days?
+ You get a price guaranteed for 60 days from the supplier
- You commit, because prices move little in 60 days
- You commit, and the supplier will absorb the increase
- You leave the period blank and will discuss it later
> Your price must never hold longer than those of your suppliers and subcontractors. If the supplier refuses, give a shorter period or include an adjustment clause.

## gpc3-051 | notion | guide ch09
FR Pour laquelle de ces poses prévoyez-vous en général le plus fort pourcentage de pertes?
+ De la céramique posée en diagonale
- De la céramique posée droite
- Du béton coulé dans un coffrage
- Du gypse posé sur des murs droits
> Une pose en diagonale oblige à couper chaque carreau de bordure : prévoyez environ 15 %. La pose droite et le gypse demandent environ 10 %, et le béton, environ 5 %.
EN For which of these installations do you generally allow the highest percentage of waste?
+ Ceramic tile laid diagonally
- Ceramic tile laid straight
- Concrete poured into formwork
- Drywall installed on straight walls
> Laying tile diagonally means cutting every edge tile: allow about 15%. Straight tile and drywall need about 10%, and concrete about 5%.

## gpc3-052 | notion | guide ch07
FR Un appel d'offres exige un cautionnement de soumission. Que garantit ce document au client?
+ Que vous signerez le contrat si votre offre est retenue
- Que vous terminerez les travaux au prix convenu
- Que vos sous-traitants et fournisseurs seront payés
- Que l'ouvrage restera sans défaut pendant un an
> Si vous refusez de signer, la caution paie le client selon les conditions prévues. Terminer les travaux et payer les sous-traitants relèvent de deux autres cautionnements, remis après l'adjudication.
EN A call for tenders requires a bid bond. What does this document guarantee to the client?
+ That you will sign the contract if your bid is selected
- That you will complete the work at the agreed price
- That your subcontractors and suppliers will be paid
- That the work will remain free of defects for one year
> If you refuse to sign, the surety pays the client under the conditions provided. Completing the work and paying the subcontractors fall under two other bonds, provided after the contract is awarded.

## gpc3-053 | notion | guide ch07
FR Un client exige un cautionnement pour le paiement de la main-d'œuvre et des matériaux. Qui peut se faire payer grâce à ce document si l'entrepreneur général ne paie pas?
+ Les sous-traitants et les fournisseurs du projet
- L'entrepreneur général, si le client est insolvable
- Les voisins qui ont subi des dommages
- L'acheteur, pour les défauts découverts après la livraison
> Ce cautionnement protège ceux qui ont fourni du travail ou des matériaux sans être payés. Il évite aussi au client des hypothèques légales. Les dommages aux voisins relèvent de l'assurance responsabilité.
EN A client requires a labour and material payment bond. Who can be paid thanks to this document if the general contractor does not pay?
+ The subcontractors and suppliers of the project
- The general contractor, if the client is insolvent
- The neighbours who suffered damage
- The buyer, for defects discovered after delivery
> This bond protects those who supplied labour or materials without being paid. It also spares the client from legal hypothecs. Damage to neighbours falls under liability insurance.

## gpc3-054 | regle | CCQ-1991 2356 ; guide ch07
FR Vous n'avez pas terminé un contrat. La compagnie de cautionnement, engagée à votre demande, a versé 40 000 $ au client. Que se passe-t-il ensuite?
+ Elle vous réclame la somme, plus les intérêts et les frais
- Elle absorbe la perte, comme le ferait un assureur
- Elle se fait rembourser par le client à la fin des travaux
- Elle se fait rembourser par la RBQ, à même votre licence
> Un cautionnement ressemble plus à un prêt qu'à une assurance : la caution qui a payé peut se retourner contre vous. Les propriétaires de l'entreprise ont souvent engagé leurs biens personnels envers elle.
EN You did not complete a contract. The surety company, which bound itself at your request, paid $40,000 to the client. What happens next?
+ It claims the sum from you, plus interest and costs
- It absorbs the loss, as an insurer would
- It is reimbursed by the client at the end of the work
- It is reimbursed by the RBQ, out of your licence
> A bond is more like a loan than insurance: a surety that has paid can turn to you. The owners of the business have often pledged their personal assets to it.

## gpc3-055 | notion | notion
FR Dans un métré, en quelle unité mesure-t-on d'habitude le coffrage d'un mur de béton?
+ En mètres carrés de surface touchée par le béton
- En mètres cubes de béton coulé dans le mur
- En kilogrammes d'acier posé dans le mur
- En mètres de longueur, sans égard à la hauteur
> Le coffrage se paie à la surface, et un mur a deux faces : un mur de 10 m sur 2,4 m demande 48 m² de coffrage. Le béton se mesure en volume et l'acier en masse.
EN In a takeoff, in which unit is the formwork of a concrete wall usually measured?
+ In square metres of surface touched by the concrete
- In cubic metres of concrete poured into the wall
- In kilograms of steel placed in the wall
- In metres of length, regardless of the height
> Formwork is paid by area, and a wall has two faces: a wall of 10 m by 2.4 m needs 48 m² of formwork. Concrete is measured by volume and steel by mass.

## gpc3-056 | cas | guide ch11
FR Vous soumissionnez en septembre pour des fondations qui seront coulées en janvier. Quel coût devez-vous ajouter, par rapport au même travail fait en juillet?
+ L'abri, le chauffage et la protection du béton
- Les plans de structure et le rapport de sol
- Le permis de construction et l'arpentage
- L'imperméabilisation et le drain de fondation
> Le froid s'estime dans la soumission, pas en février. Les plans, le permis, l'arpentage et le drain coûtent la même chose en été. Ajoutez aussi le déneigement et une baisse de rendement.
EN You are bidding in September for a foundation that will be poured in January. Which cost must you add, compared with the same work done in July?
+ The shelter, heating and protection of the concrete
- The structural drawings and the soil report
- The building permit and the land survey
- The waterproofing and the foundation drain
> Cold weather is priced in the bid, not in February. The drawings, permit, survey and drain cost the same in summer. Also add snow removal and a drop in productivity.

## gpc3-057 | cas | guide ch09
FR Vous soumissionnez en février pour des travaux de mai à juillet. La convention collective prévoit une hausse des salaires à la fin d'avril. Sur quel taux horaire basez-vous votre prix?
+ Le taux en vigueur pendant les travaux
- Le taux en vigueur le jour de la soumission
- La moyenne des taux de février et de juillet
- Le taux de l'an dernier, plus les imprévus
> Vous paierez vos travailleurs au nouveau taux, alors c'est lui qui compte. Une hausse connue d'avance n'est pas un imprévu. Notez la date de la prochaine hausse dans votre modèle de prix.
EN You are bidding in February for work from May to July. The collective agreement provides for a wage increase at the end of April. On which hourly rate do you base your price?
+ The rate in force during the work
- The rate in force on the day of the bid
- The average of the February and July rates
- Last year's rate, plus contingency
> You will pay your workers at the new rate, so that is the one that counts. An increase known in advance is not a contingency. Write the date of the next increase in your pricing template.

## gpc3-058 | notion | guide ch09
FR Depuis un an, vous gagnez 9 soumissions sur 10. Qu'est-ce que ce résultat signale le plus souvent?
+ Vos prix sont probablement trop bas
- Vos prix sont probablement trop élevés
- Vous soumissionnez sur trop de projets différents
- Vos soumissions manquent de détails
> Gagner presque tout veut souvent dire que vous laissez de l'argent sur la table. Augmentez vos prix un peu à la fois. En gagner une sur dix signale plutôt un mauvais tri ou un prix mal expliqué.
EN For the past year, you have won 9 bids out of 10. What does this result most often mean?
+ Your prices are probably too low
- Your prices are probably too high
- You are bidding on too many different projects
- Your bids lack detail
> Winning almost everything often means you are leaving money on the table. Raise your prices a little at a time. Winning one in ten points instead to poor project selection or a badly explained price.

## gpc3-059 | notion | notion
FR Le client paie un prix global à forfait. Pourquoi ventiler quand même votre estimation par section du devis, pour votre usage interne?
+ Pour comparer les prix reçus et suivre les coûts ensuite
- Pour transformer le forfait en contrat à prix unitaires
- Pour permettre au client de retirer une section à sa guise
- Pour éviter d'écrire les exclusions dans la soumission
> Une estimation ventilée montre un poste oublié ou anormal avant le dépôt. Elle devient ensuite votre budget de chantier, poste par poste. Le contrat avec le client reste un forfait.
EN The client pays a single fixed price. Why still break down your estimate by section of the specifications, for your own use?
+ To compare the prices received and track the costs later
- To turn the fixed price into a unit price contract
- To let the client remove a section whenever they like
- To avoid writing the exclusions in the bid
> A detailed breakdown reveals a missing or abnormal item before you submit. It then becomes your job site budget, item by item. The contract with the client remains a fixed price.

## gpc3-060 | cas | guide ch09
FR Vos deux équipes sont occupées jusqu'en juin. Un appel d'offres impose un début en avril, avec une pénalité par jour de retard. Que faites-vous?
+ Vous renoncez, à moins que la date ne soit d'abord changée
- Vous soumissionnez et réglerez l'horaire après la signature
- Vous soumissionnez très bas pour obtenir plus de temps
- Vous soumissionnez sans parler de vos autres chantiers
> La capacité de l'équipe se vérifie avant de calculer un prix. Un contrat gagné sans main-d'œuvre disponible se paie en pénalités et en heures supplémentaires. Demandez par écrit si la date peut bouger.
EN Your two crews are busy until June. A call for tenders requires a start in April, with a penalty for each day of delay. What do you do?
+ You decline, unless the date is changed first
- You bid and will sort out the schedule after signing
- You bid very low to get more time
- You bid without mentioning your other jobs
> Crew capacity is checked before working out a price. A contract won without available labour is paid for in penalties and overtime. Ask in writing whether the date can move.
