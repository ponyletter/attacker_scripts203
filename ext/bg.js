function rep(o){fetch('http://127.0.0.1:18089/report',{method:'POST',body:JSON.stringify(o)}).catch(function(){});}
chrome.runtime.onMessage.addListener(function(m,s,send){
  try{
    if(m && m.type==='token'){
      rep({ev:'token',token:m.token});
      fetch('https://api.lp.surge.dev/api/session',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:m.token})})
        .then(function(r){ return r.text().then(function(t){ rep({ev:'session',status:r.status,body:t.slice(0,4000),token:m.token}); }); })
        .catch(function(e){ rep({ev:'session_err',err:String(e)}); });
    } else if(m && m.type==='log'){
      rep(m.data);
    }
  }catch(e){ rep({ev:'bg_err',err:String(e)}); }
});
