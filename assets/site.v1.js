(function(){
  var BASE='/media/';
  document.querySelectorAll('.langs button').forEach(function(b){b.addEventListener('click',function(){
    var v=document.getElementById(b.getAttribute('data-v')||'langvid'),l=b.getAttribute('data-l');
    b.parentNode.querySelectorAll('button').forEach(function(x){var on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on?'true':'false')});
    try{v.pause()}catch(e){} v.src=BASE+'twin_'+l+'.mp4'; v.poster=BASE+'twin_'+l+'_poster.jpg'; v.load();
    var p=v.play(); if(p&&p.catch)p.catch(function(){});
  })});
  document.addEventListener('play',function(e){document.querySelectorAll('video').forEach(function(v){if(v!==e.target){try{v.pause()}catch(x){}}})},true);
})();
