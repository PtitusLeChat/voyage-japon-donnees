# -*- coding: utf-8 -*-
"""Lot « Pinterest & guides » (29/11/2026) : nouvelles villes, envies, guides de visite, journées à thème,
fiches et liste « Souvenirs & achats ». Informations réécrites et vérifiées ; aucune image ni texte repris des épingles."""

# ---------------------------------------------------------------------------
# Nouvelles villes (même format que V)
# ---------------------------------------------------------------------------
NV = [
("kinosaki","Kinosaki Onsen","城崎温泉","Hyogo",35.6261,134.8114,19,True,"",0,"Village thermal au bord d'un canal : on passe de bain en bain en yukata."),
("arima","Arima Onsen","有馬温泉","Hyogo",34.7967,135.2475,9,False,"osaka,kyoto",1.0,"Un des plus anciens onsen du Japon, dans les montagnes derrière Kobe."),
("okunoshima","Okunoshima","大久野島","Hiroshima",34.3086,132.9917,5,False,"hiroshima",1.5,"Petite île peuplée de centaines de lapins en liberté."),
("nakasendo","Magome et Tsumago","馬籠・妻籠","Kiso",35.5262,137.5664,41,False,"nagoya",1.75,"Anciens relais de poste de la route Nakasendo, reliés par un sentier en forêt."),
("omiya","Omiya (Saitama)","大宮","Saitama",35.9064,139.6238,59,False,"tokyo",0.5,"Musée du chemin de fer, village du bonsaï et grand sanctuaire Hikawa."),
]
PHOTOS_NV = {"kinosaki":"Kinosaki Onsen","arima":"Arima Onsen","okunoshima":"Ōkunoshima","nakasendo":"Tsumago-juku","omiya":"Hikawa-jinja (Saitama)"}
CLIMAT_NV = {"kinosaki":[26.0,18.3,79,12],"arima":[25.5,18.0,76,12],"okunoshima":[27.0,19.8,75,11],"nakasendo":[25.2,15.6,79,14],"omiya":[27.0,18.8,76,12]}
ESCALATORS_NV = {"kinosaki":"droite","arima":"droite","okunoshima":"gauche","nakasendo":"gauche","omiya":"gauche"}
GARES_NV = {
 "kinosaki":["Gare JR de Kinosaki-Onsen (城崎温泉駅)","Tampon à la gare, puis un tampon dans chacun des 7 bains publics (carte de tampons gratuite à demander)."],
 "arima":["Gare d'Arima-Onsen (有馬温泉駅, Kobe Dentetsu)","Tampon à la gare et à l'office de tourisme d'Arima, près des bains Kin no yu."],
 "okunoshima":["Gare JR de Tadanoumi (忠海駅) et port de Tadanoumi","Tampon à la gare de Tadanoumi et au centre d'accueil de l'île (Kyukamura Okunoshima)."],
 "nakasendo":["Gares JR de Nakatsugawa (中津川駅) et de Nagiso (南木曽駅)","Tampons aux offices de tourisme de Magome et de Tsumago : on peut faire tamponner un certificat de randonnée."],
 "omiya":["Gare JR d'Omiya (大宮駅)","Tampon à la gare d'Omiya et au musée du chemin de fer (plusieurs tampons de trains à collectionner)."],
}
ACCES_NV = {
 "kinosaki":"Limited Express Kinosaki depuis Kyoto (~2 h 25) ou Konotori depuis Osaka (~2 h 45), couverts par le JR Pass.",
 "arima":"Bus direct depuis Osaka (Umeda, ~1 h) ou train Kobe Dentetsu depuis Kobe (~40 min).",
 "okunoshima":"JR jusqu'à Tadanoumi (~1 h 30 depuis Hiroshima, changement à Mihara), puis ferry (~15 min).",
 "nakasendo":"JR Chuo Line depuis Nagoya jusqu'à Nakatsugawa (~1 h 15), puis bus pour Magome (~25 min) ; retour depuis Tsumago par bus jusqu'à Nagiso.",
 "omiya":"JR Utsunomiya / Takasaki ou Shonan-Shinjuku depuis Tokyo, Ueno ou Shinjuku (~30 min). Kawagoe est à 20 min.",
}

# ---------------------------------------------------------------------------
# Nouvelles envies (même format que A) : id, ville, titre, description, categorie, duree, enfant, interieur, lat, lon, reservation, tampon, conseil
# ---------------------------------------------------------------------------
NA = [
# Kyoto
("kyoto-ryoanji","kyoto","Ryoan-ji, le jardin de pierres","Jardin zen de 15 pierres qu'on ne voit jamais toutes à la fois.","TEMPLE",1,True,False,35.0345,135.7183,False,True,"À combiner avec Kinkaku-ji (20 min à pied)."),
("kyoto-yasaka","kyoto","Sanctuaire Yasaka","Grand sanctuaire vermillon au bout de Gion, lanternes allumées le soir.","TEMPLE",0.75,True,False,35.0037,135.7786,False,True,""),
("kyoto-sanjusangendo","kyoto","Sanjusangen-do","1 001 statues dorées de la déesse Kannon alignées dans un hall de 120 m.","TEMPLE",1,True,True,34.9879,135.7718,False,True,"Chaussures à enlever ; photos interdites à l'intérieur."),
("kyoto-pontocho","kyoto","Ruelle de Pontocho","Étroite ruelle de restaurants le long de la Kamogawa.","QUARTIER",1.5,True,False,35.0048,135.7709,False,False,"En juin, terrasses sur pilotis au-dessus de la rivière (kawayuka) : réserver pour dîner."),
("kyoto-palais","kyoto","Palais impérial de Kyoto","Ancienne résidence des empereurs, au milieu d'un immense parc.","MONUMENT",1.5,True,False,35.0254,135.7621,False,False,"Entrée libre ; fermé le lundi (vérifier)."),
("kyoto-toji","kyoto","To-ji et sa pagode","La plus haute pagode en bois du Japon (55 m), près de la gare.","TEMPLE",1,True,False,34.9805,135.7477,False,True,""),
("kyoto-tower","kyoto","Kyoto Tower","Tour face à la gare, vue sur toute la ville et ses montagnes.","VUE",0.75,True,True,34.9875,135.7593,False,False,"Pratique un jour d'arrivée ou de départ."),
("kyoto-heian","kyoto","Sanctuaire Heian","Grand torii orange et jardins avec pont couvert et étang.","TEMPLE",1,True,False,35.0160,135.7824,False,True,""),
("kyoto-poterie","kyoto","Atelier de poterie","Façonner son bol en céramique de Kyoto (envoi après cuisson).","EXPERIENCE",1.5,True,True,34.9960,135.7810,True,False,"Réserver ; l'objet cuit est expédié quelques semaines plus tard."),
("kyoto-velo","kyoto","Vélo le long de la Kamogawa","Balade à vélo sur les berges de la rivière, du centre vers le nord.","EXPERIENCE",2,True,False,35.0280,135.7720,False,False,"Location à la journée près de la gare ou des hôtels."),
# Kyoto hors des foules
("kyoto-otagi","kyoto","Otagi Nenbutsu-ji","1 200 petites statues rieuses couvertes de mousse, au fond d'Arashiyama.","TEMPLE",1,True,False,35.0278,135.6640,False,True,"Bus depuis Arashiyama ; à combiner avec Adashino."),
("kyoto-adashino","kyoto","Adashino Nenbutsu-ji","Champ de 8 000 statues de pierre et petit sentier de bambous.","TEMPLE",0.75,True,False,35.0262,135.6693,False,True,"Calme, avec sa propre petite bambouseraie."),
("kyoto-kamigamo","kyoto","Sanctuaire Kamigamo","Un des plus anciens sanctuaires de Kyoto, cônes de sable sacrés et ruisseau.","TEMPLE",1,True,False,35.0601,135.7525,False,True,""),
("kyoto-shorenin","kyoto","Shoren-in","Temple paisible aux jardins de mousse, près de Gion mais presque sans foule.","TEMPLE",1,False,False,35.0080,135.7830,False,True,"On s'assoit sur le plancher face au jardin, thé possible."),
("kyoto-ohara","kyoto","Ohara et le Sanzen-in","Village de montagne : jardin de mousse et petites statues souriantes.","TEMPLE",4,True,False,35.1197,135.8343,False,True,"Bus Kyoto Bus depuis la gare de Kyoto (~1 h) ; plus frais qu'en ville."),
("kyoto-murinan","kyoto","Jardin Murin-an","Petit jardin avec ruisseau et vue empruntée sur les collines, près du sanctuaire Heian.","NATURE",0.75,False,False,35.0110,135.7885,False,False,""),
("kyoto-ninnaji","kyoto","Ninna-ji","Ancien temple impérial : grande porte, pagode et palais aux jardins.","TEMPLE",1,True,False,35.0310,135.7135,False,True,"À 10 min à pied de Ryoan-ji."),
("kyoto-kurama-kibune","kyoto","Kurama et Kibune","Randonnée en forêt entre deux villages de montagne, et repas au-dessus de la rivière.","NATURE",5,True,False,35.1210,135.7630,False,True,"Train Eizan depuis Demachiyanagi (~30 min). En juin : kawadoko, repas sur des plateformes au-dessus de la rivière (à réserver)."),
("kyoto-kenninji","kyoto","Kennin-ji","Le plus ancien temple zen de Kyoto, deux dragons géants peints au plafond.","TEMPLE",1,True,True,35.0005,135.7735,False,True,"Au cœur de Gion, souvent calme."),
("kyoto-daigoji","kyoto","Daigo-ji","Immense temple dans la montagne : pagode du Xe siècle et jardins.","TEMPLE",2,True,False,34.9511,135.8197,False,True,"Métro Tozai jusqu'à Daigo."),
("kyoto-yoshimine","kyoto","Yoshimine-dera","Temple accroché à la montagne avec une vue large sur Kyoto.","TEMPLE",1.5,False,False,34.9390,135.6505,False,True,"Bus puis montée : prévoir de bonnes chaussures."),
# Nara
("nara-kofukuji","nara","Kofuku-ji","Pagode à cinq étages et trésors bouddhiques au cœur du parc.","TEMPLE",1,True,False,34.6830,135.8318,False,True,""),
("nara-naramachi","nara","Naramachi","Vieux quartier marchand : maisons en bois, cafés et boutiques.","QUARTIER",1.5,True,False,34.6770,135.8290,False,False,""),
("nara-isuien","nara","Jardin Isui-en","Jardin paysager qui « emprunte » la vue sur les toits du Todai-ji.","NATURE",1,False,False,34.6862,135.8370,False,False,""),
# Osaka
("osaka-tempozan","osaka","Grande roue de Tempozan","Une des plus grandes roues du Japon, à côté de l'aquarium.","ATTRACTION",0.5,True,False,34.6567,135.4327,False,False,"Nacelles au sol transparent ; parfait après le Kaiyukan."),
("osaka-habitat","osaka","Musée de l'habitat et de la vie d'Osaka","Rue d'Osaka à l'époque d'Edo reconstituée, location de kimono.","MUSEE",1.5,True,True,34.7105,135.5112,False,False,"Kimono : arriver tôt, nombre limité."),
("osaka-shitennoji","osaka","Shitenno-ji","Un des plus anciens temples du Japon, fondé au VIe siècle.","TEMPLE",1,True,False,34.6536,135.5164,False,True,""),
("osaka-tenjinbashi","osaka","Tenjinbashisuji","La plus longue galerie commerçante couverte du Japon (2,6 km).","SHOPPING",1.5,True,True,34.7000,135.5114,False,False,""),
("osaka-shinsaibashi","osaka","Shinsaibashi-suji","Grande galerie commerçante couverte qui mène à Dotonbori.","SHOPPING",1.5,True,True,34.6738,135.5014,False,False,""),
("osaka-amerikamura","osaka","Amerikamura","Quartier jeune et coloré : friperies, street art, glaces.","QUARTIER",1,True,False,34.6720,135.4980,False,False,""),
("osaka-denden","osaka","Den Den Town","La rue des jeux vidéo, figurines et électronique d'Osaka.","SHOPPING",1.5,True,True,34.6590,135.5060,False,False,""),
("osaka-abeno","osaka","Abeno Harukas 300","Observatoire au sommet d'un des plus hauts gratte-ciel du Japon.","VUE",1,True,True,34.6458,135.5139,False,False,"À combiner avec Shinsekai et Shitenno-ji."),
("osaka-histoire","osaka","Musée d'histoire d'Osaka","Palais antique reconstitué et vue plongeante sur le château.","MUSEE",1.5,True,True,34.6823,135.5199,False,False,"Juste en face du château."),
("arima-onsen","arima","Bains d'Arima Onsen","Eaux dorées (Kin no yu) et argentées (Gin no yu), ruelles en pente.","EXPERIENCE",3,True,True,34.7967,135.2475,False,False,"Bains publics simples à la journée ; tatouages souvent refusés."),
# Hiroshima et alentours
("hiroshima-shukkeien","hiroshima","Jardin Shukkei-en","Jardin de promenade autour d'un étang, ponts et maisons de thé.","NATURE",1,True,False,34.4004,132.4675,False,False,""),
("hiroshima-mitaki","hiroshima","Temple Mitaki-dera","Temple dans la forêt, cascades et pagode, loin de la foule.","TEMPLE",1.5,True,False,34.4120,132.4280,False,True,"Escaliers en forêt : bonnes chaussures."),
("hiroshima-pokemon","hiroshima","Pokémon Center Hiroshima","Boutique Pokémon avec objets propres à Hiroshima.","SHOPPING",0.5,True,True,34.3950,132.4580,False,False,""),
("miyajima-momiji","miyajima","Momiji manju sur la rue Omotesando","Gâteaux en forme de feuille d'érable, fourrés aux haricots ou à la crème.","GASTRONOMIE",0.5,True,False,34.2985,132.3215,False,False,"Certaines boutiques montrent la fabrication."),
("okunoshima-lapins","okunoshima","L'île aux lapins","Des centaines de lapins en liberté qui viennent à votre rencontre.","NATURE",3,True,False,34.3086,132.9917,False,False,"Apporter des légumes ou granulés pour lapins (pas de pain) ; ne pas les porter."),
# Mont Fuji
("kawaguchiko-oshino","kawaguchiko","Oshino Hakkai","Huit étangs d'eau de source limpide dans un village au pied du Fuji.","NATURE",1.5,True,False,35.4600,138.8330,False,False,"Très fréquenté en journée : venir tôt."),
("kawaguchiko-panoramique","kawaguchiko","Téléphérique panoramique Kachi Kachi","Montée de 3 minutes jusqu'à un belvédère face au Fuji et au lac.","VUE",1,True,False,35.5000,138.7710,False,False,""),
("kawaguchiko-yamanaka","kawaguchiko","Lac Yamanaka","Le plus grand des Cinq Lacs : bateau-cygne, balades et vue sur le Fuji.","NATURE",2,True,False,35.4167,138.8700,False,False,""),
("kawaguchiko-onsen","kawaguchiko","Onsen avec vue sur le Fuji","Bain chaud en plein air face au mont Fuji, au bord du lac.","EXPERIENCE",2,True,True,35.5100,138.7680,False,False,"Choisir un bain « day use » ou un ryokan avec bain privatif."),
("kawaguchiko-kitaguchi","kawaguchiko","Sanctuaire Kitaguchi Hongu Fuji Sengen","Allée de cèdres géants et grand torii, point de départ historique de l'ascension.","TEMPLE",1,True,False,35.4747,138.7983,False,True,""),
# Tokyo
("tokyo-mairie","tokyo","Observatoire gratuit de la mairie","Vue à 202 m sur Tokyo (et le Fuji par temps clair), entrée libre.","VUE",1,True,True,35.6896,139.6922,False,False,"Gratuit ; vérifier quel observatoire est ouvert ce jour-là."),
("tokyo-jardins-est","tokyo","Jardins Est du palais impérial","Jardins ouverts au public sur l'ancienne enceinte du château d'Edo.","NATURE",1.5,True,False,35.6852,139.7528,False,False,"Entrée libre ; fermés le lundi et le vendredi (vérifier)."),
("tokyo-yanaka","tokyo","Yanaka","Le Tokyo d'autrefois : ruelles, petits temples, chats et rue Ginza.","QUARTIER",2,True,False,35.7266,139.7660,False,False,""),
("tokyo-ameyoko","tokyo","Ameyoko","Marché animé sous la voie ferrée d'Ueno : fruits, snacks, bonnes affaires.","SHOPPING",1,True,False,35.7101,139.7745,False,False,""),
("tokyo-kappabashi","tokyo","Kappabashi, la rue de la cuisine","Couteaux, vaisselle et faux plats en plastique plus vrais que nature.","SHOPPING",1,True,True,35.7130,139.7880,False,False,"Fermé en partie le dimanche."),
("tokyo-hanayashiki","tokyo","Hanayashiki","Le plus vieux parc d'attractions du Japon, petit et rétro.","ATTRACTION",2,True,False,35.7155,139.7946,False,False,"Plutôt pour les enfants jusqu'à 12 ans."),
("tokyo-imado","tokyo","Sanctuaire Imado","Sanctuaire des chats porte-bonheur (maneki-neko).","TEMPLE",0.5,True,False,35.7187,139.8030,False,True,""),
("tokyo-croisiere","tokyo","Croisière sur la Sumida","Bateau-bus d'Asakusa vers Hamarikyu ou Odaiba.","EXPERIENCE",1,True,False,35.7105,139.7990,False,False,"Horaires et réservations sur le site des bateaux-bus de Tokyo."),
("tokyo-asakusa-terrasse","tokyo","Terrasse du centre d'information d'Asakusa","Terrasse gratuite au 8e étage, vue sur Nakamise et la Skytree.","VUE",0.5,True,False,35.7109,139.7963,False,False,"Gratuit."),
("tokyo-shimokitazawa","tokyo","Shimokitazawa","Quartier bohème : friperies, cafés, disquaires.","QUARTIER",2,True,False,35.6614,139.6680,False,False,""),
("tokyo-koenji","tokyo","Koenji","Quartier alternatif : vintage, petites galeries, izakaya.","QUARTIER",1.5,True,False,35.7056,139.6496,False,False,""),
("tokyo-kagurazaka","tokyo","Kagurazaka","Ruelles pavées, ancien quartier des geishas et petite touche française.","QUARTIER",1.5,True,False,35.7019,139.7410,False,False,""),
("tokyo-nakameguro","tokyo","Nakameguro et son canal","Canal bordé de cerisiers, boutiques et cafés.","QUARTIER",1.5,True,False,35.6440,139.6990,False,False,""),
("tokyo-omotesando","tokyo","Omotesando","Avenue arborée d'architecture moderne et de boutiques.","QUARTIER",1.5,True,False,35.6655,139.7120,False,False,"Dans le prolongement de Harajuku."),
("tokyo-roppongi","tokyo","Roppongi Hills et Tokyo City View","Observatoire sur la tour Mori, vue sur la Tokyo Tower.","VUE",1.5,True,True,35.6604,139.7292,False,False,""),
("tokyo-tower","tokyo","Tokyo Tower","La tour rouge et blanche emblématique (333 m).","VUE",1,True,True,35.6586,139.7454,False,False,""),
("tokyo-kiddyland","tokyo","Kiddy Land Harajuku","Cinq étages de jouets et de personnages (Sanrio, Snoopy, Pokémon…).","SHOPPING",1,True,True,35.6690,139.7067,False,False,""),
("tokyo-ginza","tokyo","Ginza","Grands magasins, Itoya (papeterie) et rues piétonnes le week-end.","SHOPPING",2,True,False,35.6717,139.7650,False,False,"Rue principale piétonne le samedi et le dimanche après-midi."),
# Kamakura
("kamakura-hokokuji","kamakura","Hokoku-ji et sa bambouseraie","Bosquet de 2 000 bambous et thé matcha au milieu des tiges.","TEMPLE",1,True,False,35.3196,139.5658,False,True,"Avant 10 h pour le calme."),
("kamakura-tsurugaoka","kamakura","Tsurugaoka Hachimangu","Grand sanctuaire de Kamakura, étangs aux lotus et grand escalier.","TEMPLE",1,True,False,35.3259,139.5564,False,True,""),
("kamakura-komachi","kamakura","Rue Komachi","Rue gourmande entre la gare et le sanctuaire : snacks, souvenirs.","SHOPPING",1,True,False,35.3205,139.5530,False,False,""),
("kamakura-meigetsuin","kamakura","Meigetsu-in, le temple des hortensias","Hortensias bleus par milliers en juin et fenêtre ronde célèbre.","TEMPLE",1,True,False,35.3376,139.5524,False,True,"Pic de floraison en juin : longue file, venir à l'ouverture."),
("kamakura-enoden","kamakura","Train côtier Enoden","Petit train rétro qui longe la mer jusqu'à Enoshima.","EXPERIENCE",1,True,False,35.3090,139.5300,False,False,"Passe à la journée Noriorikun pratique."),
# Nagoya et alentours
("nagoya-toyota-memorial","nagoya","Musée commémoratif Toyota","Des métiers à tisser aux robots : l'industrie dans l'ancienne usine.","MUSEE",2,True,True,35.1834,136.8780,False,False,"Démonstrations de machines : génial pour les curieux."),
("nagoya-mirai","nagoya","Mirai Tower et Oasis 21","Tour d'observation et « vaisseau » de verre sur l'eau au centre de Sakae.","VUE",1,True,False,35.1723,136.9085,False,False,"Oasis 21 est plus joli à la nuit tombée."),
("nagoya-shirotori","nagoya","Jardin Shirotori","Jardin japonais avec cascade, étang et maison de thé.","NATURE",1,True,False,35.1290,136.9020,False,False,"À côté d'Atsuta Jingu."),
("nagoya-tsuruma","nagoya","Parc Tsuruma","Grand parc avec étang aux tortues et fontaines.","NATURE",1,True,False,35.1570,136.9180,False,False,""),
("nagoya-auto","nagoya","Musée automobile Toyota","Voitures du monde entier, de 1880 à aujourd'hui, à Nagakute.","MUSEE",2,True,True,35.1830,137.0850,False,False,"À côté du parc Ghibli (même ligne Linimo)."),
("nakasendo-rando","nakasendo","Randonnée Magome – Tsumago","8 km sur l'ancienne route du Nakasendo, entre deux villages en bois.","NATURE",5,True,False,35.5262,137.5664,False,True,"Sens Magome → Tsumago plus facile (plus de descente) ; service de bagages entre les deux offices de tourisme."),
# Omiya (Saitama)
("omiya-railway","omiya","Musée du chemin de fer","Plus de 30 trains réels, simulateurs et grande maquette.","MUSEE",3,True,True,35.9214,139.6175,False,False,"Simulateurs très demandés : tirage au sort sur place le matin."),
("omiya-bonsai","omiya","Musée d'art du bonsaï","Bonsaïs centenaires et village du bonsaï voisin.","MUSEE",1,False,True,35.9300,139.6310,False,False,""),
("omiya-hikawa","omiya","Sanctuaire Hikawa d'Omiya","Grand sanctuaire au bout d'une allée de 2 km bordée d'arbres.","TEMPLE",1,True,False,35.9163,139.6300,False,True,""),
# Naoshima (compléments)
("naoshima-ando","naoshima","Musée Ando","Petite maison traditionnelle qui cache un intérieur en béton signé Tadao Ando.","MUSEE",0.75,False,True,34.4590,133.9960,False,False,"À combiner avec l'Art House Project de Honmura."),
("naoshima-jardin","naoshima","Sculptures en plein air de Benesse","Œuvres posées sur la plage et dans les jardins, face à la mer intérieure.","MUSEE",1.5,True,False,34.4440,133.9930,False,False,"Gratuit en extérieur ; bus ou vélo depuis le port."),
("naoshima-haisha","naoshima","Haisha (Art House Project)","Ancien cabinet de dentiste transformé en collage géant par Shinro Ohtake.","MUSEE",0.5,True,True,34.4605,133.9965,False,False,"Billet Art House Project (plusieurs maisons)."),
# Kinosaki
("kinosaki-bains","kinosaki","Tournée des 7 bains de Kinosaki","En yukata et geta, d'un bain public à l'autre le long du canal.","EXPERIENCE",3,True,True,35.6261,134.8114,False,True,"Pass gratuit pour les clients des ryokan ; bains séparés hommes / femmes."),
]

# Descriptions détaillées (fiche) + terme de recherche de la photo (Wikipédia)
ACCROCHES_NV = {
 "kyoto-otagi":("Plus de 1 200 statues de disciples sculptées par des visiteurs, chacune avec sa grimace, son sourire ou son instrument de musique, couvertes de mousse : on cherche sa préférée. Un des temples les plus joyeux du Japon.","Otagi Nenbutsu-ji"),
 "kyoto-adashino":("Des milliers de petites statues de pierre alignées en mémoire des défunts, puis un court chemin dans une bambouseraie presque déserte, au bout d'Arashiyama.","Adashino Nenbutsu-ji"),
 "kyoto-kamigamo":("Un sanctuaire très ancien au nord de Kyoto, avec ses deux cônes de sable blanc devant le pavillon et ses ruisseaux traversés de petits ponts.","Kamigamo-jinja"),
 "kyoto-shorenin":("Un temple lié à la famille impériale, aux salles ouvertes sur des jardins de mousse et un étang, avec des camphriers géants à l'entrée. Le calme à deux pas de Gion.","Shōren-in"),
 "kyoto-ohara":("Un village dans les montagnes au nord de Kyoto : le Sanzen-in et son jardin de mousse où dorment de petites statues de Jizo, puis d'autres temples tranquilles et des pickles du village.","Sanzen-in"),
 "kyoto-murinan":("Un jardin de villa où l'eau d'un ruisseau serpente sur la pelouse et où les collines de Higashiyama semblent faire partie du décor. Thé possible dans le pavillon.","Murin-an"),
 "kyoto-ninnaji":("Ancienne résidence d'empereurs devenus moines : grande porte de bois, pagode à cinq étages et palais aux couloirs ouverts sur des jardins de sable et d'étang.","Ninna-ji"),
 "kyoto-kurama-kibune":("Un petit train monte dans la forêt jusqu'à Kurama ; un sentier à travers les cèdres et les racines mène au temple puis redescend vers Kibune, son sanctuaire aux lanternes rouges et ses restaurants au-dessus de la rivière, bien au frais en été.","Kibune-jinja"),
 "kyoto-kenninji":("Le plus ancien temple zen de Kyoto, en plein Gion : deux dragons immenses peints au plafond du hall, des paravents célèbres et des jardins de sable apaisants.","Kennin-ji"),
 "kyoto-daigoji":("Un temple qui s'étend sur toute une montagne au sud-est de Kyoto : la plus ancienne construction de la ville, une pagode de 951, et le jardin Sanbo-in.","Daigo-ji"),
 "kyoto-yoshimine":("Un temple étagé sur les pentes de l'ouest de Kyoto, avec un pin taillé à l'horizontale long de plusieurs dizaines de mètres et une vue panoramique sur la ville.","Yoshimine-dera"),
 "naoshima-ando":("Une maison de bois centenaire de Honmura, et derrière la façade, un espace circulaire en béton éclairé par le ciel : l'architecte Tadao Ando résumé en une pièce.","Ando Museum"),
 "naoshima-jardin":("Des sculptures colorées (dont celles de Niki de Saint Phalle) posées sur le sable et dans l'herbe autour de Benesse House : un musée sans murs, au bord de l'eau.","Benesse Art Site Naoshima"),
 "naoshima-haisha":("Une ancienne maison de dentiste recouverte de tôles, d'affiches et d'objets récupérés, avec une statue de la Liberté à l'intérieur : surprenant et joyeux.","Art House Project"),
 "kyoto-ryoanji":("Quinze pierres posées sur du gravier blanc ratissé : où que l'on s'assoie, l'une d'elles reste cachée. Un jeu d'observation qui intrigue les enfants, puis un étang et un jardin de mousse.","Ryōan-ji"),
 "kyoto-yasaka":("Le sanctuaire du quartier de Gion, avec sa porte vermillon et son pavillon de danse couvert de lanternes qui s'allument au crépuscule. Il marque le départ des promenades vers Kiyomizu-dera.","Yasaka-jinja"),
 "kyoto-sanjusangendo":("Dans un hall de bois de 120 m de long, 1 001 statues dorées de Kannon alignées en rangs serrés, chacune avec un visage différent, gardées par des divinités impressionnantes.","Sanjūsangen-dō"),
 "kyoto-pontocho":("Une ruelle si étroite qu'on peut presque toucher les deux côtés, éclairée de lanternes. En juin, les restaurants installent leurs terrasses sur pilotis au-dessus de la Kamogawa : dîner au frais au bord de l'eau.","Pontochō"),
 "kyoto-palais":("Les pavillons des empereurs, leurs portes et leurs jardins, au cœur d'un parc immense où les Kyotoïtes font du vélo et pique-niquent.","Palais impérial de Kyoto"),
 "kyoto-toji":("Une pagode de cinq étages qui domine le sud de Kyoto depuis le XVIIe siècle, et des pavillons remplis de statues bouddhiques. Le 21 du mois, grand marché aux puces.","Tō-ji"),
 "kyoto-tower":("La tour blanche et rouge face à la gare : en quelques minutes on voit tout Kyoto, ses temples et les montagnes qui l'entourent.","Kyoto Tower"),
 "kyoto-heian":("Un des plus grands torii du Japon, puis un sanctuaire aux couleurs vives et, derrière, des jardins avec étang, pierres de gué et pont couvert.","Heian-jingū"),
 "kyoto-poterie":("Un atelier près de Kiyomizu-dera pour façonner son propre bol ou sa tasse au tour ou à la main. Il est cuit puis envoyé à la maison : un souvenir fait de ses mains.","Kiyomizu-yaki"),
 "kyoto-velo":("Kyoto est plate et faite pour le vélo : on remonte les berges de la Kamogawa, on traverse le delta de Demachiyanagi sur des pierres en forme de tortue et on s'arrête où l'on veut.","Kamo River"),
 "nara-kofukuji":("La pagode à cinq étages, symbole de Nara, et un musée de statues bouddhiques remarquables, dont un Ashura aux trois visages.","Kōfuku-ji"),
 "nara-naramachi":("Maisons de marchands en bois, petits musées, boutiques d'artisans et cafés : le Nara des habitants, au sud du parc, parfait après la visite des temples.","Naramachi"),
 "nara-isuien":("Un jardin qui fait entrer le paysage : collines et toit du Todai-ji semblent faire partie du décor. Calme, peu fréquenté, avec une maison de thé.","Isui-en"),
 "osaka-tempozan":("La grande roue de la baie d'Osaka : 15 minutes de tour, avec quelques nacelles au sol transparent pour les plus courageux.","Tempozan Ferris Wheel"),
 "osaka-habitat":("Au 9e étage d'un immeuble, une rue entière d'Osaka à l'époque d'Edo reconstituée grandeur nature : on entre dans les boutiques et on peut s'y promener en kimono.","Osaka Museum of Housing and Living"),
 "osaka-shitennoji":("Fondé il y a plus de 1 400 ans, ce temple a été reconstruit à l'identique : pagode, grand pavillon et cloître rouge, très calme.","Shitennō-ji"),
 "osaka-tenjinbashi":("2,6 km de boutiques, restaurants et petits commerces sous un toit continu : la vie quotidienne d'Osaka, à parcourir les jours de pluie.","Tenjinbashisuji"),
 "osaka-shinsaibashi":("La grande rue commerçante couverte d'Osaka, avec grands magasins et enseignes, qui débouche sur le pont Ebisu et les néons de Dotonbori.","Shinsaibashi"),
 "osaka-amerikamura":("Le quartier jeune d'Osaka : friperies, boutiques originales, murs peints et le petit parc triangulaire où l'on se retrouve.","Amerikamura"),
 "osaka-denden":("La rue des jeux vidéo rétro, des figurines, des mangas et de l'électronique : l'Akihabara d'Osaka, en plus décontracté.","Den Den Town"),
 "osaka-abeno":("À 300 m de haut, un observatoire vitré à 360° sur toute la plaine d'Osaka, jusqu'aux montagnes et à la mer.","Abeno Harukas"),
 "osaka-histoire":("De l'Antiquité à l'époque moderne en maquettes et reconstitutions, et depuis les étages, une vue spectaculaire sur le château.","Osaka Museum of History"),
 "arima-onsen":("Un village thermal accroché à la montagne : eau couleur rouille (Kin no yu) ou limpide (Gin no yu), ruelles en pente, sources fumantes et spécialités sucrées.","Arima Onsen"),
 "hiroshima-shukkeien":("Un jardin qui reproduit des paysages en miniature autour d'un étang, avec ponts, îlots et maisons de thé, à quelques minutes du centre.","Shukkei-en"),
 "hiroshima-mitaki":("Un temple caché dans la forêt, avec trois cascades, des statues couvertes de mousse et une pagode rouge : calme et poétique.","Mitaki-dera"),
 "hiroshima-pokemon":("La boutique Pokémon de Hiroshima, avec des peluches et objets propres à la ville.","Pokémon Center"),
 "miyajima-momiji":("La spécialité de Miyajima : de petits gâteaux en forme de feuille d'érable, fourrés aux haricots rouges, à la crème ou au chocolat, à manger tièdes (ou frits, version « age-momiji »).","Momiji manjū"),
 "okunoshima-lapins":("Une petite île de la mer intérieure où vivent des centaines de lapins sauvages, qui accourent dès qu'on sort un sachet de légumes. On en fait le tour à pied en une heure.","Ōkunoshima"),
 "kawaguchiko-oshino":("Huit étangs d'eau de fonte du Fuji, si claire qu'on voit le fond à plusieurs mètres, entourés de toits de chaume et de petits stands de spécialités.","Oshino Hakkai"),
 "kawaguchiko-panoramique":("Un téléphérique monte en 3 minutes sur le mont Tenjo : belvédère face au Fuji et au lac, et la légende du lapin et du tanuki qui a donné son nom à l'endroit.","Mount Tenjō"),
 "kawaguchiko-yamanaka":("Le plus grand et le plus haut des Cinq Lacs, avec ses bateaux en forme de cygne et ses vues dégagées sur le Fuji.","Lac Yamanaka"),
 "kawaguchiko-onsen":("Se plonger dans un bain chaud en plein air avec le mont Fuji en face : beaucoup d'hôtels du lac Kawaguchi ouvrent leurs bains aux visiteurs à la journée.","Fujikawaguchiko"),
 "kawaguchiko-kitaguchi":("Une allée de cèdres géants mène à un sanctuaire en bois rouge dans la forêt : c'est de là que partaient autrefois les pèlerins pour gravir le Fuji.","Kitaguchi Hongū Fuji Sengen Jinja"),
 "tokyo-mairie":("Au 45e étage de la mairie de Tokyo, un observatoire gratuit d'où l'on voit tout Shinjuku et, par temps clair, le mont Fuji. Idéal en fin de journée.","Tokyo Metropolitan Government Building"),
 "tokyo-jardins-est":("Les vestiges du château d'Edo : murailles de pierre géantes, base du donjon et jardins fleuris, en plein centre de Tokyo.","East Gardens of the Imperial Palace"),
 "tokyo-yanaka":("Un quartier épargné par les guerres : ruelles, temples de bois, cimetière ombragé, chats qui font la sieste et petites boutiques de la rue Yanaka Ginza.","Yanaka (Tokyo)"),
 "tokyo-ameyoko":("Un marché bruyant et joyeux sous la voie ferrée, entre Ueno et Okachimachi : fruits en barquettes, poissons séchés, bonbons, baskets et vendeurs qui crient leurs prix.","Ameya-Yokochō"),
 "tokyo-kappabashi":("La rue des professionnels de la cuisine : couteaux japonais, bols, lanternes et surtout les fameux faux plats en plastique, qu'on peut acheter (ou fabriquer en atelier).","Kappabashi"),
 "tokyo-hanayashiki":("Ouvert en 1853, le plus vieux parc d'attractions du Japon : petites montagnes russes qui frôlent les maisons, manèges rétro et maison hantée.","Hanayashiki"),
 "tokyo-imado":("Un petit sanctuaire rempli de chats porte-bonheur, considéré comme un des lieux de naissance du maneki-neko. On y achète des omamori de chats.","Imado Shrine"),
 "tokyo-croisiere":("Descendre la Sumida en bateau-bus depuis Asakusa, sous une douzaine de ponts, jusqu'au jardin Hamarikyu ou à Odaiba (certains bateaux sont futuristes, dessinés par un mangaka).","Sumida River"),
 "tokyo-asakusa-terrasse":("Le centre d'information touristique d'Asakusa, en face de la porte Kaminarimon, a une terrasse gratuite au dernier étage : vue sur l'allée Nakamise et la Skytree.","Asakusa Culture Tourist Information Center"),
 "tokyo-shimokitazawa":("Le quartier préféré des jeunes Tokyoïtes : friperies, disquaires, cafés et petites salles de concert dans des ruelles sans grands immeubles.","Shimokitazawa"),
 "tokyo-koenji":("Ambiance alternative et vintage : boutiques de seconde main, petites galeries et bars minuscules sous la voie ferrée.","Kōenji"),
 "tokyo-kagurazaka":("Ruelles pavées, anciennes maisons de geishas et pâtisseries françaises : un Tokyo intime et charmant.","Kagurazaka"),
 "tokyo-nakameguro":("Un canal bordé d'arbres, des boutiques de créateurs et des cafés : agréable pour une balade tranquille (spectaculaire au printemps, sous les cerisiers).","Nakameguro"),
 "tokyo-omotesando":("Les « Champs-Élysées » de Tokyo : une avenue de zelkovas bordée de bâtiments d'architectes célèbres, à deux pas de Harajuku.","Omotesandō"),
 "tokyo-roppongi":("Au 52e étage de la tour Mori, une vue à 360° sur Tokyo avec la Tokyo Tower juste en face ; musée d'art contemporain au même endroit.","Roppongi Hills"),
 "tokyo-tower":("La tour rouge et blanche inspirée de la tour Eiffel : deux plateformes d'observation et un sol vitré pour regarder 145 m plus bas.","Tour de Tokyo"),
 "tokyo-kiddyland":("Cinq étages de jouets et de personnages japonais : Sanrio, Snoopy, Pokémon, Rilakkuma, Ghibli… Le paradis des souvenirs à Harajuku.","Kiddy Land"),
 "tokyo-ginza":("Le quartier chic de Tokyo : grands magasins, l'immense papeterie Itoya, et le week-end la rue principale devient piétonne.","Ginza"),
 "kamakura-hokokuji":("Un bosquet de 2 000 bambous où filtre la lumière, et un pavillon où l'on boit un bol de matcha face aux tiges vertes.","Hōkoku-ji (Kamakura)"),
 "kamakura-tsurugaoka":("Le grand sanctuaire de Kamakura, en haut d'un escalier monumental, avec ses étangs aux lotus (en fleur en juillet) et ses petits sanctuaires sur des îlots.","Tsurugaoka Hachiman-gū"),
 "kamakura-komachi":("La rue gourmande qui relie la gare au sanctuaire : crêpes, glaces au matcha, galettes de riz, beignets de shirasu (petits poissons blancs, spécialité locale).","Komachi-dōri"),
 "kamakura-meigetsuin":("Surnommé le temple des hortensias : en juin, les allées se couvrent de milliers de fleurs bleues, et la fenêtre ronde du pavillon encadre le jardin comme un tableau.","Meigetsu-in"),
 "kamakura-enoden":("Un petit train vert et crème qui serpente entre les maisons et longe la mer jusqu'à Enoshima ; l'arrêt Kamakura-Kokomae est célèbre pour sa vue sur l'océan.","Enoshima Electric Railway"),
 "nagoya-toyota-memorial":("Dans l'ancienne filature de Toyota, des machines en marche, des métiers à tisser aux robots qui assemblent des voitures. Très vivant, avec démonstrations.","Toyota Commemorative Museum of Industry and Technology"),
 "nagoya-mirai":("La tour de Nagoya, rénovée, avec son observatoire au-dessus du parc Hisaya-odori, et en face Oasis 21, un « vaisseau spatial » de verre couvert d'eau où l'on se promène.","Oasis 21"),
 "nagoya-shirotori":("Un jardin qui représente le paysage de la région, de la montagne à la mer, avec cascade, étang aux carpes et maison de thé où l'on peut boire un matcha.","Shirotori Garden"),
 "nagoya-tsuruma":("Le plus ancien parc de Nagoya, avec un étang, des fontaines, une salle de concert et beaucoup de tortues qui prennent le soleil.","Tsuruma Park"),
 "nagoya-auto":("Plus de 100 voitures de toutes les époques et de tous les pays, des premières automobiles aux modèles modernes, à quelques minutes du parc Ghibli.","Toyota Automobile Museum"),
 "nakasendo-rando":("Une randonnée de 8 km sur l'ancienne route qui reliait Kyoto à Edo, à travers forêt et cascades, entre deux villages de maisons en bois parfaitement conservés.","Tsumago-juku"),
 "omiya-railway":("Le grand musée des trains de l'Est du Japon : vraies locomotives et Shinkansen, simulateurs de conduite, plateau tournant et une des plus grandes maquettes ferroviaires du pays.","Railway Museum (Saitama)"),
 "omiya-bonsai":("Des arbres en pot parfois plus que centenaires, dans un musée et dans le village voisin où des pépiniéristes travaillent depuis 100 ans.","Omiya Bonsai Art Museum"),
 "omiya-hikawa":("Le sanctuaire qui a donné son nom à Saitama, au bout d'une allée de 2 km bordée de zelkovas, avec un étang et un pont rouge.","Hikawa Shrine"),
 "kinosaki-bains":("Le village thermal le plus charmant du Japon : on loge en ryokan, on enfile un yukata et des sandales en bois, et on va de bain public en bain public le long d'un canal bordé de saules.","Kinosaki Onsen"),
}

# Journées à thème : visites proches regroupées le même jour par le planning
GROUPES = {
 # Tokyo
 "tokyo-sensoji":"asakusa","tokyo-skytree":"asakusa","tokyo-hanayashiki":"asakusa","tokyo-imado":"asakusa","tokyo-croisiere":"asakusa",
 "tokyo-asakusa-terrasse":"asakusa","tokyo-kappabashi":"asakusa","tokyo-kirby-cafe":"asakusa",
 "tokyo-ueno":"ueno","tokyo-yanaka":"ueno","tokyo-ameyoko":"ueno","tokyo-akihabara":"ueno",
 "tokyo-shibuya":"shibuya","tokyo-shibuyasky":"shibuya","tokyo-harajuku":"shibuya","tokyo-omotesando":"shibuya","tokyo-kiddyland":"shibuya",
 "tokyo-mairie":"shinjuku","tokyo-shinjuku-gyoen":"shinjuku","tokyo-shinjuku-soir":"shinjuku",
 "tokyo-odaiba":"baie","tokyo-miraikan":"baie","tokyo-teamlab-planets":"baie",
 "tokyo-tsukiji":"ginza","tokyo-ginza":"ginza","tokyo-jardins-est":"ginza","tokyo-pokemon-cafe":"ginza",
 "tokyo-shimokitazawa":"tokyo-local","tokyo-koenji":"tokyo-local","tokyo-nakameguro":"tokyo-local","tokyo-kagurazaka":"tokyo-local",
 "tokyo-roppongi":"roppongi","tokyo-tower":"roppongi","tokyo-teamlab-borderless":"roppongi",
 # Kyoto
 "kyoto-kiyomizu":"kyoto-est","kyoto-gion":"kyoto-est","kyoto-yasaka":"kyoto-est","kyoto-pontocho":"kyoto-est","kyoto-poterie":"kyoto-est","kyoto-kimono":"kyoto-est","kyoto-the":"kyoto-est",
 "kyoto-fushimi":"kyoto-sud","kyoto-toji":"kyoto-sud","kyoto-sanjusangendo":"kyoto-sud","kyoto-tower":"kyoto-sud","kyoto-railway":"kyoto-sud",
 "kyoto-kinkakuji":"kyoto-nord-ouest","kyoto-ryoanji":"kyoto-nord-ouest","kyoto-ninnaji":"kyoto-nord-ouest",
 "kyoto-otagi":"arashiyama","kyoto-adashino":"arashiyama",
 "kyoto-shorenin":"kyoto-est","kyoto-kenninji":"kyoto-est","kyoto-murinan":"kyoto-nord-est",
 "kyoto-arashiyama":"arashiyama","kyoto-monkey":"arashiyama","kyoto-toei":"arashiyama",
 "kyoto-nijo":"kyoto-centre","kyoto-palais":"kyoto-centre","kyoto-nishiki":"kyoto-centre","kyoto-manga":"kyoto-centre","kyoto-velo":"kyoto-centre",
 "kyoto-ginkakuji":"kyoto-nord-est","kyoto-heian":"kyoto-nord-est",
 # Nara, Kamakura
 "nara-parc":"nara","nara-todaiji":"nara","nara-kasuga":"nara","nara-kofukuji":"nara","nara-naramachi":"nara","nara-isuien":"nara",
 "kamakura-daibutsu":"kamakura-ouest","kamakura-hasedera":"kamakura-ouest","kamakura-enoden":"kamakura-ouest","kamakura-enoshima":"kamakura-ouest",
 "kamakura-tsurugaoka":"kamakura-est","kamakura-komachi":"kamakura-est","kamakura-hokokuji":"kamakura-est","kamakura-meigetsuin":"kamakura-est",
 # Osaka
 "osaka-dotonbori":"minami","osaka-kuromon":"minami","osaka-shinsaibashi":"minami","osaka-amerikamura":"minami","osaka-denden":"minami","osaka-pokemon-cafe":"minami",
 "osaka-shinsekai":"tennoji","osaka-abeno":"tennoji","osaka-shitennoji":"tennoji",
 "osaka-kaiyukan":"osaka-baie","osaka-tempozan":"osaka-baie",
 "osaka-umeda-sky":"kita","osaka-tenjinbashi":"kita","osaka-habitat":"kita",
 "osaka-chateau":"osaka-chateau","osaka-histoire":"osaka-chateau",
 # Hiroshima, Nagoya, Fuji
 "hiroshima-memorial":"hiroshima-centre","hiroshima-chateau":"hiroshima-centre","hiroshima-shukkeien":"hiroshima-centre","hiroshima-okonomiyaki":"hiroshima-centre","hiroshima-pokemon":"hiroshima-centre",
 "miyajima-itsukushima":"miyajima","miyajima-misen":"miyajima","miyajima-momiji":"miyajima",
 "nagoya-ghibli":"nagakute","nagoya-auto":"nagakute",
 "nagoya-chateau":"nagoya-centre","nagoya-toyota-memorial":"nagoya-centre","nagoya-mirai":"nagoya-centre","nagoya-osu":"nagoya-centre","nagoya-tsuruma":"nagoya-centre",
 "nagoya-atsuta":"nagoya-sud","nagoya-shirotori":"nagoya-sud",
 "kawaguchiko-chureito":"fuji-est","kawaguchiko-kitaguchi":"fuji-est","kawaguchiko-oshino":"fuji-est","kawaguchiko-yamanaka":"fuji-est",
 "kawaguchiko-lac":"fuji-lac","kawaguchiko-panoramique":"fuji-lac","kawaguchiko-onsen":"fuji-lac",
 "omiya-railway":"omiya","omiya-bonsai":"omiya","omiya-hikawa":"omiya",
}

# Tampons et goshuin des nouvelles envies
TAMPONS_NV = {
 "kyoto-otagi":["goshuin","Goshuin au bureau près de l'entrée."],
 "kyoto-ohara":["goshuin","Goshuin au Sanzen-in (bureau sur le parcours) et dans les autres temples d'Ohara."],
 "kyoto-kurama-kibune":["goshuin","Goshuin au temple de Kurama et au sanctuaire Kibune (bureau près du pavillon principal) ; tampons dans les gares Eizan."],
 "kyoto-daigoji":["goshuin","Plusieurs goshuin (Sanbo-in, temple du bas, Kami-Daigo) : bureaux sur le parcours."],
 "kyoto-sanjusangendo":["goshuin","Goshuin au bureau à la sortie du grand hall."],
 "kyoto-heian":["goshuin","Goshuin au bureau des amulettes, à droite du pavillon principal."],
 "kamakura-tsurugaoka":["goshuin","Goshuin au bureau à côté du pavillon principal, en haut du grand escalier."],
 "kamakura-meigetsuin":["goshuin","Goshuin au bureau près de l'entrée ; en juin, la file des hortensias peut être longue."],
 "nakasendo-rando":["site","Tampons aux offices de tourisme de Magome et de Tsumago (certificat de randonnée)."],
 "kinosaki-bains":["site","Un tampon dans chacun des 7 bains publics : carte de tampons à demander au premier bain ou au ryokan."],
}

# Rappels de réservation (même format que RESA)
RESA_NV = {
 "tokyo-teamlab-planets":{"type":"JOURS","jours":60,"heure":"00:00","note":"Billets datés à horaire sur le site officiel teamLab ; les créneaux du week-end partent vite."},
 "tokyo-teamlab-borderless":{"type":"JOURS","jours":60,"heure":"00:00","note":"Billets datés à horaire sur le site officiel teamLab."},
 "osaka-usj":{"type":"JOURS","jours":60,"heure":"00:00","note":"Billet daté + Express Pass ou accès à horaire pour Super Nintendo World et Harry Potter (site officiel USJ ou Klook)."},
}

# Manger & sortir (même format que L)
NL = [
("l-tokyo-kagetsudo","tokyo","Asakusa Kagetsudo","SPECIALITES","Melon pan géant et croustillant, à manger tiède, près du Senso-ji.",35.7136,139.7955,"",""),
("l-nagoya-hitsumabushi","nagoya","Hitsumabushi à Sakae","SPECIALITES","Anguille grillée sur riz, à manger nature, avec condiments puis en bouillon.",35.1700,136.9080,"",""),
("l-osaka-kushikatsu","osaka","Kushikatsu Daruma (Shinsekai)","SPECIALITES","Brochettes panées et frites ; on ne trempe qu'une seule fois dans la sauce !",34.6520,135.5060,"",""),
("l-nara-kakinoha","nara","Kakinoha-zushi","SPECIALITES","Sushis pressés enveloppés dans une feuille de kaki, la spécialité de Nara.",34.6837,135.8290,"",""),
]

# ---------------------------------------------------------------------------
# Guides de visite et de quartier (fiche de l'envie)
# ---------------------------------------------------------------------------
GUIDES = {
 "kyoto-fushimi":{
  "titre":"Le sentier des mille torii",
  "etapes":[
   {"nom":"Porte Rōmon et sanctuaire principal","texte":"La grande porte vermillon offerte par Toyotomi Hideyoshi, puis le pavillon principal. Fushimi Inari est le sanctuaire principal de milliers de sanctuaires Inari au Japon ; les renards en pierre sont les messagers de la divinité.","lat":34.9671,"lon":135.7727},
   {"nom":"Senbon Torii","texte":"Les deux tunnels parallèles de portiques serrés : chaque torii a été offert par une entreprise ou une famille, son nom est écrit au dos. C'est l'endroit le plus photographié… et le plus fréquenté.","lat":34.9669,"lon":135.7745},
   {"nom":"Okusha Hōhaisho","texte":"Le sanctuaire intérieur. Essayez les pierres Omokaru : faites un vœu, soulevez la pierre ; si elle vous semble plus légère que prévu, le vœu se réalisera. Beaucoup de visiteurs font demi-tour ici (environ 30 min de montée).","lat":34.9664,"lon":135.7755},
   {"nom":"Carrefour Yotsutsuji","texte":"Après une montée plus raide, le carrefour à mi-hauteur offre la plus belle vue sur Kyoto. Petits salons de thé pour une pause.","lat":34.9645,"lon":135.7818},
   {"nom":"Sommet du mont Inari (233 m)","texte":"La boucle du sommet passe par des dizaines de petits sanctuaires couverts de mini-torii offerts par les fidèles. Pas de vue au sommet lui-même : la récompense, c'est l'ambiance mystérieuse de la forêt.","lat":34.9678,"lon":135.7862},
  ],
  "trace":[[34.9671,135.7727],[34.9669,135.7745],[34.9664,135.7755],[34.9655,135.7785],[34.9645,135.7818],[34.9660,135.7845],[34.9678,135.7862],[34.9655,135.7850],[34.9645,135.7818]],
  "reperes":{"duree":"2 à 3 h aller-retour jusqu'au sommet ; 1 h jusqu'à Yotsutsuji","distance":"≈ 4 km (boucle du sommet comprise)","denivele":"≈ 230 m, beaucoup de marches","entree":"Libre, ouvert jour et nuit","acces":"Gare JR Inari (en face de l'entrée) ou Keihan Fushimi-Inari (≈ 5 min à pied)"},
  "conseils":["Venir avant 8 h ou en fin d'après-midi : les tunnels de torii sont alors presque vides.","Rester sur les chemins et ne pas bloquer les passages étroits pour une photo.","Ne pas manger en marchant ; pauses dans les salons de thé du parcours.","En juin, prévoir de l'eau et un anti-moustique : la montée est humide.","Sur place, des plans indiquent à chaque carrefour le temps jusqu'au sommet : s'y fier plutôt qu'aux cartes illustrées trouvées en ligne, souvent inexactes.","Descente : revenir par le même chemin ou par les sentiers moins fréquentés depuis Yotsutsuji."],
  "enfant":"Avec une enfant de 11 ans : viser le carrefour Yotsutsuji (vue + pause), puis décider ensemble de continuer vers le sommet (environ 45 min de plus aller-retour).",
  "dureeH":3,
 },
 "nara-parc":{
  "titre":"Nara à pied en une journée",
  "etapes":[
   {"nom":"Kasuga Taisha (8 h 30)","texte":"Commencer tôt par le sanctuaire aux 3 000 lanternes de pierre et de bronze, dans la forêt, avant l'arrivée des groupes.","lat":34.6813,"lon":135.8484},
   {"nom":"Parc de Nara et les daims (9 h 30)","texte":"Les daims sacrés saluent d'une inclinaison de tête pour obtenir un biscuit (shika senbei, vendu sur place). Montrer les mains vides quand on n'en a plus.","lat":34.6851,"lon":135.8430},
   {"nom":"Todai-ji (10 h)","texte":"Le Grand Bouddha de bronze dans un des plus grands bâtiments en bois du monde. Derrière la statue, un pilier percé d'un trou de la taille de sa narine : y passer porterait chance.","lat":34.6890,"lon":135.8398},
   {"nom":"Déjeuner (12 h)","texte":"Spécialités de Nara : kakinoha-zushi (sushis pressés dans une feuille de kaki) ou un bol d'udon.","lat":34.6837,"lon":135.8290},
   {"nom":"Kofuku-ji","texte":"La pagode à cinq étages, symbole de la ville, sur le chemin du sud.","lat":34.6830,"lon":135.8318},
   {"nom":"Naramachi (13 h 30)","texte":"Le vieux quartier marchand : maisons en bois, artisans, petits musées et cafés.","lat":34.6770,"lon":135.8290},
   {"nom":"Pavillon Ukimido (15 h)","texte":"Petit pavillon posé sur l'étang Sagi-ike, à l'ombre, pour finir la journée au calme.","lat":34.6800,"lon":135.8402},
  ],
  "trace":[[34.6813,135.8484],[34.6851,135.8430],[34.6890,135.8398],[34.6837,135.8290],[34.6830,135.8318],[34.6770,135.8290],[34.6800,135.8402]],
  "reperes":{"duree":"Une journée","distance":"≈ 6 km à pied","denivele":"Faible","entree":"Parc et Kasuga (extérieurs) libres ; Todai-ji et Kofuku-ji payants","acces":"Gare Kintetsu-Nara (≈ 5 min du parc) ou JR Nara (≈ 20 min)"},
  "conseils":["Ranger cartes, papiers et sacs plastique : les daims les mangent.","Les daims peuvent pousser ou mordiller : ne pas taquiner avec les biscuits.","Todai-ji est plus calme tôt le matin ou après 15 h."],
  "enfant":"Les biscuits pour daims et le passage dans le pilier du Todai-ji sont deux grands moments pour une enfant ; prévoir des lingettes.",
 },
 "tokyo-sensoji":{
  "titre":"Asakusa au-delà du Senso-ji",
  "etapes":[
   {"nom":"Porte Kaminarimon et Nakamise","texte":"La porte du Tonnerre et sa lanterne géante, puis 250 m de boutiques de snacks (ningyo-yaki, galettes de riz) et de souvenirs.","lat":35.7111,"lon":139.7964},
   {"nom":"Temple Senso-ji","texte":"Le plus ancien temple de Tokyo : encens à respirer pour la santé et tirage de l'omikuji (oracle) pour 100 yens.","lat":35.7148,"lon":139.7967},
   {"nom":"Rue Denboin et Asakusa Kagetsudo","texte":"Rue aux façades à l'ancienne, et le melon pan géant de Kagetsudo, croustillant et encore tiède.","lat":35.7128,"lon":139.7951},
   {"nom":"Hanayashiki","texte":"Le plus vieux parc d'attractions du Japon, petit et rétro, idéal pour une enfant.","lat":35.7155,"lon":139.7946},
   {"nom":"Terrasse du centre d'information","texte":"Montée gratuite au 8e étage pour la vue sur Nakamise et la Skytree.","lat":35.7109,"lon":139.7963},
   {"nom":"Parc Sumida et croisière","texte":"Balade au bord de la rivière, puis bateau-bus vers Hamarikyu ou Odaiba.","lat":35.7120,"lon":139.8010},
   {"nom":"Tokyo Skytree et Solamachi","texte":"Par la promenade Sumida River Walk, rejoindre la tour de 634 m et son centre commercial (Kirby Café, aquarium).","lat":35.7101,"lon":139.8107},
  ],
  "trace":[[35.7111,139.7964],[35.7148,139.7967],[35.7128,139.7951],[35.7155,139.7946],[35.7109,139.7963],[35.7120,139.8010],[35.7101,139.8107]],
  "reperes":{"duree":"Une demi-journée à une journée","distance":"≈ 4 km à pied","denivele":"Plat","entree":"Senso-ji libre ; Hanayashiki, croisière et Skytree payants","acces":"Métro Ginza ou Toei Asakusa, station Asakusa"},
  "conseils":["Nakamise est bondée vers midi : venir avant 9 h ou en soirée (les boutiques ferment vers 19 h, le temple reste beau illuminé).","Kappabashi (couteaux, faux plats) et le sanctuaire Imado (chats porte-bonheur) sont un peu plus loin : à ajouter si le temps le permet."],
  "enfant":"Hanayashiki, le melon pan géant et le tirage de l'omikuji plaisent beaucoup aux enfants.",
 },
 "tokyo-harajuku":{
  "titre":"Harajuku version kawaii",
  "etapes":[
   {"nom":"Sanctuaire Meiji","texte":"Commencer au calme par la forêt et l'immense torii en bois, à deux pas de la gare.","lat":35.6764,"lon":139.6993},
   {"nom":"Takeshita-dori","texte":"La rue des crêpes roulées, des barbes à papa géantes et des boutiques kawaii.","lat":35.6715,"lon":139.7031},
   {"nom":"Purikura","texte":"Photomatons à la japonaise : yeux agrandis, décorations et autocollants à partager.","lat":35.6710,"lon":139.7040},
   {"nom":"Kiddy Land","texte":"Cinq étages de jouets et de personnages, sur l'avenue Omotesando.","lat":35.6690,"lon":139.7067},
   {"nom":"Ura-Harajuku et 6%DOKIDOKI","texte":"Les ruelles de derrière, plus créatives, et la boutique la plus colorée de Tokyo.","lat":35.6700,"lon":139.7080},
   {"nom":"Omotesando","texte":"L'avenue arborée des grandes marques et de l'architecture moderne, pour finir vers Aoyama.","lat":35.6655,"lon":139.7120},
  ],
  "trace":[[35.6764,139.6993],[35.6715,139.7031],[35.6710,139.7040],[35.6690,139.7067],[35.6700,139.7080],[35.6655,139.7120]],
  "reperes":{"duree":"3 à 4 h","distance":"≈ 3 km à pied","denivele":"Plat","entree":"Libre","acces":"Gare JR Harajuku ou métro Meiji-jingumae"},
  "conseils":["Takeshita-dori est noire de monde le week-end : préférer un matin en semaine.","Un café à chats ou à animaux existe dans le quartier : choisir un lieu qui respecte les animaux."],
  "enfant":"Le quartier idéal pour une enfant de 11 ans : crêpes, purikura et Kiddy Land.",
 },
 "kamakura-daibutsu":{
  "titre":"Kamakura en une journée",
  "etapes":[
   {"nom":"Grand Bouddha (Kotoku-in)","texte":"Le Bouddha en bronze de plus de 11 m, en plein air depuis qu'un tsunami a emporté son temple ; on peut entrer à l'intérieur de la statue.","lat":35.3169,"lon":139.5359},
   {"nom":"Hase-dera","texte":"Temple à flanc de colline avec vue sur la baie, centaines de petites statues Jizo et, en juin, le sentier des hortensias.","lat":35.3123,"lon":139.5334},
   {"nom":"Enoden vers Kamakura","texte":"Petit train rétro qui revient vers la gare de Kamakura.","lat":35.3090,"lon":139.5300},
   {"nom":"Rue Komachi","texte":"Pause gourmande : beignets de shirasu, glaces au matcha, galettes de riz.","lat":35.3205,"lon":139.5530},
   {"nom":"Tsurugaoka Hachimangu","texte":"Le grand sanctuaire, son escalier et ses étangs aux lotus.","lat":35.3259,"lon":139.5564},
   {"nom":"Hokoku-ji","texte":"La bambouseraie et un matcha au milieu des tiges (à faire plutôt le matin si on inverse le parcours).","lat":35.3196,"lon":139.5658},
  ],
  "trace":[[35.3169,139.5359],[35.3123,139.5334],[35.3090,139.5300],[35.3190,139.5500],[35.3205,139.5530],[35.3259,139.5564],[35.3196,139.5658]],
  "reperes":{"duree":"Une journée","distance":"≈ 7 km à pied + Enoden","denivele":"Quelques escaliers","entree":"Petits droits d'entrée dans la plupart des temples","acces":"JR Yokosuka depuis Tokyo (≈ 1 h), gare de Kamakura ; Enoden pour le Grand Bouddha (gare de Hase)"},
  "conseils":["Juin = hortensias : Meigetsu-in et Hase-dera sont très fréquentés, venir à l'ouverture.","Ajouter l'île d'Enoshima (Enoden, ≈ 20 min) pour une deuxième journée ou une fin d'après-midi.","Goûter les shirasu, les petits poissons blancs de la baie."],
  "enfant":"Entrer dans le Grand Bouddha et le petit train Enoden sont les moments forts pour une enfant.",
 },
 "nagoya-ghibli":{
  "titre":"Le parc Ghibli zone par zone",
  "etapes":[
   {"nom":"Grand entrepôt de Ghibli","texte":"Le cœur du parc : expositions, décors de films, cinéma de courts-métrages (programme qui change chaque mois), boutique et café. La « ville des enfants » a un Chatbus géant (moins de 13 ans accompagnés, temps limité ; photos interdites à l'intérieur).","lat":35.1735,"lon":137.0878},
   {"nom":"Colline de la Jeunesse","texte":"La boutique d'antiquités de « Si tu tends l'oreille » et le Bureau des chats, près de l'entrée.","lat":35.1705,"lon":137.0890},
   {"nom":"Forêt de Dondoko","texte":"La maison de Satsuki et Mei (« Mon voisin Totoro ») et une grande sculpture de Totoro dans les bois ; accès par une navette ou un funiculaire gratuit.","lat":35.1756,"lon":137.0832},
   {"nom":"Village de Mononoké","texte":"Décors inspirés de « Princesse Mononoké » et forge de Tatara-ba ; animation payante pour griller des galettes de riz.","lat":35.1772,"lon":137.0860},
   {"nom":"Vallée des Sorcières","texte":"Les maisons de « Kiki la petite sorcière » et du « Château ambulant », et un manège payant.","lat":35.1700,"lon":137.0858},
  ],
  "trace":[[35.1705,137.0890],[35.1735,137.0878],[35.1700,137.0858],[35.1772,137.0860],[35.1756,137.0832]],
  "reperes":{"duree":"Une journée pour tout voir ; 4 h pour l'essentiel (Grand entrepôt + Vallée des Sorcières)","distance":"Zones à 2–15 min à pied les unes des autres (navette gratuite)","denivele":"Quelques côtes","entree":"Billet daté obligatoire : « Ō-sanpo » (Grand entrepôt + extérieurs) ou « premium » (intérieurs des maisons), aucun billet sur place","acces":"Métro Higashiyama jusqu'à Fujigaoka puis Linimo jusqu'à Ai-Chikyuhaku-Kinen-Koen (≈ 45 min depuis la gare de Nagoya)"},
  "conseils":["Acheter les billets dès l'ouverture de la vente (environ 2 mois avant) : non échangeables ni remboursables.","Arriver avant l'ouverture pour être parmi les premiers.","Quand on sort d'une zone, on ne peut pas y revenir : faire les achats avant de partir.","Nourriture extérieure interdite dans les zones (gourde autorisée) : pique-nique possible dans le parc autour.","Prévoir un budget en plus du billet : restauration, souvenirs, animations payantes.","Vérifier sur le site officiel les jours de fermeture et les règles du moment (elles changent régulièrement)."],
  "enfant":"Le parc n'a presque pas de manèges : c'est une visite de décors. À 11 ans, l'enfant ne peut plus jouer dans la ville des enfants (moins de 13 ans : à vérifier) mais adorera la maison de Satsuki et Mei.",
  "dureeH":7,
 },
}

# ---------------------------------------------------------------------------
# Us et coutumes : nouvelles fiches
# ---------------------------------------------------------------------------
COUTUMES_NV = [
 {"id":"shinkansen","emoji":"🚄","titre":"Prendre le Shinkansen","erreur":False,"texte":
  "Bagages : jusqu'à 160 cm (hauteur + largeur + profondeur), rien de spécial à faire ; de 160 à 250 cm sur les lignes Tokaido, Sanyo et Kyushu, il faut réserver une place « avec espace pour bagage surdimensionné » (sinon supplément à bord) ; au-delà de 250 cm, interdit. Le plus simple : faire voyager les grosses valises en Hands-Free (takkyūbin).\n"
  "Billets : en ligne (SmartEX, appli en anglais), aux distributeurs (menu en anglais) ou au guichet JR (みどりの窓口) pour le JR Pass et les cas compliqués. Places : réservées (conseillé, surtout le week-end et pour être côte à côte), non réservées (voitures 1-3 en général, premier arrivé), Green Car (1re classe).\n"
  "À bord : faire la queue aux marques au sol du quai (numéro de voiture affiché), parler bas, téléphone en silencieux, demander avant d'incliner son siège, ne pas laisser les bagages dans l'allée. Manger son ekiben (boîte-repas de gare) à bord est normal.\n"
  "Astuce Fuji : entre Tokyo et Nagoya, le mont Fuji est à droite en allant vers Kyoto / Osaka (sièges E), à gauche dans l'autre sens — s'il n'est pas caché par les nuages de juin."},
 {"id":"onsen-famille","emoji":"♨️","titre":"L'onsen en famille : mode d'emploi","erreur":True,"texte":
  "Les étapes : se déshabiller au vestiaire (casier ou panier), entrer avec la petite serviette seulement, se laver entièrement assis sur un tabouret à la douche (savon, shampoing, rincer), puis entrer doucement dans le bain. La serviette ne va jamais dans l'eau : on la pose sur la tête ou au bord. Les cheveux longs sont attachés. Pas de photos dans les bains.\n"
  "Bains séparés : 男 (hommes, rideau souvent bleu) et 女 (femmes, rideau souvent rouge). Une fille de 11 ans va dans le bain des femmes avec sa mère ; le papa va seul côté hommes. Pour se baigner tous les trois, réserver un bain privatif (貸切風呂 kashikiri-buro) dans un ryokan ou un onsen qui en propose.\n"
  "Types : bains publics de quartier (sento), grands complexes à la journée, ryokan avec bains (souvent les plus beaux, en plein air), bains privatifs à l'heure. Boire de l'eau, ne pas rester trop longtemps dans l'eau très chaude, et finir en yukata."},
]

# ---------------------------------------------------------------------------
# Souvenirs & achats
# ---------------------------------------------------------------------------
SOUVENIRS = {
 "objets":[
  {"nom":"Sac pliable Shupatto","texte":"Sac de courses qui se replie en un geste.","ou":"Loft, Hands, Don Quijote"},
  {"nom":"Couteaux japonais","texte":"Pour les cuisiniers : lames forgées, gravure du nom possible. En bagage en soute uniquement.","ou":"Kappabashi (Tokyo), Seki, boutiques spécialisées"},
  {"nom":"Cosmétiques et soins","texte":"Crèmes solaires légères, masques, soins pour la peau.","ou":"Matsumoto Kiyoshi, Loft, Don Quijote"},
  {"nom":"Papeterie","texte":"Stylos, masking tape (washi tape), carnets : le paradis des écoliers.","ou":"Loft, Hands, Itoya (Ginza)"},
  {"nom":"Céramique","texte":"Bols, tasses et assiettes artisanales.","ou":"Boutiques de Kyoto (Kiyomizu), marchés d'artisanat, Kappabashi"},
  {"nom":"Produits Ghibli, Nintendo, Pokémon","texte":"Peluches et objets exclusifs.","ou":"Character Street (gare de Tokyo), Donguri Kyowakoku, Nintendo Tokyo, Pokémon Center"},
  {"nom":"Omamori","texte":"Petites amulettes porte-bonheur des temples et sanctuaires (santé, études, voyage).","ou":"Temples et sanctuaires"},
  {"nom":"Snacks au matcha","texte":"KitKat et gâteaux au thé vert, faciles à offrir.","ou":"Boutiques de Kyoto et Uji, sous-sols des grands magasins (depachika), Don Quijote"},
  {"nom":"Baskets Onitsuka Tiger","texte":"Modèles parfois introuvables en France.","ou":"Boutiques Onitsuka Tiger"},
  {"nom":"Vêtements techniques Uniqlo","texte":"Heattech (chaud) et AIRism (frais), souvent moins chers qu'en France.","ou":"Uniqlo"},
  {"nom":"Montres japonaises","texte":"Seiko, Citizen, Casio : modèles réservés au marché japonais.","ou":"Bic Camera, Yodobashi, boutiques de marque"},
  {"nom":"Lunettes en une heure","texte":"Montures et verres prêts en moins d'une heure, à prix doux.","ou":"JINS, Owndays"},
  {"nom":"Coupe-ongles japonais","texte":"Petit, précis et très durable.","ou":"Pharmacies, Hands"},
  {"nom":"Serviettes d'Imabari","texte":"Serviettes en coton de très grande qualité.","ou":"Grands magasins, boutiques de serviettes"},
  {"nom":"Boîte isotherme","texte":"Bento et boissons qui restent chauds ou froids.","ou":"Loft, Don Quijote"},
  {"nom":"Furoshiki","texte":"Tissu à nouer pour emballer cadeaux et objets, réutilisable.","ou":"Boutiques de souvenirs, grands magasins"},
  {"nom":"Baguettes","texte":"Paires décorées, avec gravure du prénom dans certaines boutiques.","ou":"Boutiques de souvenirs, Kappabashi"},
  {"nom":"Tenugui","texte":"Fin tissu en coton imprimé : foulard, torchon ou décoration.","ou":"Boutiques de souvenirs, Hands"},
  {"nom":"Parapluie compact","texte":"Ultra-léger, bien pratique en juin.","ou":"Loft, Hands, konbini"},
  {"nom":"Accessoires de bento","texte":"Boîtes, pics, moules à riz rigolos.","ou":"Daiso, 3COINS, Loft"},
 ],
 "magasins":[
  {"nom":"Parco","lieux":["Shibuya Parco, Tokyo", "Ikebukuro Parco, Tokyo", "Shinsaibashi Parco, Osaka", "Nagoya Parco"],"texte":"Mode, anime et pop culture, boutiques de personnages et collaborations.","quartiers":"Shibuya, Ikebukuro"},
  {"nom":"Loft","lieux":["Shibuya Loft, Tokyo", "Ginza Loft, Tokyo", "Umeda Loft, Osaka", "Kyoto Loft"],"texte":"Papeterie, cadeaux, objets de maison et cosmétiques.","quartiers":"Shibuya, Ginza, et dans la plupart des villes"},
  {"nom":"Hands (ex-Tokyu Hands)","lieux":["Hands Shinjuku, Tokyo", "Hands Shibuya, Tokyo", "Hands Shinsaibashi, Osaka", "Hands Kyoto"],"texte":"Accessoires de voyage, bricolage, gadgets pratiques.","quartiers":"Shinjuku, Shibuya, Osaka (Shinsaibashi)"},
  {"nom":"Matsumoto Kiyoshi","lieux":["Matsumoto Kiyoshi Shibuya, Tokyo", "Matsumoto Kiyoshi Shinjuku, Tokyo", "Matsumoto Kiyoshi Dotonbori, Osaka"],"texte":"Pharmacie et cosmétiques, souvent en détaxe.","quartiers":"Partout (Shibuya, Shinjuku, Dotonbori…)"},
  {"nom":"Don Quijote (« Donki »)","lieux":["Mega Don Quijote Shibuya, Tokyo", "Don Quijote Shinjuku Kabukicho, Tokyo", "Don Quijote Dotonbori, Osaka", "Don Quijote Shijo Kawaramachi, Kyoto"],"texte":"Tout pour pas cher : snacks, cosmétiques, souvenirs ; ouvert tard le soir.","quartiers":"Shinjuku, Shibuya, Dotonbori…"},
  {"nom":"Bic Camera / Yodobashi","lieux":["Bic Camera Yurakucho, Tokyo", "Yodobashi Akiba, Tokyo", "Yodobashi Umeda, Osaka", "Yodobashi Kyoto"],"texte":"Électronique, appareils photo, jeux, montres ; détaxe.","quartiers":"Yurakucho, Shinjuku, Akihabara, Umeda (Osaka)"},
  {"nom":"Shibuya 109","lieux":["Shibuya 109, Tokyo"],"texte":"Mode jeune et tendances.","quartiers":"Shibuya"},
  {"nom":"Book Off","lieux":["Book Off Koenji, Tokyo", "Book Off Akihabara, Tokyo", "Book Off Namba, Osaka"],"texte":"Livres, mangas, CD et jeux d'occasion à petits prix.","quartiers":"Koenji, Akihabara, et partout"},
 ],
 "astuces":[
  "Détaxe (tax-free, 免税) : à partir de 5 000 yens d'achats dans un même magasin le même jour, sur présentation du passeport. Les règles changent : vérifier sur place (remboursement possible à l'aéroport).",
  "Éditions limitées (personnages, saisons, régions) : les acheter tout de suite, elles ne seront peut-être plus là au retour.",
  "Garder de la place dans les valises… ou faire envoyer une valise de souvenirs à l'aéroport (Hands-Free).",
  "Couteaux et liquides en soute uniquement.",
 ],
}

# Phrases à ajouter au traducteur (thème, fr, ja, romaji)
PHRASES_NV = [
 ("Boissons","De l'eau","水","mizu"),
 ("Boissons","Du thé vert","お茶","o-cha"),
 ("Boissons","Du thé noir","紅茶","kōcha"),
 ("Boissons","Un café","コーヒー","kōhī"),
 ("Boissons","Un café au lait","カフェラテ","kafe rate"),
 ("Boissons","Un chocolat chaud","ココア","kokoa"),
 ("Boissons","Du lait","牛乳","gyūnyū"),
 ("Boissons","Un soda","ソーダ","sōda"),
 ("Boissons","Un jus d'orange","オレンジジュース","orenji jūsu"),
 ("Boissons","Un bubble tea","タピオカミルクティー","tapioka miruku tī"),
 ("Boissons","Une bière","ビール","bīru"),
 ("Boissons","Du vin","ワイン","wain"),
 ("Boissons","Sans glace, s'il vous plaît","氷なしでお願いします","kōri nashi de onegaishimasu"),
 ("Boissons","Chaud / froid","ホット / アイス","hotto / aisu"),
 ("Transports","La carte IC est-elle acceptée ?","ICカードは使えますか？","ai-shī kādo wa tsukaemasu ka ?"),
 ("Shopping","Avez-vous une autre couleur ?","他の色はありますか？","hoka no iro wa arimasu ka ?"),
 ("Urgences","Appelez un médecin, s'il vous plaît","医者を呼んでください","isha o yonde kudasai"),
 ("Urgences","Est-ce que vous parlez anglais ?","英語は大丈夫ですか？","eigo wa daijōbu desu ka ?"),
 ("Restaurant","C'est délicieux !","おいしい！","oishii !"),
]

# Quartiers où loger (fiche hébergement de l'étape) — choisis pour une famille avec une enfant de 11 ans
LOGER = {
 "tokyo":[
  {"nom":"Gare de Tokyo / Ginza","pour":"Idéal pour les Shinkansen et l'arrivée de Haneda, rues larges et calmes le soir.","attention":"Hôtels plus chers ; peu animé le dimanche soir dans le quartier d'affaires."},
  {"nom":"Ueno","pour":"Bon rapport qualité-prix, parc et musées, accès direct à Narita (Skyliner) et aux Shinkansen.","attention":"Quelques rues de bars autour de la gare."},
  {"nom":"Asakusa","pour":"Ambiance traditionnelle, Senso-ji à pied, ryokan familiaux.","attention":"Un peu excentré à l'ouest (Shibuya, Shinjuku ~35-40 min)."},
  {"nom":"Shinjuku","pour":"Énorme gare, tout à proximité, départs vers le Fuji et Hakone.","attention":"Très fréquenté ; éviter Kabukicho, préférer le côté sud ou ouest de la gare."},
  {"nom":"Shibuya","pour":"Vivant, proche de Harajuku et des boutiques.","attention":"Bruyant et dense le soir ; chambres petites."},
  {"nom":"Yanaka / Nakameguro / Kagurazaka","pour":"Quartiers calmes et charmants pour vivre comme les habitants.","attention":"Moins d'hôtels, correspondances plus nombreuses."},
 ],
 "kyoto":[
  {"nom":"Autour de la gare de Kyoto","pour":"Pratique avec les valises, Shinkansen, bus et Haruka pour Kansai.","attention":"Moins de charme le soir."},
  {"nom":"Shijo / Kawaramachi","pour":"Centre animé, Nishiki et Gion à pied, nombreux restaurants.","attention":"Bus souvent bondés aux heures de pointe."},
  {"nom":"Gion / Higashiyama","pour":"Ruelles traditionnelles, Kiyomizu et Yasaka à pied tôt le matin.","attention":"Plus cher ; loin des gares (taxi pour les valises)."},
 ],
 "osaka":[
  {"nom":"Namba / Shinsaibashi","pour":"Dotonbori et la vie nocturne à pied, train direct pour Kansai et Nara.","attention":"Animé tard le soir."},
  {"nom":"Umeda","pour":"Grande gare, trains vers Kyoto, Kobe et USJ, grands magasins.","attention":"Gare immense, difficile à s'y retrouver au début."},
  {"nom":"Shin-Osaka","pour":"Shinkansen sur place : utile pour une seule nuit ou un départ tôt.","attention":"Peu d'intérêt le soir."},
 ],
 "hiroshima":[
  {"nom":"Autour de la gare","pour":"Shinkansen et train pour Miyajima.","attention":"Le parc de la Paix est à 15-20 min en tram."},
  {"nom":"Hondori / parc de la Paix","pour":"Centre piéton, okonomiyaki et mémorial à pied.","attention":"Valises : tram ou taxi depuis la gare."},
 ],
 "nagoya":[
  {"nom":"Gare de Nagoya","pour":"Shinkansen, métro pour le parc Ghibli, train pour le Nakasendo.","attention":"Quartier d'affaires."},
  {"nom":"Sakae","pour":"Centre animé, Oasis 21, restaurants.","attention":"Métro depuis la gare (~5 min)."},
 ],
}

# Remarques de saison pour un voyage en juin (affichées dans la fiche)
SAISON = {
 "kyoto-kurama-kibune":"Juin : saison des kawadoko, repas sur des plateformes au-dessus de la rivière à Kibune (en général de mai à septembre) ; réserver, et prévoir un budget repas élevé.",
 "kyoto-ohara":"Juin : hortensias au Sanzen-in et fraîcheur de la montagne.",
 "kawaguchiko-chureito":"Juin = saison des pluies (tsuyu) : le Fuji est souvent caché par les nuages. Regarder la météo et les webcams la veille, et garder une solution de repli.",
 "kawaguchiko-lac":"Juin : Fuji souvent dans les nuages ; les matins sont en général plus dégagés.",
 "kawaguchiko-onsen":"Juin : Fuji souvent dans les nuages ; réserver un bain au lever du jour maximise les chances de le voir.",
 "kawaguchiko-panoramique":"Juin : vue sur le Fuji incertaine (saison des pluies) ; monter tôt le matin.",
 "kawaguchiko-yamanaka":"Juin : Fuji souvent caché ; la balade autour du lac reste agréable.",
 "kamakura-meigetsuin":"Juin, c'est la pleine saison des hortensias : le meilleur moment… et le plus fréquenté.",
 "kamakura-hasedera":"Juin : sentier des hortensias (souvent un ticket horaire à prendre sur place, files d'attente).",
 "tokyo-nakameguro":"Les cerisiers du canal fleurissent fin mars : en juin, c'est une balade verte et tranquille.",
 "hitachi-seaside":"Les célèbres némophiles bleues fleurissent fin avril–début mai, les kochias rouges en octobre : en juin, autres fleurs de saison (vérifier le calendrier du parc).",
 "kyoto-ginkakuji":"Juin : lucioles possibles le long du chemin de la Philosophie à la nuit tombée (début à mi-juin).",
 "kyoto-pontocho":"Juin : terrasses kawayuka ouvertes au-dessus de la rivière (du 1er mai au 30 septembre).",
 "okunoshima-lapins":"En été, les lapins se cachent à l'ombre aux heures chaudes : venir le matin.",
 "nakasendo-rando":"Juin : sentier humide et glissant après la pluie ; bonnes chaussures et K-way.",
}

# Accès aux sites éloignés du centre (gare principale de la ville → entrée) : durée (h) et itinéraire,
# affichés dans les horaires du jour avant la visite (au lieu d'un temps libre sans explication)
ACCES_ACT = {
 "nagoya-ghibli":(0.75,"Gare de Nagoya → métro Higashiyama jusqu'à Fujigaoka (~25 min), puis Linimo jusqu'à Ai-Chikyuhaku-Kinen-Koen (~13 min) ; entrée à quelques minutes à pied."),
 "nagoya-auto":(0.75,"Métro Higashiyama jusqu'à Fujigaoka, puis Linimo jusqu'à Geidai-dori (~5 min à pied)."),
 "nagoya-legoland":(0.5,"Gare de Nagoya → Aonami Line jusqu'à Kinjo-futo (~25 min)."),
 "nagoya-scmaglev":(0.5,"Gare de Nagoya → Aonami Line jusqu'à Kinjo-futo (~25 min)."),
 "osaka-usj":(0.5,"JR Osaka Loop Line jusqu'à Nishikujo, puis JR Yumesaki Line jusqu'à Universal City (~15 min)."),
 "osaka-kaiyukan":(0.4,"Métro Chuo jusqu'à Osakako, puis 5 min à pied."),
 "osaka-tempozan":(0.4,"Métro Chuo jusqu'à Osakako, puis 5 min à pied."),
 "osaka-cupnoodles":(0.5,"Hankyu Takarazuka Line depuis Umeda jusqu'à Ikeda (~25 min), puis 5 min à pied."),
 "tokyo-disneyland":(0.75,"JR Keiyo Line depuis Tokyo jusqu'à Maihama (~15 min, mais quai très loin dans la gare de Tokyo : compter 10 min de marche)."),
 "tokyo-disneysea":(0.85,"JR Keiyo Line jusqu'à Maihama, puis Disney Resort Line jusqu'à Tokyo DisneySea Station."),
 "tokyo-ghibli":(0.75,"JR Chuo Line depuis Shinjuku jusqu'à Mitaka (~20 min), puis bus jaune du musée (~5 min) ou 15 min à pied le long du canal."),
 "tokyo-harrypotter":(0.75,"Seibu Ikebukuro Line depuis Ikebukuro jusqu'à Toshimaen (~15 min), puis 2 min à pied."),
 "tokyo-teamlab-planets":(0.5,"Métro Yurakucho ou Yurikamome jusqu'à Shin-Toyosu, puis 1 min à pied."),
 "tokyo-odaiba":(0.5,"Yurikamome depuis Shimbashi (vue sur le Rainbow Bridge) jusqu'à Odaiba-kaihinkoen."),
 "tokyo-miraikan":(0.5,"Yurikamome depuis Shimbashi jusqu'à Telecom Center (~20 min)."),
 "kyoto-fushimi":(0.25,"JR Nara Line depuis la gare de Kyoto jusqu'à Inari (~5 min), l'entrée est en face."),
 "kyoto-arashiyama":(0.5,"JR Sagano Line depuis la gare de Kyoto jusqu'à Saga-Arashiyama (~15 min)."),
 "kyoto-kinkakuji":(0.6,"Bus 101 ou 205 depuis la gare de Kyoto (~40 min), ou métro jusqu'à Kitaoji puis taxi."),
 "kyoto-kurama-kibune":(0.75,"Keihan jusqu'à Demachiyanagi, puis train Eizan jusqu'à Kibuneguchi ou Kurama (~30 min)."),
 "kyoto-ohara":(1.0,"Bus Kyoto 17 depuis la gare de Kyoto (~1 h), arrêt Ohara."),
 "kyoto-daigoji":(0.5,"Métro Tozai jusqu'à Daigo, puis 15 min à pied."),
 "kyoto-otagi":(0.75,"JR jusqu'à Saga-Arashiyama, puis bus Kyoto 62/72 jusqu'à Otagi-dera-mae."),
 "kyoto-yoshimine":(1.0,"Hankyu jusqu'à Higashi-Muko, puis bus 66 jusqu'à Yoshimine-dera (montée à pied)."),
 "kyoto-railway":(0.25,"15 min à pied depuis la gare de Kyoto, ou bus 86/88."),
 "kyoto-toei":(0.4,"JR Sagano Line jusqu'à Uzumasa (~10 min), puis 5 min à pied."),
 "kawaguchiko-fujiq":(0.15,"Fujikyu Line jusqu'à Fujikyu-Highland (une gare depuis Kawaguchiko)."),
 "kawaguchiko-chureito":(0.3,"Fujikyu Line jusqu'à Shimoyoshida, puis 400 marches."),
 "hiroshima-mitaki":(0.4,"JR Kabe Line jusqu'à Mitaki (~10 min), puis 15 min de montée."),
}

# Horaires d'ouverture habituels en juin (heure du Japon) : (ouverture, fermeture, jours de fermeture 1 = lundi … 7 = dimanche, remarque)
# Indicatifs, vérifiés chaque mois ; le planning évite les jours de fermeture et place la visite pendant l'ouverture.
HORAIRES = {
 # Kyoto
 "kyoto-kinkakuji":("09:00","17:00",[],""), "kyoto-ginkakuji":("08:30","17:00",[],""), "kyoto-kiyomizu":("06:00","18:00",[],""),
 "kyoto-nijo":("08:45","16:00",[],"Dernière entrée 16 h, fermeture 17 h."), "kyoto-nishiki":("09:30","17:30",[3],"Selon les boutiques ; une partie ferme le mercredi (et le dimanche)."),
 "kyoto-monkey":("09:00","16:00",[],"Dernière entrée 16 h."), "kyoto-railway":("10:00","17:00",[3],""), "kyoto-manga":("10:30","17:30",[3],""),
 "kyoto-toei":("09:00","17:00",[],""), "kyoto-sanjusangendo":("08:30","17:00",[],""), "kyoto-ryoanji":("08:00","17:00",[],""),
 "kyoto-toji":("08:00","17:00",[],""), "kyoto-heian":("08:30","17:30",[],"Jardin payant ; sanctuaire ouvert plus tôt."), "kyoto-tower":("10:00","21:00",[],""),
 "kyoto-palais":("09:00","17:00",[1],""), "kyoto-kenninji":("10:00","17:00",[],""), "kyoto-daigoji":("09:00","17:00",[],""),
 "kyoto-otagi":("08:00","17:00",[],""), "kyoto-adashino":("09:00","16:30",[],""), "kyoto-ohara":("09:00","17:00",[],""),
 "kyoto-shorenin":("09:00","17:00",[],""), "kyoto-ninnaji":("09:00","17:00",[],""), "kyoto-kamigamo":("08:00","17:00",[],""),
 "kyoto-murinan":("09:00","17:00",[],""), "kyoto-kurama-kibune":("09:00","17:00",[],"Temple de Kurama jusqu'à 16 h 15."),
 "kyoto-yoshimine":("08:30","17:00",[],""), "kyoto-poterie":("10:00","17:00",[],"Sur réservation."), "kyoto-gion":("10:00","22:00",[],"Plus beau en fin de journée."),
 # Nara, Uji, Himeji, Kobe
 "nara-todaiji":("07:30","17:30",[],""), "nara-kasuga":("06:30","17:30",[],""), "nara-kofukuji":("09:00","17:00",[],""),
 "nara-isuien":("09:30","16:30",[2],""), "nara-naramachi":("10:00","17:00",[],""), "nara-parc":("07:00","18:00",[],""),
 "uji-byodoin":("08:30","17:30",[],""), "uji-nintendo":("10:00","18:00",[2],"Sur réservation (tirage au sort)."),
 "himeji-chateau":("09:00","17:00",[],"Dernière entrée 16 h."), "kobe-kitano":("09:00","18:00",[],""), "kobe-boeuf":("11:30","21:30",[],"Pause l'après-midi dans beaucoup de restaurants : déjeuner ou dîner."),
 # Osaka
 "osaka-chateau":("09:00","17:00",[],"Dernière entrée 16 h 30."), "osaka-kaiyukan":("10:00","20:00",[],""), "osaka-umeda-sky":("09:30","22:30",[],""),
 "osaka-kuromon":("09:00","17:00",[],"Plus animé le matin ; beaucoup d'étals ferment tôt."), "osaka-cupnoodles":("09:30","16:30",[2],""),
 "osaka-usj":("09:00","21:00",[],"Horaires variables selon les jours."), "osaka-sumiyoshi":("06:00","17:00",[],""), "osaka-abeno":("09:00","22:00",[],""),
 "osaka-histoire":("09:30","17:00",[2],""), "osaka-habitat":("10:00","17:00",[2],""), "osaka-shitennoji":("08:30","16:30",[],""),
 "osaka-tempozan":("10:00","22:00",[],""), "osaka-denden":("11:00","20:00",[],""),
 # Hiroshima, Miyajima, Naoshima
 "hiroshima-memorial":("07:30","19:00",[],"Musée ; parc ouvert en permanence."), "hiroshima-chateau":("09:00","18:00",[],""), "hiroshima-shukkeien":("09:00","18:00",[],""),
 "miyajima-itsukushima":("06:30","18:00",[],""), "miyajima-misen":("09:00","17:00",[],"Téléphérique."),
 "naoshima-chichu":("10:00","18:00",[1],"Billet horaire à réserver."), "naoshima-benesse":("08:00","21:00",[],""), "naoshima-honmura":("10:00","16:30",[1],""), "naoshima-ando":("10:00","16:30",[1],""),
 # Tokyo
 "tokyo-sensoji":("06:00","17:00",[],"Pavillon principal ; l'allée Nakamise ferme vers 19 h."), "tokyo-skytree":("10:00","21:00",[],""), "tokyo-shibuyasky":("10:00","22:30",[],"Billet horaire."),
 "tokyo-teamlab-planets":("09:00","22:00",[],"Billet horaire."), "tokyo-ghibli":("10:00","18:00",[2],"Billet horaire (entrée à l'heure du billet)."),
 "tokyo-tsukiji":("07:00","14:00",[3,7],"Beaucoup de boutiques ferment le mercredi et le dimanche."), "tokyo-shinjuku-gyoen":("09:00","18:00",[1],""),
 "tokyo-miraikan":("10:00","17:00",[2],""), "tokyo-harrypotter":("08:30","22:00",[],"Billet horaire."), "tokyo-disneyland":("09:00","21:00",[],""), "tokyo-disneysea":("09:00","21:00",[],""),
 "tokyo-jardins-est":("09:00","17:00",[1,5],""), "tokyo-mairie":("09:30","22:00",[],""), "tokyo-tower":("09:00","22:30",[],""),
 "tokyo-kappabashi":("10:00","17:00",[7],"Beaucoup de boutiques fermées le dimanche."), "tokyo-ameyoko":("10:00","20:00",[],""), "tokyo-hanayashiki":("10:00","18:00",[],""),
 "tokyo-harajuku":("09:00","20:00",[],""), "tokyo-kiddyland":("11:00","21:00",[],""), "tokyo-akihabara":("11:00","21:00",[],""), "tokyo-pokemon":("10:00","20:00",[],""),
 "tokyo-ueno":("05:00","23:00",[],"Parc ; musées et zoo de 9 h 30 à 17 h, fermés le lundi."), "tokyo-roppongi":("10:00","22:00",[],""),
 # Kamakura
 "kamakura-daibutsu":("08:00","17:30",[],""), "kamakura-hasedera":("08:00","17:00",[],""), "kamakura-hokokuji":("09:00","16:00",[],""),
 "kamakura-tsurugaoka":("06:00","20:00",[],""), "kamakura-meigetsuin":("08:30","17:00",[],"En juin, ouverture plus tôt pour les hortensias."),
 # Nagoya, Fuji, Hakone, autres
 "nagoya-chateau":("09:00","16:30",[],""), "nagoya-ghibli":("09:00","17:00",[2],"Fermé le mardi ; billet daté."), "nagoya-scmaglev":("10:00","17:30",[2],""),
 "nagoya-legoland":("10:00","17:00",[],"Fermé certains jours de semaine : vérifier le calendrier."), "nagoya-toyota-memorial":("09:30","17:00",[1],""), "nagoya-auto":("09:30","17:00",[1],""),
 "nagoya-shirotori":("09:00","17:00",[1],""), "nagoya-osu":("10:00","19:00",[],""),
 "hakone-openair":("09:00","17:00",[],""), "kawaguchiko-fujiq":("09:00","17:00",[],"Horaires variables."), "kawaguchiko-oshino":("09:00","17:00",[],""),
 "kawaguchiko-panoramique":("09:30","17:00",[],""), "nikko-toshogu":("08:00","17:00",[],""), "nikko-kegon":("08:00","17:00",[],""),
 "nagano-zenkoji":("05:30","16:30",[],""), "nagano-singes":("09:00","16:00",[],""), "matsumoto-chateau":("08:30","17:00",[],""),
 "kanazawa-kenrokuen":("07:00","18:00",[],""), "kanazawa-21":("10:00","18:00",[1],""), "kanazawa-omicho":("09:00","17:00",[3],"Une partie des étals ferme le mercredi."),
 "omiya-railway":("10:00","17:00",[2],""), "omiya-bonsai":("09:00","16:30",[4],""), "hitachi-seaside":("09:30","17:00",[2],""),
}
