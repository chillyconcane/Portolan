[out:json][timeout:60];
(
  nwr["amenity"~"^(fuel|drinking_water|water_point|toilets|shower|pharmacy|doctors|hospital|clinic)$"](around:1500,{{lat}},{{lon}});
  nwr["shop"~"^(supermarket|convenience|bakery|boat|hardware)$"](around:1500,{{lat}},{{lon}});
  nwr["waterway"="fuel"](around:1500,{{lat}},{{lon}});
  nwr["leisure"="slipway"](around:1500,{{lat}},{{lon}});
);
out center tags;
