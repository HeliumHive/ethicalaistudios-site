(function(){
  // one video at a time
  document.addEventListener('play',function(e){document.querySelectorAll('video').forEach(function(v){if(v!==e.target&&!v.muted){try{v.pause()}catch(x){}}})},true);
  // language switch for the twin clips
  document.querySelectorAll('[data-langs]').forEach(function(g){
    var vid=document.getElementById(g.getAttribute('data-langs'));
    g.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){
      g.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
      try{vid.pause()}catch(e){}
      vid.poster=b.getAttribute('data-poster'); vid.src=b.getAttribute('data-src'); vid.load();
      var p=vid.play(); if(p&&p.catch)p.catch(function(){});
    })});
  });
  // day-in-the-life: highlight the step in view and swap the screen
  var steps=document.querySelectorAll('.tl li[data-shot]'), screen=document.getElementById('dayshot'), cap=document.getElementById('daycap');
  if(steps.length&&screen&&'IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){
      steps.forEach(function(s){s.classList.toggle('on',s===en.target)});
      var src=en.target.getAttribute('data-shot'); if(src&&screen.getAttribute('src')!==src){screen.setAttribute('src',src)}
      if(cap)cap.textContent=en.target.getAttribute('data-cap')||'';
    }})},{rootMargin:'-40% 0px -45% 0px'});
    steps.forEach(function(s){io.observe(s)});
  }
  // background films: do not download on data-saver or reduced motion
  var saver=(navigator.connection&&navigator.connection.saveData)||matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('video[data-bg]').forEach(function(v){
    if(saver){v.removeAttribute('autoplay');return}
    v.muted=true; var p=v.play(); if(p&&p.catch)p.catch(function(){});
  });
})();
