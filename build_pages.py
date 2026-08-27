#!/usr/bin/env python3
"""Writes the eight redirect pages from a single template."""
import os

# key -> (folder path, depth to root, character mark, tint, ink)
PAGES = {
    "yo":    ("yo",   1, "yo.png",  "#EDE8FC", "#5B4B96"),
    "go":    ("go",   1, "go.png",  "#E2F1FA", "#2F6E90"),
    "hae":   ("hae",  1, "hae.png", "#FDF3D6", "#8A6A11"),
    "ba":    ("ba",   1, "ba.png",  "#FBE7EE", "#96436A"),
    "b-yo":  ("b/yo",  2, "yo.png",  "#EDE8FC", "#5B4B96"),
    "b-go":  ("b/go",  2, "go.png",  "#E2F1FA", "#2F6E90"),
    "b-hae": ("b/hae", 2, "hae.png", "#FDF3D6", "#8A6A11"),
    "b-ba":  ("b/ba",  2, "ba.png",  "#FBE7EE", "#96436A"),
}

TEMPLATE = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex">
<title>Yo\u00b7Go\u00b7Hae\u00b7Ba</title>
<link rel="icon" href="{root}assets/logo_t.png">
<style>
  :root {{
    --tint: {tint};
    --ink: {ink};
  }}
  * {{ box-sizing: border-box; }}
  html, body {{ height: 100%; margin: 0; }}
  body {{
    background: var(--tint);
    color: var(--ink);
    font-family: "Pretendard", -apple-system, BlinkMacSystemFont, "Segoe UI",
                 "Helvetica Neue", "Apple SD Gothic Neo", "Malgun Gothic", sans-serif;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 26px;
    padding: 32px;
    text-align: center;
    -webkit-font-smoothing: antialiased;
  }}
  .mark {{
    width: 116px;
    height: 116px;
    object-fit: contain;
    animation: breathe 2.4s ease-in-out infinite;
  }}
  @keyframes breathe {{
    0%, 100% {{ transform: scale(1); }}
    50%      {{ transform: scale(1.07); }}
  }}
  .name {{
    font-size: 30px;
    font-weight: 700;
    letter-spacing: -0.01em;
    margin: 0;
  }}
  .msg {{
    font-size: 14.5px;
    opacity: 0.62;
    margin: -14px 0 0;
    min-height: 1.2em;
  }}
  .fallback {{
    display: none;
    margin-top: 4px;
    padding: 13px 24px;
    border-radius: 999px;
    background: var(--ink);
    color: #fff;
    font-size: 14.5px;
    font-weight: 600;
    text-decoration: none;
  }}
  .fallback:focus-visible {{ outline: 3px solid var(--ink); outline-offset: 3px; }}
  .fallback.show {{ display: inline-block; }}
  .wordmark {{
    position: fixed;
    bottom: max(26px, env(safe-area-inset-bottom));
    font-size: 11px;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    opacity: 0.34;
  }}
  @media (prefers-reduced-motion: reduce) {{
    .mark {{ animation: none; }}
  }}
</style>
</head>
<body>
  <img class="mark" src="{root}assets/{mark}" alt="">
  <h1 class="name" id="name">&nbsp;</h1>
  <p class="msg" id="msg">&nbsp;</p>
  <a class="fallback" id="go" href="#">여기를 눌러 이동 / Tap to continue</a>
  <p class="wordmark">Yo &middot; Go &middot; Hae &middot; Ba</p>

<script>
(function () {{
  var KEY  = "{key}";
  var ROOT = "{root}";
  var stay = /[?&]stay=1/.test(location.search);   // ?stay=1 로 열면 이동하지 않고 미리보기
  var nameEl = document.getElementById("name");
  var msgEl  = document.getElementById("msg");
  var goEl   = document.getElementById("go");

  function fail(text) {{
    nameEl.textContent = "연결할 수 없습니다";
    msgEl.textContent  = text;
    goEl.href = ROOT;
    goEl.textContent = "브랜드 홈으로";
    goEl.classList.add("show");
  }}

  fetch(ROOT + "links.json", {{ cache: "no-store" }})
    .then(function (r) {{
      if (!r.ok) throw new Error("config " + r.status);
      return r.json();
    }})
    .then(function (cfg) {{
      var link = cfg[KEY];
      if (!link || !link.url) throw new Error("no entry for " + KEY);

      nameEl.textContent = link.name || "";
      msgEl.textContent  = link.message || "";
      goEl.href = link.url;

      if (stay) {{
        msgEl.textContent = "미리보기 \u2014 " + link.url;
        goEl.classList.add("show");
        return;
      }}

      // 자동 이동이 막히는 브라우저를 위해 버튼을 띄워 둔다
      setTimeout(function () {{ goEl.classList.add("show"); }}, 2200);
      location.replace(link.url);
    }})
    .catch(function (e) {{
      fail("설정 파일을 읽지 못했습니다. (" + e.message + ")");
    }});
}})();
</script>
</body>
</html>
"""

for key, (folder, depth, mark, tint, ink) in PAGES.items():
    os.makedirs(folder, exist_ok=True)
    html = TEMPLATE.format(
        key=key, root="../" * depth, mark=mark, tint=tint, ink=ink
    )
    with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", folder + "/index.html")
