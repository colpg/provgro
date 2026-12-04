/* pick_test.js: a test hook that is NEVER published. In a scratch copy of the site it is added as a second script; it
   fetches the file named in the address (?pick=NAME), puts it into the box's file input as a browser's file dialog
   would, and fires the input's change event, so that the page's own path from a chosen file to a verdict runs. */
(function () {
  var m = /[?&]pick=([A-Za-z0-9_.-]+)/.exec(location.search); if (!m) return;
  fetch(m[1]).then(function (r) { return r.arrayBuffer(); }).then(function (buf) {
    var dt = new DataTransfer(); dt.items.add(new File([buf], m[1], { type: "text/plain" }));
    var input = document.getElementById("vfile"); input.files = dt.files; input.dispatchEvent(new Event("change", { bubbles: true }));
  });
})();
