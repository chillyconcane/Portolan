[out:json][timeout:90];
(
  nwr["seamark:type"="harbour"]({{bbox}});
  nwr["leisure"="marina"]({{bbox}});
);
out center tags;
