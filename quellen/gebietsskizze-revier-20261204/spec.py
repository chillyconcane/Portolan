# Aus den tatsächlichen Revierkapiteln abgeleitete Bildausschnitte; west,south,east,north.
SPECS={
 'test-golf-von-triest-slowenien-und-westistrien':((12.95,44.65,14.25,45.92),[('Triest',45.65,13.77),('Koper',45.55,13.73),('Poreč',45.23,13.60),('Rovinj',45.08,13.64),('Pula',44.87,13.85)]),
 'test-kvarner':((13.95,44.35,15.2,45.46),[('Rijeka',45.33,14.44),('Krk',45.03,14.58),('Cres',44.96,14.41),('Mali Lošinj',44.53,14.47),('Rab',44.76,14.76)]),
 'test-norddalmatien':((14.45,43.4,16.15,44.85),[('Pag',44.44,15.05),('Zadar',44.12,15.23),('Sali',43.94,15.16),('Murter',43.82,15.59),('Šibenik',43.74,15.89)]),
 'test-mitteldalmatien':((15.30,42.72,17.45,43.68),[('Trogir',43.52,16.25),('Split',43.51,16.44),('Hvar',43.17,16.44),('Vis',43.06,16.18),('Makarska',43.30,17.02)]),
 'test-sueddalmatien':((16.2,42.25,18.15,43.26),[('Korčula',42.96,17.14),('Vela Luka',42.96,16.72),('Lastovo',42.77,16.90),('Ploče',43.05,17.43),('Ston',42.84,17.70)]),
 'test-dubrovnik-und-montenegro':((18.0,41.8,19.55,42.95),[('Dubrovnik',42.65,18.09),('Herceg Novi',42.45,18.54),('Kotor',42.42,18.77),('Budva',42.29,18.84),('Ulcinj',41.93,19.21)]),
 'test-albanien':((19.0,39.6,20.25,42.0),[('Shëngjin',41.81,19.59),('Durrës',41.32,19.45),('Vlorë',40.47,19.49),('Himarë',40.10,19.75),('Sarandë',39.87,20.01)]),
 'test-golf-von-tarent':((16.25,39.25,18.55,40.75),[('Taranto',40.47,17.24),('Gallipoli',40.06,17.99),('Santa Maria di Leuca',39.80,18.35),('Crotone',39.08,17.12),('Cariati',39.50,16.96)]),
 'test-apulien':((15.6,39.65,18.65,41.9),[('Santa Maria di Leuca',39.80,18.35),('Otranto',40.15,18.49),('Brindisi',40.63,17.94),('Bari',41.13,16.87),('Manfredonia',41.63,15.92)]),
 'test-vom-gargano-bis-zum-po-delta':((11.9,41.5,16.4,44.95),[('Vieste',41.88,16.17),('Termoli',42.0,15.0),('Pescara',42.46,14.21),('Ancona',43.62,13.52),('Ravenna',44.42,12.20)]),
 'test-golf-von-venedig':((11.85,44.75,13.35,45.9),[('Porto Viro',45.025,12.225),('Chioggia',45.22,12.28),('Venezia',45.44,12.34),('Caorle',45.60,12.89),('Lignano Sabbiadoro',45.69,13.14)])}
# Beschriftungen sind schematische Textanker, keine Ortsmesspunkte.
LABELS={
 'test-golf-von-triest-slowenien-und-westistrien':[('Istrien',14.04,45.18),('Brijuni',13.69,44.91),('Golf von Triest',13.45,45.67)],
 'test-kvarner':[('Istrien',14.04,45.14),('Cres',14.40,44.76),('Krk',14.64,45.10),('Rab',14.82,44.81),('Lošinj',14.42,44.63)],
 'test-norddalmatien':[('Pag',14.98,44.58),('Dugi otok',14.98,44.03),('Kornaten',15.30,43.76),('Ugljan',15.18,44.13),('Pašman',15.34,43.95)],
 'test-mitteldalmatien':[('Šolta',16.28,43.38),('Brač',16.68,43.31),('Hvar',16.74,43.14),('Vis',16.13,43.03),('Biševo',16.02,42.98),('Jabuka',15.467,43.10)],
 'test-sueddalmatien':[('Korčula',16.89,42.91),('Pelješac',17.29,42.92),('Lastovo',16.86,42.73),('Mljet',17.56,42.73),('Elaphiten',17.91,42.73),('Palagruža',16.267,42.40)],
 'test-dubrovnik-und-montenegro':[('Bucht von Kotor',18.68,42.55),('Montenegro',19.12,42.60),('Adria',18.51,42.10)],
 'test-albanien':[('Albanien',19.94,41.05),('Karaburun',19.34,40.36),('Sazan',19.28,40.50),('Albanische Riviera',19.59,39.95)],
 'test-golf-von-tarent':[('Kalabrien',16.55,39.65),('Salento',18.18,40.31),('Golf von Tarent',17.25,40.08)],
 'test-apulien':[('Gargano',16.0,41.76),('Apulien',16.70,41.10),('Salento',18.15,40.30),('Adria',17.68,41.31)],
 'test-vom-gargano-bis-zum-po-delta':[('Gargano',15.90,41.73),('Tremiti',15.49,42.12),('Marken',13.05,43.60),('Romagna',12.15,44.05),('Adria',14.42,43.50)],
 'test-golf-von-venedig':[('Po-Delta',12.30,44.89),('Lagune von Venedig',12.48,45.48),('Golf von Venedig',12.91,45.08)]}
# Crotone gehört zur Westseite des Golfs; der Ausschnitt muss es einschließen.
SPECS['test-golf-von-tarent']=( (16.25,38.95,18.55,40.75), SPECS['test-golf-von-tarent'][1])
