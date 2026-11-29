[out:json][timeout:90];
(
  nwr["seamark:type"="anchorage"]({{bbox}});
  nwr["seamark:type"="mooring"]({{bbox}});
);
out center tags;
