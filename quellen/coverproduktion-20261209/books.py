# slug: dict(bbox, places[(label, osm name)], regions[(label,lon,lat)], main(label,lon,lat), paras[3])
B={}
def add(slug,bbox,places,regions,paras): B[slug]=dict(bbox=bbox,places=places,regions=regions,paras=paras)
add('revier-lykien-und-zypern-alanya-bis-iskenderun',(31.2,36.0,36.5,37.15),
 [('Alanya','Alanya'),('Anamur','Anamur'),('Mersin','Mersin'),('Karataş','Karataş'),('İskenderun','İskenderun')],
 [('Kilikien',34.0,37.0),('Golf von İskenderun',35.75,36.62),('Mittelmeer',33.4,36.15)],
 ['Der Band beginnt östlich von Antalya bei Side und Manavgat und folgt der Ostküste des Golfs von Antalya nach Alanya und Gazipaşa.|'
  'Weiter geht es an der kilikischen Küste mit Anamur, Bozyazı, Aydıncık, Taşucu, Kızkalesi, Erdemli und Kumkuyu bis Mersin mit Marina und Handelshafen.|'
  'Den Abschluss bilden Karataş, Yumurtalık, İskenderun und Arsuz im Golf von İskenderun, der Band endet an der syrischen Grenze; Syrien steht im Band Ägypten und Levante.'])
add('revier-lykien-und-zypern-finike-bis-antalya',(29.9,36.1,31.0,37.1),
 [('Finike','Finike'),('Adrasan','Adrasan'),('Çıralı','Çıralı'),('Kemer','Kemer'),('Antalya','Antalya')],
 [('Golf von Antalya',30.55,36.45),('Kap Gelidonya',30.2,36.14)],
 ['Der Band umfasst den Golf von Finike, Kap Gelidonya und die Westküste des Golfs von Antalya. Westlicher Ausgangspunkt ist Finike.|'
  'An der Küste folgen Kumluca und Karaöz, Adrasan, Suluada, Çineviz, Olympos und Çıralı, Phaselis und Kemer.|'
  'Der Band endet in Antalya mit der Marina und dem Hafen der Altstadt Kaleiçi; die Küste östlich von Antalya behandelt der Folgeband.'])
add('revier-lykien-und-zypern-marmaris-bis-fethiye',(27.85,36.45,29.3,37.1),
 [('Marmaris','Marmaris'),('Ekincik','Ekincik'),('Dalyan','Dalyan'),('Göcek','Göcek'),('Fethiye','Fethiye')],
 [('Golf von Fethiye',29.0,36.52),('Bozburun-Halbinsel',27.98,36.62)],
 ['Der Band beginnt am Alobi Burnu, wo die Türkische Ägäis in die Lykische Küste übergeht, und führt an der Ostseite der Bozburun-Halbinsel in die Bucht von Marmaris mit Turunç, Kumlubük, Çiftlik, Marmaris und İçmeler.|'
  'Von dort geht es über Ekincik und das Delta von Dalyan mit Kaunos, Baba Adası und Kurşunlu in den Golf von Fethiye.|'
  'Göcek, Skopea Limanı mit den Zwölf Inseln und Fethiye bilden den Abschluss; Gemiler Adası und Ölüdeniz stehen im Folgeband.'])
add('revier-lykien-und-zypern-oeluedeniz-bis-kekova',(28.95,35.95,30.2,36.8),
 [('Ölüdeniz','Ölüdeniz'),('Kalkan','Kalkan'),('Kaş','Kaş'),('Üçağız','Üçağız'),('Demre','Demre')],
 [('Kekova',29.9,36.07),('Kastellorizo',29.55,35.99)],
 ['Der Band behandelt die Lykische Küste von Gemiler Adası und Ölüdeniz im Westen bis Demre (Çayağzı) im Osten.|'
  'Dazwischen liegen Kalkan, Kaş mit Stadthafen und Marina, die Bucht von Kaş mit Liman Ağzı und das Seegebiet von Kekova mit Üçağız, Kaleköy (Simena) und Gökkaya Limanı.|'
  'Von Kaş führt der Übergang nach Kastellorizo; die Insel selbst steht im Band Südägäis.'])
add('revier-lykien-und-zypern-zypern',(32.2,34.5,34.75,35.8),
 [('Paphos','Paphos'),('Limassol','Limassol'),('Larnaca','Larnaca'),('Famagusta','Famagusta'),('Kyrenia','Kyrenia')],
 [('Zypern',33.25,35.05),('Akrotiri',32.9,34.42),('Karpaz',34.35,35.7)],
 ['Der Band umfasst ganz Zypern rund um die Insel: die Republik Zypern, die britischen Hoheitsgebiete Akrotiri und Dhekelia und den türkisch verwalteten Norden.|'
  'An der Westküste liegen Latsi, Polis, Agios Georgios Pegeias und Paphos, im Süden Limassol, St Raphael Marina, Zygi und Larnaca.|'
  'Im Osten und Norden folgen Agia Napa, Protaras, Kap Greco, Famagusta, Karpaz Gate Marina, Kyrenia und die Morphou-Bucht. Einreise und Wechsel zwischen den Landesteilen sind in den Reviergrundlagen der Serie behandelt.'])
add('revier-marmarameer-grundlagen',(25.95,39.9,29.95,41.35),
 [('Çanakkale','Çanakkale'),('Gelibolu','Gelibolu'),('Tekirdağ','Tekirdağ'),('Bandırma','Bandırma'),('İstanbul','İstanbul')],
 [('Marmarameer',28.1,40.72),('Dardanellen',26.55,39.97),('Bosporus',29.55,41.25)],
 ['Der Band behandelt die Grundlagen für das ganze Marmarameer: die Durchfahrt der Dardanellen und des Bosporus, die Verkehrstrennung und die Meldepflichten gegenüber den Verkehrszentralen Çanakkale und İstanbul.|'
  'Dazu kommen Strömung, Wind und Wetter im Binnenmeer zwischen beiden Meerengen sowie der Funk.|'
  'Ein- und Ausklarieren, das Transitlog und die Formalitäten schließen den Band ab. Die Häfen und Ankerplätze des Marmarameers beschreiben die Bände 2 bis 5.'])
add('revier-marmarameer-suedkueste-und-marmara-inseln',(26.5,40.15,28.4,40.85),
 [('Lapseki','Lapseki'),('Karabiga','Karabiga'),('Erdek','Erdek'),('Bandırma','Bandırma'),('Marmara','Marmara')],
 [('Marmara-Inseln',27.45,40.67),('Kapıdağ',27.85,40.56)],
 ['Der Band behandelt die Südküste des Marmarameers von Lapseki bis Bandırma. Im Westen schließen die Dardanellen mit Lapseki und Gelibolu an, die zum Band Golf von Edremit bis zu den Dardanellen der Türkischen Ägäis gehören.|'
  'Es folgen Çardak, Kemer, Değirmencik und Karabiga sowie die Kapıdağ-Halbinsel mit Erdek.|'
  'Vorgelagert liegen die Marmara-Inseln Marmara, Avşa, Paşalimanı und Ekinlik. Mudanya und der Golf von Gemlik stehen im Band Östliches Marmarameer.'])
add('revier-marmarameer-thrakische-kueste',(26.95,40.45,28.95,41.2),
 [('Şarköy','Şarköy'),('Tekirdağ','Tekirdağ'),('Marmara Ereğlisi','Marmara Ereğlisi'),('Silivri','Silivri'),('Büyükçekmece','Büyükçekmece')],
 [('Marmarameer',27.9,40.65),('Thrakien',27.4,41.12)],
 ['Der Band behandelt die Nordküste des Marmarameers von Şarköy bis Avcılar. Der Golf von Saros und die Halbinsel Gelibolu gehören zum Band Golf von Edremit bis zu den Dardanellen der Türkischen Ägäis.|'
  'Die Küste führt über Mürefte, Hoşköy und Kumbağ nach Tekirdağ mit Altem Hafen und Yachthafen, weiter über Kanlı Liman nach Marmara Ereğlisi und Silivri.|'
  'Den Abschluss bilden Büyükçekmece, Avcılar und die Marinas im Westen von Istanbul; ab Küçükçekmece beginnt der Band Istanbul, Bosporus und Prinzeninseln.'])
add('revier-marmarameer-istanbul-bosporus-und-prinzeninseln',(28.7,40.75,29.4,41.3),
 [('Yenikapı','Yenikapı'),('Beykoz','Beykoz'),('Tarabya','Tarabya'),('Kalamış','Kalamış'),('Büyükada','Büyükada')],
 [('Bosporus',29.12,41.22),('Goldenes Horn',28.88,41.12),('Prinzeninseln',29.2,40.78)],
 ['Der Band behandelt Istanbul vom Küçükçekmece-See über Ataköy, Yeşilköy und die Altstadt mit Yenikapı, dem Goldenen Horn und Karaköy bis in den Bosporus.|'
  'Der Bosporus ist bis Tarabya und Beykoz Teil des Reviers, das Schwarze Meer nicht. Auf der asiatischen Seite folgen Moda, Kalamış mit Fenerbahçe, Küçükyalı und İdealtepe bis Pendik.|'
  'Vorgelagert liegen die Prinzeninseln Kınalıada, Burgazada, Heybeliada und Büyükada. Pendik und Tuzla stehen im Band Östliches Marmarameer.'])
add('revier-marmarameer-oestliches-marmarameer',(28.2,40.25,30.1,41.0),
 [('Pendik','Pendik'),('Yalova','Yalova'),('Armutlu','Armutlu'),('Gemlik','Gemlik'),('Mudanya','Mudanya')],
 [('Golf von İzmit',29.6,40.68),('Golf von Gemlik',28.95,40.35),('Marmarameer',28.75,40.88)],
 ['Der Band behandelt das östliche Marmarameer von Pendik und Tuzla aus. Der Golf von İzmit mit Darıca, Hereke, Gölcük und Karamürsel ist ganz enthalten.|'
  'Auf der Südseite folgen Yalova, Çınarcık, Esenköy und die Armutlu-Halbinsel mit Armutlu und Fıstıklı.|'
  'Der Golf von Gemlik mit Gemlik und Kumla und der Küstenabschnitt bis Mudanya und Zeytinbağı bilden den Abschluss.'])
add('revier-tuerkische-aegaeis-bodrum-halbinsel-und-golf-von-guelluek',(26.95,36.9,27.85,37.5),
 [('Bodrum','Bodrum'),('Turgutreis','Turgutreis'),('Yalıkavak','Yalıkavak'),('Güllük','Güllük'),('Didim','Didim')],
 [('Golf von Güllük',27.43,37.18),('Bodrum-Halbinsel',27.25,37.07)],
 ['Der Band umfasst die Bodrum-Halbinsel rundum: Bodrum mit Milta Marina und Stadthafen, Gümbet, Bitez, Turgutreis, Gümüşlük, Yalıkavak, Gündoğan, Türkbükü und Torba.|'
  'Dazu kommt der Golf von Güllük mit Güllük, Iasos sowie Kuyucak und Kazıklı.|'
  'Im Norden endet der Band in Didim; die Straße von Samos steht im Folgeband. Der Golf von Gökova östlich von Bodrum gehört zum Vorband.'])
add('revier-tuerkische-aegaeis-bozburun-halbinsel-und-datca',(27.25,36.45,28.4,36.95),
 [('Knidos','Knidos'),('Datça','Datça'),('Hisarönü','Hisarönü'),('Selimiye','Selimiye'),('Bozburun','Bozburun')],
 [('Datça-Halbinsel',27.55,36.78),('Golf von Hisarönü',27.85,36.63),('Bozburun-Halbinsel',28.05,36.59)],
 ['Der Band behandelt die Westseite der Bozburun-Halbinsel mit Bozukkale, Serçe Limanı, Söğüt, Bozburun und Selimiye. Östliche Grenze ist der Alobi Burnu, an den die Lykische Küste anschließt.|'
  'Es folgen der Golf von Hisarönü (Golf von Symi) mit Orhaniye, Keçi Bükü und Hisarönü sowie die Datça-Halbinsel mit Datça, Körmen, Palamutbükü und Knidos.|'
  'Die Nordküste der Datça-Halbinsel behandelt der Band Golf von Gökova.'])
add('revier-tuerkische-aegaeis-golf-von-edremit-bis-zu-den-dardanellen',(25.6,39.4,27.1,40.85),
 [('Altınoluk','Altınoluk'),('Assos','Assos'),('Bozcaada','Bozcaada'),('Gökçeada','Gökçeada'),('Enez','Enez')],
 [('Golf von Edremit',26.88,39.5),('Golf von Saros',26.45,40.55),('Dardanellen',26.3,40.05)],
 ['Der Band beginnt im Süden im Golf von Edremit mit Burhaniye, Ören, Akçay, Altınoluk und Küçükkuyu und führt an der Südküste der Troas mit Assos und Babakale entlang.|'
  'Die Inseln Bozcaada und Gökçeada mit Kuzu Limanı und Uğurlu gehören dazu.|'
  'Im Norden folgen der Eingang der Dardanellen, die Straße selbst nur mit ihren Verkehrsregeln, und der Golf von Saros mit İbrice und Erikli bis Enez an der griechischen Grenze.'])
add('revier-tuerkische-aegaeis-golf-von-goekova',(27.35,36.7,28.55,37.15),
 [('Akyaka','Akyaka'),('Sedir Adası','Sedir Adası'),('Ören','Ören'),('Çökertme','Çökertme'),('Kargıcık','Kargıcık')],
 [('Golf von Gökova',27.95,36.93),('Datça-Halbinsel',27.75,36.76)],
 ['Der Band umfasst den Golf von Gökova mit Nord- und Südufer, von der Nordküste der Datça-Halbinsel bis zur Südküste der Bodrum-Halbinsel östlich von Bodrum.|'
  'Am Nordufer liegen Akyaka und Gökova İskelesi, Sedir Adası, Değirmen Bükü, die Yedi Adalar, Mersincik, Ören mit der Gökova Ören Marina, Çökertme sowie Kargıcık und Alakışla. English Harbour (İngiliz Limanı) und Söğüt Limanı liegen am Südufer.|'
  'Bodrum selbst steht im Folgeband.'])
add('revier-tuerkische-aegaeis-golf-von-izmir-bis-ayvalik',(26.1,38.3,27.4,39.5),
 [('Karaburun','Karaburun'),('İzmir','İzmir'),('Foça','Foça'),('Dikili','Dikili'),('Ayvalık','Ayvalık')],
 [('Golf von İzmir',26.65,38.47),('Golf von Çandarlı',26.7,38.93),('Karaburun-Halbinsel',26.35,38.6)],
 ['Der Band beginnt an der Karaburun-Halbinsel und führt in den Golf von İzmir mit Mordoğan, Urla İskele und İzmir mit Levent Marina und İzmir Marina.|'
  'Nördlich davon folgen Eski Foça und Yeni Foça, der Golf von Çandarlı mit Çandarlı und Dikili. Aliağa ist ein Hafen der Berufsschifffahrt und wird nur als Hinweis geführt.|'
  'Den Abschluss bildet Ayvalık mit der Insel Cunda (Alibey Adası); der Golf von Edremit steht im Folgeband.'])
add('revier-tuerkische-aegaeis-kusadasi-bis-cesme',(26.0,37.65,27.5,38.55),
 [('Kuşadası','Kuşadası'),('Özdere','Özdere'),('Sığacık','Sığacık'),('Alaçatı','Alaçatı'),('Çeşme','Çeşme')],
 [('Straße von Samos',26.82,37.7),('Çeşme-Halbinsel',26.55,38.3),('Golf von Ildır',26.55,38.43)],
 ['Der Band behandelt die Straße von Samos, den Golf von Kuşadası mit Güzelçamlı, Davutlar, Kuşadası und Özdere sowie die Bucht von Sığacık mit Teos Marina.|'
  'Dazu kommt die Çeşme-Halbinsel mit Alaçatı, Çeşme, Dalyan und Ilıca.|'
  'Nördliche Grenze ist der Golf von Ildır; die Karaburun-Halbinsel steht im Folgeband.'])
