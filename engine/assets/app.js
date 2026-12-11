/* ===== DP-600 Study Guide — interactive app ===== */
(function(){
  "use strict";
  var content = document.getElementById("content");
  var toc = document.getElementById("toc");
  var STORE = "dp600-progress-v1";
  var THEME_KEY = "msg-theme";
  var OLD_THEME_KEY = "dp600-theme";
  var SCALE_KEY = "msg-textscale";
  var SCALE_MIN = -2, SCALE_MAX = 3, SCALE_DEFAULT = 0;

  function safeGet(k){ try{ return localStorage.getItem(k); }catch(e){ return null; } }
  function safeSet(k,v){ try{ localStorage.setItem(k, v); }catch(e){} }
  function clampScale(v){
    v = parseInt(v, 10);
    if(isNaN(v)) v = SCALE_DEFAULT;
    return Math.max(SCALE_MIN, Math.min(SCALE_MAX, v));
  }
  function savedTheme(){
    var theme = safeGet(THEME_KEY);
    if(theme !== "light" && theme !== "dark"){
      var old = safeGet(OLD_THEME_KEY);
      if(old === "light" || old === "dark"){
        theme = old;
        safeSet(THEME_KEY, theme);
      }
    }
    return theme === "dark" ? "dark" : "light";
  }
  function applyTheme(theme){
    document.documentElement.setAttribute("data-theme", theme === "dark" ? "dark" : "light");
  }
  function applyTextScale(step){
    step = clampScale(step);
    document.documentElement.setAttribute("data-textscale", String(step));
    return step;
  }
  var textScale = applyTextScale(safeGet(SCALE_KEY));
  applyTheme(savedTheme());

  /* ---------- Build Table of Contents ---------- */
  function slug(el, fb){ return el.id || fb; }
  var tocHtml = ['<div class="toc-h">Contents</div>','<ul>'];
  var objectives = [];
  content.querySelectorAll("h1, h2, section.objective > h3").forEach(function(h){
    if(h.tagName === "H1"){
      tocHtml.push('<li><a class="t1" href="#'+h.id+'">'+h.textContent.replace(/\s+/g," ").trim()+'</a></li>');
    } else if(h.tagName === "H2"){
      tocHtml.push('<li><a class="t2" href="#'+h.id+'">'+h.textContent.trim()+'</a></li>');
    } else { /* objective h3 */
      var sec = h.parentElement;
      var id = sec.id || h.id;
      objectives.push(id);
      tocHtml.push('<li class="obj" data-obj="'+id+'">'+
        '<input type="checkbox" title="Mark complete" data-check="'+id+'">'+
        '<a href="#'+id+'">'+h.textContent.trim()+'</a></li>');
    }
  });
  tocHtml.push('</ul>');
  toc.innerHTML = tocHtml.join("");

  /* ---------- Progress (localStorage) ---------- */
  var done = {};
  try{ done = JSON.parse(localStorage.getItem(STORE)) || {}; }catch(e){ done = {}; }
  var indicator = document.getElementById("progress-indicator");
  function refreshProgress(){
    var c = 0;
    objectives.forEach(function(id){ if(done[id]) c++; });
    if(indicator) indicator.textContent = "Progress: " + c + " / " + objectives.length;
  }
  toc.querySelectorAll("input[data-check]").forEach(function(cb){
    var id = cb.getAttribute("data-check");
    cb.checked = !!done[id];
    cb.closest(".obj").classList.toggle("done", !!done[id]);
    cb.addEventListener("change", function(){
      done[id] = cb.checked;
      cb.closest(".obj").classList.toggle("done", cb.checked);
      try{ localStorage.setItem(STORE, JSON.stringify(done)); }catch(e){}
      refreshProgress();
    });
  });
  refreshProgress();

  /* ---------- Audio playlist, when a guide has one ---------- */
  var audio = document.getElementById("audio-player");
  if(audio){
    var tracks = [].slice.call(document.querySelectorAll("#audio-tracks a"));
    var trackList = document.getElementById("audio-tracks");
    var trackGroups = tracks.map(function(track){
      var section = document.getElementById(track.dataset.objective);
      var group = section && section.closest("section.skillgroup");
      var domain = group && group.closest("section.domain");
      return {
        group: group,
        domain: domain,
        groupHeading: group && group.querySelector(":scope > h2"),
        domainHeading: domain && domain.querySelector(":scope > h1")
      };
    });
    if(tracks.length && trackGroups.every(function(item){ return item.groupHeading && item.domainHeading; })){
      var groupedTracks = document.createElement("div");
      groupedTracks.id = "audio-tracks";
      var domains = new Map(), groups = new Map();
      tracks.forEach(function(track, i){
        var item = trackGroups[i];
        if(!domains.has(item.domain)){
          var domainDetails = document.createElement("details");
          domainDetails.className = "audio-domain";
          var domainSummary = document.createElement("summary");
          var title = item.domainHeading.cloneNode(true);
          title.querySelectorAll(".weight").forEach(function(weight){ weight.remove(); });
          domainSummary.textContent = title.textContent.trim();
          domainDetails.appendChild(domainSummary);
          groupedTracks.appendChild(domainDetails);
          domains.set(item.domain, domainDetails);
        }
        if(!groups.has(item.group)){
          var groupDetails = document.createElement("details");
          groupDetails.className = "audio-group";
          var groupSummary = document.createElement("summary");
          groupSummary.textContent = item.groupHeading.textContent.trim();
          var list = document.createElement("ol");
          groupDetails.append(groupSummary, list);
          domains.get(item.domain).appendChild(groupDetails);
          groups.set(item.group, list);
        }
        groups.get(item.group).appendChild(track.parentElement);
      });
      trackList.replaceWith(groupedTracks);
    } else if(tracks.length){
      console.error("Audio lessons could not be grouped: an objective or its headings are missing.");
    }
    var previous = document.getElementById("audio-previous");
    var next = document.getElementById("audio-next");
    var speed = document.getElementById("audio-speed");
    var status = document.getElementById("audio-status");
    var current = document.getElementById("audio-current");
    var objective = document.getElementById("audio-objective");
    var download = document.getElementById("audio-download");
    var audioKey = "msg-audio-" + location.pathname;
    var index = 0, pendingTime = 0, lastSaved = 0, restored = null, inlinePlayers = [];
    function setAudioStatus(message){
      status.textContent = message;
      inlinePlayers.forEach(function(player){ player.message.textContent = player.index === index ? message : ""; });
    }
    function formatAudioTime(seconds){
      if(!Number.isFinite(seconds)) return "0:00";
      seconds = Math.floor(seconds);
      return Math.floor(seconds / 60) + ":" + String(seconds % 60).padStart(2, "0");
    }
    function updateInlinePlayers(){
      inlinePlayers.forEach(function(player){
        var selected = player.index === index;
        var playing = selected && !audio.paused && !audio.ended;
        player.button.innerHTML = playing
          ? '<svg aria-hidden="true" focusable="false" viewBox="0 0 24 24"><path d="M6 4h4v16H6zm8 0h4v16h-4z"/></svg>'
          : '<svg aria-hidden="true" focusable="false" viewBox="0 0 24 24"><path d="M7 3v18l14-9z"/></svg>';
        player.button.setAttribute("aria-label", (playing ? "Pause " : "Play ") + tracks[player.index].textContent);
        player.progress.textContent = selected && Number.isFinite(audio.duration)
          ? formatAudioTime(audio.currentTime) + " / " + formatAudioTime(audio.duration) : "";
        if(!selected) player.message.textContent = "";
      });
    }
    try { restored = JSON.parse(localStorage.getItem(audioKey)); }
    catch(e){ status.textContent = "Listening progress could not be restored on this browser."; }
    if(restored && typeof restored.src === "string"){
      var savedIndex = tracks.findIndex(function(track){ return track.getAttribute("href") === restored.src; });
      if(savedIndex >= 0) index = savedIndex;
      else restored = null;
    }
    function saveAudio(time){
      try {
        localStorage.setItem(audioKey, JSON.stringify({
          src: tracks[index].getAttribute("href"), time: time, speed: audio.playbackRate
        }));
      } catch(e){ setAudioStatus("Listening progress cannot be saved on this browser."); }
    }
    function playAudio(){
      var result = audio.play();
      if(result && result.catch) result.catch(function(){
        setAudioStatus("Playback could not start automatically. Press play to continue.");
      });
    }
    function selectTrack(newIndex, autoplay, resume){
      audio.pause();
      index = newIndex;
      var track = tracks[index];
      pendingTime = Number.isFinite(resume) && resume > 0 ? resume : 0;
      audio.src = track.href;
      audio.defaultPlaybackRate = Number(speed.value);
      audio.playbackRate = Number(speed.value);
      current.textContent = "Now selected: " + track.textContent;
      objective.href = "#" + track.dataset.objective;
      download.href = track.href;
      previous.disabled = index === 0;
      next.disabled = index === tracks.length - 1;
      tracks.forEach(function(link, i){
        if(i === index) link.setAttribute("aria-current", "true");
        else link.removeAttribute("aria-current");
      });
      setAudioStatus("");
      lastSaved = 0;
      saveAudio(pendingTime);
      updateInlinePlayers();
      if("mediaSession" in navigator && "MediaMetadata" in window){
        var brand = document.querySelector(".brand");
        var artist = brand && brand.firstChild ? brand.firstChild.textContent.trim() + " Study Guide" : document.title;
        navigator.mediaSession.metadata = new MediaMetadata({title: track.textContent, artist: artist});
      }
      if(autoplay) playAudio();
    }
    if(tracks.length){
      tracks.forEach(function(track, i){
        var section = document.getElementById(track.dataset.objective);
        if(!section) return;
        var heading = section.querySelector("h3");
        if(!heading) return;
        var box = document.createElement("div");
        box.className = "audio-pilot";
        var label = document.createElement("strong");
        label.textContent = "Audio lesson:";
        var button = document.createElement("button");
        button.type = "button";
        var progress = document.createElement("span");
        progress.className = "audio-inline-status";
        var message = document.createElement("span");
        message.className = "audio-inline-status";
        message.setAttribute("role", "status");
        box.append(label, button, progress, message);
        heading.insertAdjacentElement("afterend", box);
        inlinePlayers.push({index: i, button: button, progress: progress, message: message});
        button.addEventListener("click", function(){
          if(index !== i) selectTrack(i, true, 0);
          else if(audio.paused || audio.ended) playAudio();
          else audio.pause();
        });
      });
      if(restored && ["0.75","1","1.25","1.5","2"].indexOf(String(restored.speed)) >= 0){
        speed.value = String(restored.speed);
      }
      audio.playbackRate = Number(speed.value);
      selectTrack(index, false, restored && restored.time);
      tracks.forEach(function(track, i){
        track.addEventListener("click", function(e){ e.preventDefault(); selectTrack(i, true, 0); });
      });
      previous.addEventListener("click", function(){ if(index > 0) selectTrack(index - 1, true, 0); });
      next.addEventListener("click", function(){ if(index + 1 < tracks.length) selectTrack(index + 1, true, 0); });
      speed.addEventListener("change", function(){
        audio.defaultPlaybackRate = Number(speed.value);
        audio.playbackRate = Number(speed.value);
        saveAudio(audio.currentTime || pendingTime || 0);
      });
      audio.addEventListener("loadedmetadata", function(){
        if(pendingTime && Number.isFinite(audio.duration) && pendingTime < audio.duration - 1) audio.currentTime = pendingTime;
        pendingTime = 0;
        updateInlinePlayers();
      });
      audio.addEventListener("timeupdate", function(){
        if(Math.abs(audio.currentTime - lastSaved) >= 5){ lastSaved = audio.currentTime; saveAudio(audio.currentTime); }
        updateInlinePlayers();
      });
      audio.addEventListener("play", updateInlinePlayers);
      audio.addEventListener("pause", function(){
        if(!audio.ended && audio.readyState > 0) saveAudio(audio.currentTime || 0);
        updateInlinePlayers();
      });
      audio.addEventListener("ended", function(){
        saveAudio(0);
        if(index + 1 < tracks.length) selectTrack(index + 1, true, 0);
        else updateInlinePlayers();
      });
      audio.addEventListener("error", function(){ setAudioStatus("This lesson could not be loaded. Check your connection or try the download link."); });
      window.addEventListener("pagehide", function(){ saveAudio(audio.ended ? 0 : (audio.currentTime || pendingTime || 0)); });
      if("mediaSession" in navigator){
        try {
          navigator.mediaSession.setActionHandler("previoustrack", function(){ if(index > 0) selectTrack(index - 1, true, 0); });
          navigator.mediaSession.setActionHandler("nexttrack", function(){ if(index + 1 < tracks.length) selectTrack(index + 1, true, 0); });
        } catch(e){ status.textContent = "Device track controls are unavailable; use the playlist buttons instead."; }
      }
    }
  }

  /* ---------- Collapsible objectives ---------- */
  content.querySelectorAll("section.objective > h3").forEach(function(h){
    h.addEventListener("click", function(){ h.parentElement.classList.toggle("collapsed"); });
  });
  var collapsed = false;
  var caBtn = document.getElementById("collapse-btn");
  if(caBtn) caBtn.addEventListener("click", function(){
    collapsed = !collapsed;
    content.querySelectorAll("section.objective").forEach(function(s){ s.classList.toggle("collapsed", collapsed); });
    caBtn.textContent = collapsed ? "Expand all" : "Collapse all";
  });

  /* ---------- Copy buttons ---------- */
  content.querySelectorAll("div.code").forEach(function(box){
    var code = box.querySelector("code"); if(!code) return;
    var btn = document.createElement("button");
    btn.className = "copy-btn"; btn.textContent = "Copy";
    btn.addEventListener("click", function(){
      var txt = code.innerText;
      navigator.clipboard.writeText(txt).then(function(){
        btn.textContent = "Copied"; btn.classList.add("copied");
        setTimeout(function(){ btn.textContent = "Copy"; btn.classList.remove("copied"); }, 1400);
      });
    });
    box.appendChild(btn);
  });

  /* ---------- Search / filter ---------- */
  var search = document.getElementById("search");
  var noresults = document.getElementById("noresults");
  function clearMarks(root){
    root.querySelectorAll("mark").forEach(function(m){
      var p = m.parentNode; p.replaceChild(document.createTextNode(m.textContent), m); p.normalize();
    });
  }
  var searchT;
  if(search) search.addEventListener("input", function(){
    clearTimeout(searchT); searchT = setTimeout(runSearch, 140);
  });
  function runSearch(){
    var q = search.value.trim().toLowerCase();
    clearMarks(content);
    var objs = content.querySelectorAll("section.objective");
    var anyVisible = false;
    if(!q){
      content.querySelectorAll(".hidden").forEach(function(e){ e.classList.remove("hidden"); });
      objs.forEach(function(o){ o.classList.remove("collapsed"); });
      noresults.style.display = "none"; return;
    }
    objs.forEach(function(o){
      var hit = o.textContent.toLowerCase().indexOf(q) !== -1;
      o.classList.toggle("hidden", !hit);
      o.classList.remove("collapsed");
      if(hit) anyVisible = true;
    });
    /* hide empty skillgroups / domains */
    content.querySelectorAll("section.skillgroup").forEach(function(g){
      var vis = g.querySelector("section.objective:not(.hidden)");
      var hasNonObj = g.querySelectorAll("table.cmp, .code").length && g.textContent.toLowerCase().indexOf(q)!==-1 && !g.querySelector("section.objective");
      g.classList.toggle("hidden", !vis && !hasNonObj);
      if(vis||hasNonObj) anyVisible = true;
    });
    content.querySelectorAll("section.domain").forEach(function(d){
      var vis = d.querySelector("section.objective:not(.hidden), section.skillgroup:not(.hidden)");
      d.classList.toggle("hidden", !vis);
    });
    noresults.style.display = anyVisible ? "none" : "block";
  }

  /* ---------- Scroll-spy ---------- */
  var links = {};
  toc.querySelectorAll("a").forEach(function(a){ links[a.getAttribute("href").slice(1)] = a; });
  var spyTargets = [].slice.call(content.querySelectorAll("h1, h2, section.objective"));
  var spyT;
  function spy(){
    var pos = window.scrollY + 120, cur = null;
    for(var i=0;i<spyTargets.length;i++){ if(spyTargets[i].offsetTop <= pos) cur = spyTargets[i]; }
    toc.querySelectorAll("a.active").forEach(function(a){ a.classList.remove("active"); });
    if(cur){
      var id = cur.id || (cur.querySelector("[id]") && cur.querySelector("[id]").id);
      if(links[id]){ links[id].classList.add("active");
        if(links[id].getBoundingClientRect){} }
    }
  }
  window.addEventListener("scroll", function(){ clearTimeout(spyT); spyT = setTimeout(spy, 80); });
  spy();

  /* ---------- Appearance controls ---------- */
  var tb = document.getElementById("theme-btn");
  if(tb) tb.addEventListener("click", function(){
    var dark = document.documentElement.getAttribute("data-theme")==="dark";
    var next = dark ? "light" : "dark";
    applyTheme(next);
    safeSet(THEME_KEY, next);
  });
  var dec = document.getElementById("textdec");
  var inc = document.getElementById("textinc");
  if(dec) dec.addEventListener("click", function(){
    textScale = applyTextScale(textScale - 1);
    safeSet(SCALE_KEY, String(textScale));
  });
  if(inc) inc.addEventListener("click", function(){
    textScale = applyTextScale(textScale + 1);
    safeSet(SCALE_KEY, String(textScale));
  });

  /* ---------- Mobile menu + print ---------- */
  var mb = document.getElementById("menu-btn");
  if(mb) mb.addEventListener("click", function(){ toc.classList.toggle("open"); });
  toc.addEventListener("click", function(e){ if(e.target.tagName==="A") toc.classList.remove("open"); });
  var pb = document.getElementById("print-btn");
  if(pb) pb.addEventListener("click", function(){ window.print(); });
})();
