# -*- coding: utf-8 -*-
"""Recherche des photos (lot « photos de chaque lieu », 29/11/2026).
Pour chaque visite : titre de l'article Wikipédia anglais (PHOTO_EN) et requête Wikimedia Commons (COMMONS).
Quand le lieu est générique ou mal couvert par Wikipédia (kimono, onsen, cafés à thème…), la recherche Commons
passe en premier (COMMONS_DABORD) pour obtenir une photo du lieu précis.
Les photos sont téléchargées par l'appli (licences libres, auteur et licence affichés sous la photo)."""

PHOTO_EN = {
 "tokyo-tocho":"Tokyo Metropolitan Government Building","tokyo-hikarie":"Shibuya Hikarie","tokyo-yebisu":"Yebisu Garden Place","tokyo-palais-visite":"Tokyo Imperial Palace","tokyo-toyosu-thon":"Toyosu Market","tokyo-musee-sumo":"Ryōgoku Kokugikan","osaka-minoh":"Minō Park","kyoto-saihoji":"Saihō-ji (Kyoto)","kyoto-katsura":"Katsura Imperial Villa",
 "osaka-dotonbori":"Dōtonbori","osaka-chateau":"Osaka Castle","osaka-kaiyukan":"Osaka Aquarium Kaiyukan","osaka-usj":"Universal Studios Japan",
 "osaka-shinsekai":"Shinsekai","osaka-kuromon":"Kuromon Market","osaka-umeda-sky":"Umeda Sky Building","osaka-cupnoodles":"Momofuku Ando Instant Ramen Museum",
 "osaka-sumiyoshi":"Sumiyoshi-taisha","kyoto-fushimi":"Fushimi Inari-taisha","kyoto-kinkakuji":"Kinkaku-ji","kyoto-arashiyama":"Arashiyama",
 "kyoto-monkey":"Arashiyama Monkey Park Iwatayama","kyoto-kiyomizu":"Kiyomizu-dera","kyoto-gion":"Gion","kyoto-nishiki":"Nishiki Market",
 "kyoto-ginkakuji":"Ginkaku-ji","kyoto-railway":"Kyoto Railway Museum","kyoto-manga":"Kyoto International Manga Museum","kyoto-toei":"Toei Kyoto Studio Park",
 "kyoto-nijo":"Nijō Castle","nara-parc":"Nara Park","nara-todaiji":"Tōdai-ji","nara-kasuga":"Kasuga-taisha","uji-byodoin":"Byōdō-in",
 "uji-nintendo":"Nintendo Museum","himeji-chateau":"Himeji Castle","hiroshima-memorial":"Hiroshima Peace Memorial","hiroshima-chateau":"Hiroshima Castle",
 "miyajima-itsukushima":"Itsukushima Shrine","miyajima-misen":"Mount Misen","naoshima-chichu":"Chichu Art Museum","naoshima-benesse":"Benesse House",
 "naoshima-honmura":"Art House Project","kanazawa-kenrokuen":"Kenroku-en","kanazawa-higashi":"Higashi Chaya District","kanazawa-21":"21st Century Museum of Contemporary Art, Kanazawa",
 "kanazawa-omicho":"Ōmi-chō Market","kanazawa-ninja":"Myōryū-ji","shirakawago-village":"Shirakawa-gō","takayama-hidanosato":"Hida Folk Village",
 "hakone-openair":"Hakone Open-Air Museum","kawaguchiko-chureito":"Chūreitō","kawaguchiko-lac":"Lake Kawaguchi","kawaguchiko-fujiq":"Fuji-Q Highland",
 "tokyo-sensoji":"Sensō-ji","tokyo-shibuya":"Shibuya Crossing","tokyo-shibuyasky":"Shibuya Scramble Square","tokyo-harajuku":"Takeshita Street",
 "tokyo-teamlab-planets":"teamLab Planets","tokyo-teamlab-borderless":"teamLab Borderless","tokyo-ghibli":"Ghibli Museum","tokyo-harrypotter":"Warner Bros. Studio Tour Tokyo – The Making of Harry Potter",
 "tokyo-disneysea":"Tokyo DisneySea","tokyo-disneyland":"Tokyo Disneyland","tokyo-akihabara":"Akihabara","tokyo-tsukiji":"Tsukiji Outer Market",
 "tokyo-ueno":"Ueno Park","tokyo-skytree":"Tokyo Skytree","tokyo-odaiba":"Odaiba","tokyo-miraikan":"Miraikan","tokyo-shinjuku-gyoen":"Shinjuku Gyoen",
 "tokyo-shinjuku-soir":"Omoide Yokochō","kamakura-daibutsu":"Kōtoku-in","kamakura-hasedera":"Hase-dera (Kamakura)","kamakura-enoshima":"Enoshima",
 "nikko-toshogu":"Nikkō Tōshō-gū","nikko-kegon":"Kegon Falls","nikko-edo":"Edo Wonderland Nikko Edomura","nagoya-ghibli":"Ghibli Park",
 "nagoya-scmaglev":"SCMaglev and Railway Park","nagoya-legoland":"Legoland Japan Resort","nagoya-chateau":"Nagoya Castle","nagoya-osu":"Ōsu Kannon",
 "nagoya-atsuta":"Atsuta Shrine","nagano-zenkoji":"Zenkō-ji","nagano-singes":"Jigokudani Monkey Park","nagano-togakushi":"Togakushi Shrine",
 "matsumoto-chateau":"Matsumoto Castle","kobe-boeuf":"Kobe beef","kobe-harborland":"Kobe Harborland","kobe-kitano":"Kitano-chō",
 "kobe-animal":"Kobe Animal Kingdom","koyasan-okunoin":"Okunoin","koyasan-kongobuji":"Kongōbu-ji","yokohama-cupnoodles":"Cupnoodles Museum",
 "yokohama-chinatown":"Yokohama Chinatown","yokohama-minatomirai":"Minato Mirai 21","kawagoe-vieille-ville":"Kawagoe, Saitama","hitachi-seaside":"Hitachi Seaside Park",
 "kyoto-ryoanji":"Ryōan-ji","kyoto-yasaka":"Yasaka Shrine","kyoto-sanjusangendo":"Sanjūsangen-dō","kyoto-pontocho":"Pontochō","kyoto-palais":"Kyoto Imperial Palace",
 "kyoto-toji":"Tō-ji","kyoto-tower":"Kyoto Tower","kyoto-heian":"Heian Shrine","kyoto-otagi":"Otagi Nenbutsu-ji","kyoto-adashino":"Adashino Nenbutsu-ji",
 "kyoto-kamigamo":"Kamigamo Shrine","kyoto-shorenin":"Shōren-in","kyoto-ohara":"Sanzen-in","kyoto-murinan":"Murin-an","kyoto-ninnaji":"Ninna-ji",
 "kyoto-kurama-kibune":"Kifune Shrine","kyoto-kenninji":"Kennin-ji","kyoto-daigoji":"Daigo-ji","kyoto-yoshimine":"Yoshimine-dera",
 "nara-kofukuji":"Kōfuku-ji","nara-naramachi":"Naramachi","nara-isuien":"Isui-en","osaka-tempozan":"Tempozan Ferris Wheel","osaka-habitat":"Osaka Museum of Housing and Living",
 "osaka-shitennoji":"Shitennō-ji","osaka-tenjinbashi":"Tenjinbashisuji","osaka-shinsaibashi":"Shinsaibashi","osaka-amerikamura":"Amerika-mura",
 "osaka-denden":"Den Den Town","osaka-abeno":"Abeno Harukas","osaka-histoire":"Osaka Museum of History","arima-onsen":"Arima Onsen",
 "hiroshima-shukkeien":"Shukkei-en","hiroshima-mitaki":"Mitaki-dera","okunoshima-lapins":"Ōkunoshima","kawaguchiko-oshino":"Oshino Hakkai",
 "kawaguchiko-yamanaka":"Lake Yamanaka","kawaguchiko-kitaguchi":"Kitaguchi Hongū Fuji Sengen Jinja","tokyo-mairie":"Tokyo Metropolitan Government Building",
 "tokyo-jardins-est":"East Gardens of the Imperial Palace","tokyo-yanaka":"Yanaka, Taitō","tokyo-ameyoko":"Ameya-Yokochō","tokyo-kappabashi":"Kappabashi-dori",
 "tokyo-hanayashiki":"Hanayashiki","tokyo-imado":"Imado Shrine","tokyo-shimokitazawa":"Shimokitazawa","tokyo-koenji":"Kōenji","tokyo-kagurazaka":"Kagurazaka",
 "tokyo-nakameguro":"Nakameguro","tokyo-omotesando":"Omotesandō","tokyo-roppongi":"Roppongi Hills","tokyo-tower":"Tokyo Tower","tokyo-kiddyland":"Kiddy Land",
 "tokyo-ginza":"Ginza","kamakura-hokokuji":"Hōkoku-ji (Kamakura)","kamakura-tsurugaoka":"Tsurugaoka Hachimangū","kamakura-meigetsuin":"Meigetsu-in",
 "kamakura-enoden":"Enoshima Electric Railway","nagoya-toyota-memorial":"Toyota Commemorative Museum of Industry and Technology","nagoya-mirai":"Oasis 21",
 "nagoya-shirotori":"Shirotori Garden","nagoya-tsuruma":"Tsuruma Park","nagoya-auto":"Toyota Automobile Museum","nakasendo-rando":"Tsumago-juku",
 "omiya-railway":"Railway Museum (Saitama)","omiya-bonsai":"Omiya Bonsai Art Museum","omiya-hikawa":"Hikawa Shrine","naoshima-ando":"Ando Museum",
 "kinosaki-bains":"Kinosaki, Hyōgo",
}

# Requête Commons précise (sinon : titre anglais + ville)
COMMONS = {
 "kyoto-kimono":"Kimono rental Higashiyama Kyoto","kyoto-the":"Japanese tea ceremony Kyoto","uji-matcha":"Byodoin Omotesando Uji tea shop",
 "hiroshima-okonomiyaki":"Okonomimura Hiroshima","takayama-sanmachi":"Sanmachi Suji Takayama","takayama-marche":"Miyagawa morning market Takayama",
 "hakone-boucle":"Lake Ashi sightseeing cruise Hakone","hakone-onsen":"Hakone Yumoto onsen","tokyo-pokemon":"Pokemon Center Mega Tokyo",
 "tokyo-sumo":"Sumo stable morning practice","tokyo-cuisine":"Japanese cooking class","matsumoto-nakamachi":"Nakamachi street Matsumoto",
 "kobe-boeuf":"Kobe beef teppanyaki","tokyo-pokemon-cafe":"Pokemon Cafe Nihonbashi","osaka-pokemon-cafe":"Pokemon Center Osaka Shinsaibashi",
 "tokyo-kirby-cafe":"Tokyo Solamachi","hiroshima-pokemon":"Pokemon Center Hiroshima","kawaguchiko-onsen":"Kawaguchiko onsen Mount Fuji view",
 "tokyo-croisiere":"Tokyo water bus Sumida River Asakusa","kyoto-velo":"Kamo River Demachiyanagi stepping stones","kyoto-poterie":"Kiyomizu-yaki pottery Kyoto",
 "kyoto-kurama-kibune":"Kifune shrine lanterns stairs","kyoto-ohara":"Sanzen-in Ohara moss garden","naoshima-jardin":"Benesse House outdoor sculpture Naoshima",
 "naoshima-haisha":"Haisha Naoshima Shinro Ohtake","tokyo-asakusa-terrasse":"Asakusa Culture Tourist Information Center","miyajima-momiji":"Momiji manju",
 "okunoshima-lapins":"Okunoshima rabbits","nara-parc":"Nara Park deer","kyoto-monkey":"Iwatayama Monkey Park","kawaguchiko-panoramique":"Kachi Kachi Ropeway Mount Fuji",
 "kamakura-komachi":"Komachi-dori Kamakura","tokyo-harajuku":"Takeshita Street Harajuku","kinosaki-bains":"Kinosaki Onsen canal yukata",
 "arima-onsen":"Arima Onsen street","nakasendo-rando":"Nakasendo trail Magome Tsumago","kawagoe-vieille-ville":"Kawagoe Kurazukuri street",
 "kobe-harborland":"Kobe Harborland Mosaic","nagoya-ghibli":"Ghibli Park Nagakute","tokyo-shinjuku-soir":"Omoide Yokocho Shinjuku night",
 "tokyo-shibuyasky":"Shibuya Sky observation deck","nagano-togakushi":"Togakushi shrine cedar avenue","kanazawa-ninja":"Myoryuji Kanazawa",
}
COMMONS_DABORD = {"kyoto-kimono","kyoto-the","uji-matcha","hiroshima-okonomiyaki","takayama-sanmachi","takayama-marche","hakone-boucle",
 "hakone-onsen","tokyo-pokemon","tokyo-sumo","tokyo-cuisine","matsumoto-nakamachi","kobe-boeuf","tokyo-pokemon-cafe","osaka-pokemon-cafe",
 "tokyo-kirby-cafe","hiroshima-pokemon","kawaguchiko-onsen","tokyo-croisiere","kyoto-velo","kyoto-poterie","naoshima-jardin","naoshima-haisha",
 "miyajima-momiji","okunoshima-lapins","nara-parc","kawaguchiko-panoramique","kamakura-komachi","kinosaki-bains","arima-onsen","nakasendo-rando",
 "kawagoe-vieille-ville","tokyo-shibuyasky","kyoto-kurama-kibune"}

# Villes : terme Commons quand Wikipédia ne suffit pas
COMMONS_VILLES = {"nakasendo":"Tsumago-juku","okunoshima":"Okunoshima island","kinosaki":"Kinosaki Onsen canal","arima":"Arima Onsen",
 "omiya":"Hikawa Shrine Omiya","hitachi":"Hitachi Seaside Park"}
