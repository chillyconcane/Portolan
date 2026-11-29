[out:json][timeout:90];
// Feuerkennung einfach (seamark:light:character) oder nummeriert bei Sektorfeuern (seamark:light:1:character)
nwr[~"^seamark:light(:[0-9]+)?:character$"~"."]({{bbox}});
out center tags;
