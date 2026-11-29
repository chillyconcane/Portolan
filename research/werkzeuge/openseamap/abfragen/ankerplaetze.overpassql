[out:json][timeout:90];
(
  nwr["seamark:type"="anchorage"]({{bbox}});
  nwr["seamark:type"="mooring"]({{bbox}});
  nwr["seamark:type"="berth"]({{bbox}});
);
out center tags;
