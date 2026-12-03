# Bounding boxes: west, south, east, north; anchors are query matching aids, not output coordinates.
SPECS = {
'adria': ((12.7,39.3,20.8,46.1), [('Koper',45.55,13.73),('Zadar',44.12,15.23),('Split',43.51,16.44),('Dubrovnik',42.65,18.09),('Sarandë',39.87,20.01)]),
'aegypten-und-levante': ((24.3,30.7,36.4,36.1), [('Sollum',31.56,25.15),('Alexandria',31.20,29.92),('Port Said',31.26,32.30),('Beirut',33.89,35.50),('Latakia',35.52,35.78)]),
'balearen': ((1.0,38.5,4.6,40.2), [('Sant Francesc de Formentera',38.71,1.43),('Eivissa',38.91,1.43),('Palma',39.57,2.65),('Ciutadella',40.0,3.84),('Maó',39.89,4.26)]),
'costa-del-sol': ((-6.3,35.7,-0.4,38.1), [('Tarifa',36.01,-5.60),('Gibraltar',36.14,-5.35),('Málaga',36.72,-4.42),('Almería',36.84,-2.46),('Cartagena',37.60,-0.99)]),
'cote-d-azur': ((5.65,42.85,7.85,44.0), [('Toulon',43.12,5.93),('Saint-Tropez',43.27,6.64),('Cannes',43.55,7.02),('Nice',43.70,7.27),('Menton',43.78,7.50)]),
'ionisches-meer': ((19.1,36.1,23.35,40.0), [('Kerkyra',39.62,19.92),('Preveza',38.96,20.75),('Argostoli',38.18,20.49),('Kalamata',37.04,22.11),('Korinth',37.94,22.93)]),
'italiens-ostkueste': ((11.6,39.3,19.1,46.0), [('Taranto',40.47,17.24),('Bari',41.13,16.87),('Ancona',43.62,13.52),('Venezia',45.44,12.34),('Lignano Sabbiadoro',45.69,13.14)]),
'korsika': ((8.25,41.25,9.85,43.2), [('Bastia',42.70,9.45),('Porto-Vecchio',41.59,9.28),('Bonifacio',41.39,9.16),('Ajaccio',41.92,8.74),('Calvi',42.57,8.76)]),
'ligurien-und-toskana': ((7.3,42.1,11.65,44.8), [('Sanremo',43.82,7.78),('Genova',44.41,8.93),('La Spezia',44.10,9.82),('Portoferraio',42.81,10.31),('Porto Santo Stefano',42.44,11.12)]),
'lykien-und-zypern': ((27.7,34.3,36.7,37.25), [('Marmaris',36.85,28.27),('Fethiye',36.62,29.12),('Antalya',36.89,30.70),('İskenderun',36.59,36.17),('Larnaka',34.92,33.63)]),
'marokko-und-algerien': ((-6.3,34.8,8.9,37.8), [('Tanger',35.77,-5.80),('Al Hoceïma',35.25,-3.93),('Oran',35.70,-0.64),('Alger',36.75,3.06),('Annaba',36.90,7.76)]),
'nordaegaeis': ((22.3,37.2,27.5,41.4), [('Skiathos',39.16,23.49),('Thessaloniki',40.64,22.94),('Kavala',40.94,24.41),('Mytilene',39.11,26.55),('Samos',37.75,26.98)]),
'provence-und-golfe-du-lion': ((2.65,42.3,6.1,43.95), [('Port-Vendres',42.52,3.11),('Sète',43.40,3.70),('Marseille',43.30,5.37),('La Ciotat',43.17,5.61),('Sanary-sur-Mer',43.12,5.80)]),
'rund-um-athen': ((21.9,35.65,24.85,39.35), [('Kythira',36.15,22.99),('Monemvasia',36.69,23.05),('Nafplio',37.57,22.80),('Piraeus',37.94,23.65),('Chalkida',38.46,23.60)]),
'sardinien': ((7.9,38.65,10.0,41.5), [('Santa Teresa Gallura',41.24,9.19),('Olbia',40.92,9.50),('Tortolì',39.93,9.66),('Cagliari',39.22,9.12),('Alghero',40.56,8.32)]),
'sizilien-und-malta': ((11.4,35.2,15.9,39.05), [('Messina',38.19,15.55),('Palermo',38.12,13.36),('Trapani',38.02,12.51),('Lampedusa',35.50,12.61),('Valletta',35.90,14.51)]),
'spaniens-ostkueste': ((-1.6,37.3,3.65,42.8), [('Alicante',38.35,-0.49),('València',39.47,-0.38),('Tarragona',41.12,1.25),('Barcelona',41.39,2.17),('Roses',42.26,3.18)]),
'suedaegaeis': ((22.9,34.6,30.0,37.95), [('Ermoupoli',37.44,24.94),('Thira',36.42,25.43),('Rhodes',36.44,28.22),('Heraklion',35.34,25.13),('Chania',35.51,24.02)]),
'tuerkische-aegaeis': ((25.35,36.35,29.0,40.85), [('Bozburun',36.69,28.05),('Bodrum',37.04,27.43),('İzmir',38.42,27.14),('Ayvalık',39.32,26.69),('Çanakkale',40.15,26.41)]),
'tunesien-und-libyen': ((8.3,30.0,25.4,37.8), [('Tabarka',36.95,8.76),('Tunis',36.80,10.18),('Tripoli',32.89,13.19),('Benghazi',32.12,20.07),('Tobruk',32.08,23.96)]),
'tyrrhenisches-meer': ((10.8,37.65,16.85,42.5), [('Civitavecchia',42.09,11.79),('Anzio',41.45,12.62),('Napoli',40.85,14.27),('Salerno',40.68,14.76),('Reggio Calabria',38.11,15.65)])
}
