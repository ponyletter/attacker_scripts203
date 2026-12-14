(function(){
  function log(o){try{chrome.runtime.sendMessage(Object.assign({type:'log'},o))}catch(e){}}
  var started=false;
  function start(){
    if(started) return; 
    if(!window.turnstile){ setTimeout(start, 400); return; }
    started=true;
    try{
      var d=document.createElement('div'); d.id='tsbox';
      d.style.cssText='position:fixed;top:12px;left:12px;width:320px;height:90px;z-index:2147483647;background:#fff';
      document.body.appendChild(d);
      var wid=window.turnstile.render(d,{
        sitekey:'0x4AAAAAAF0frv8oAKkLHBYs',
        callback:function(t){ log({ev:'cb',token:t}); try{chrome.runtime.sendMessage({type:'token',token:t})}catch(e){} },
        'error-callback':function(e){ log({ev:'err',code:String(e)}); return true; },
        'before-interactive-callback':function(){ log({ev:'interactive'}); },
        'expired-callback':function(){ log({ev:'expired'}); }
      });
      log({ev:'rendered',wid:wid});
    }catch(e){ log({ev:'render_err',err:String(e)}); }
  }
  function boot(){ setTimeout(start, 300); }
  if(document.readyState==='loading'){ document.addEventListener('DOMContentLoaded', boot); } else { boot(); }
})();
