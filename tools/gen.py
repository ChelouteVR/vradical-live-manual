#!/usr/bin/env python3
"""Generates the short, illustrated QooCam 3 Ultra guide pages of live.vradical.app."""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "q3u"
VERSION = "0.5.0"
PAGES = [("live", "Go live from the camera"), ("settings", "Live settings explained"),
         ("webcam", "VR webcam for OBS"), ("help", "Heat and camera messages")]


def shot(img, alt, marks=()):
    """Screenshot (640x320) with pins (number) or chips (text) placed in camera pixels."""
    out = [f'<div class="shot"><img src="img/{img}.png" alt="{alt}" width="640" height="320">']
    for x, y, label in marks:
        cls = "pin" if len(label) <= 2 else "chip"
        out.append(f'<span class="{cls}" style="left:{x / 6.4:.1f}%;top:{y / 3.2:.1f}%">{label}</span>')
    return "".join(out) + "</div>"


def legend(*items):
    return '<ol class="legend">' + "".join(
        f'<li><b class="k">{i}</b><span>{t}</span></li>' for i, t in enumerate(items, 1)) + "</ol>"


def check(*items):
    return '<ul class="check">' + "".join(f"<li>{t}</li>" for t in items) + "</ul>"


def step(n, title, text, body=""):
    return f'<div class="step"><h3><span class="n">{n}</span>{title}</h3><p>{text}</p>{body}</div>'


def page(slug, title, desc, body, number=None):
    head_title = f"{title} — QooCam 3 Ultra — VRadical Live"
    url = "https://live.vradical.app/q3u/" + ("" if slug == "index" else f"{slug}.html")
    h1 = f'<span class="num-badge">{number}</span>{title}' if number else title
    pager = ""
    if number:
        i = number - 1
        prev = PAGES[i - 1] if i > 0 else None
        nxt = PAGES[i + 1] if i + 1 < len(PAGES) else None
        pager = '<nav class="pager">' + (
            f'<a href="{prev[0]}.html"><small>← Previous</small>{prev[1]}</a>' if prev else
            '<a href="./"><small>← Back</small>All QooCam 3 Ultra guides</a>') + (
            f'<a class="next" href="{nxt[0]}.html"><small>Next →</small>{nxt[1]}</a>' if nxt else
            '<a class="next" href="./"><small>Done →</small>All QooCam 3 Ultra guides</a>') + "</nav>"
    back = '<a class="back" href="./">← QooCam 3 Ultra guides</a>' if number else ""
    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="dark">
  <meta name="description" content="{desc}">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="VRadical Live">
  <meta property="og:title" content="{head_title}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="https://live.vradical.app/assets/vradical-live-icon.png">
  <link rel="canonical" href="{url}">
  <link rel="icon" type="image/png" href="../assets/favicon.png">
  <link rel="stylesheet" href="../assets/site.css">
  <title>{head_title}</title>
</head>
<body>
  <header class="site-header">
    <a class="brand" href="../"><img src="../assets/favicon.png" alt="">VRadical Live</a>
    <nav class="site-nav" aria-label="Guides">
      <a href="./"{' aria-current="page"' if slug == "index" else ""}>QooCam 3 Ultra</a>
      {"".join(f'<a href="{s}.html"{" aria-current=" + chr(34) + "page" + chr(34) if s == slug else ""}>{t}</a>' for s, t in PAGES)}
    </nav>
  </header>
  <main class="page">
    {back}
    <h1>{h1}</h1>
{body}
    {pager}
  </main>
  <footer class="site-footer">VRadical Live user guides · QooCam 3 Ultra, VRadical camera software {VERSION}. QooCam is a trademark of KanDao; VRadical is not affiliated with KanDao.</footer>
</body>
</html>
"""
    (OUT / f"{slug}.html").write_text(html, encoding="utf-8")


# ---------------------------------------------------------------- chapter home
page("index", "QooCam 3 Ultra",
     "VRadical Live on the KanDao QooCam 3 Ultra: go live in VR180, VR135 or fisheye (F180, F135, F120) straight from the camera, or use it as a VR webcam in OBS.",
     f"""
    <p class="lead">Stream live in VR straight from the camera, no phone needed, or use it as a VR webcam in OBS.</p>
    {shot("on-air", "QooCam 3 Ultra on air with the LIVE VR180 badge", [(390, 87, "On air in VR180")])}
    <h2 style="margin-top:34px">You need</h2>
    <div class="needs">
      <div><b>VRadical {VERSION}</b>on a QooCam 3 Ultra with firmware V1.1.6.6, installed with VRadical Q3U Jailbreak or the VRadical Q3U Installer. Settings → About shows the version.</div>
      <div><b>Wi-Fi with Internet</b>preferably 5 GHz. Upload: 3 Mbit/s for 4K, up to 11 Mbit/s for 8K.</div>
      <div><b>A USB charger</b>a Live uses a lot of power: keep the camera plugged in for long sessions.</div>
    </div>
    <h2 style="margin-top:34px">Guides</h2>
    <div class="guides">
      <a class="guide" href="live.html"><span class="num-badge">1</span><div><h3>Go live from the camera</h3><p>Live mode, server, Start: on air in five steps.</p></div></a>
      <a class="guide" href="settings.html"><span class="num-badge">2</span><div><h3>Live settings explained</h3><p>Resolutions, equirectangular or fisheye picture, sound, network.</p></div></a>
      <a class="guide" href="webcam.html"><span class="num-badge">3</span><div><h3>VR webcam for OBS</h3><p>The camera as a VR source in OBS, over Wi-Fi.</p></div></a>
      <a class="guide" href="help.html"><span class="num-badge">4</span><div><h3>Heat and camera messages</h3><p>The 85 °C stop, and what each message means.</p></div></a>
    </div>
    <p class="note"><b>With the VRadical app:</b> the app can also run the Live from your phone or headset, with a VR preview. Keep the camera on its capture screen and start and stop from the app.</p>
""")

# ---------------------------------------------------------------- 1. go live
page("live", "Go live from the camera",
     "Step by step: start a VR live stream from the QooCam 3 Ultra to YouTube, Twitch or your own RTMP server.",
     f"""
    <section class="panel">
      <h2>On air in five steps</h2>
      <p class="sub">Connect the camera to Wi-Fi first (camera settings → Wi-Fi). Then:</p>
      {step(1, "Select the Live mode", "Swipe the mode carousel to <strong>VRadical Live</strong>.",
            shot("live-mode", "Capture screen in the Live mode", [(362, 87, "1"), (400, 276, "2"), (470, 66, "3"), (378, 34, "4")]) +
            legend("<strong>LIVE</strong> badge: REC now starts a Live.", "The Live resolution.", "Wi-Fi connected.", "Camera temperature."))}
      {step(2, "Choose the resolution", "Tap the resolution, bring the one you want to the centre, tap it again.",
            shot("resolutions", "Resolution menu of the Live mode", [(320, 196, "Tap to select"), (530, 190, "Tap to move")]) +
            '<p class="note"><b>Not sure?</b> 4K | 30p for long Lives, 6K or 8K for the sharpest picture. See <a href="settings.html">Live settings explained</a>.</p>')}
      {step(3, "Press REC and fill in the Live screen", "Type it once: the camera remembers everything for next time.",
            shot("setup", "Live setup screen", [(626, 105, "1"), (380, 188, "2"), (620, 268, "3"), (500, 156, "4"), (522, 12, "5")]) +
            legend("<strong>Server URL</strong> from your platform, starting with <code>rtmp://</code> or <code>rtmps://</code>.",
                   "<strong>Stream key</strong> from your platform.",
                   "<strong>Picture:</strong> Fisheye F180, F135 or F120 on the first row, Equirectangular VR180 or VR135 on the second.",
                   "<strong>Camera sound</strong> on or off.",
                   "<strong>Start.</strong>") +
            '<details><summary>Server addresses</summary><div><ul>'
            '<li>YouTube: <code>rtmps://a.rtmps.youtube.com/live2</code> (key: YouTube Studio → Go live → Stream)</li>'
            '<li>Twitch: <code>rtmp://live.twitch.tv/app</code></li>'
            '<li>Your own server: <code>rtmp://192.168.1.20:1935/live</code></li></ul></div></details>')}
      {step(4, "You are on air", "The camera measures your upload, connects, then shows <strong>Live on air</strong>.",
            shot("on-air", "Camera on air", [(390, 87, "1"), (428, 250, "2")]) +
            legend("The badge names the picture sent: <strong>● LIVE VR180</strong>, VR135, FISHEYE (F180), F135 or F120.",
                   "Progress notices; then the orange timer counts the Live.") +
            '<p class="note">The screen shows no picture while streaming (<em>preview unavailable</em>): this is normal.</p>')}
      {step(5, "Stop", "Press <strong>REC</strong>. The camera ends the Live and shows its duration.",
            shot("stopped", "Camera after the Live: Live ended (0:31)"))}
    </section>

    <section class="panel">
      <h2>Is it working?</h2>
      {check("The badge shows <strong>● LIVE VR180</strong> (or VR135, FISHEYE, F135, F120).",
             "The orange timer counts.",
             "Your platform or server shows the picture.",
             "In every picture but Fisheye F180 the horizon stays level when the camera tilts sideways.")}
      <p class="note">A message instead? See <a href="help.html#messages">camera messages</a>.</p>
    </section>
""", 1)

# ---------------------------------------------------------------- 2. settings
page("settings", "Live settings explained",
     "Which resolution, picture (VR180, VR135, fisheye F180, F135 or F120) and network to choose for a QooCam 3 Ultra live stream with VRadical.",
     """
    <section class="panel">
      <h2>Resolution</h2>
      <p class="sub">Higher resolutions are sharper but heat the camera more and need more upload.</p>
      <div class="table-wrap"><table>
        <thead><tr><th>Resolution</th><th>Upload needed</th><th>Heat</th><th>Best for</th></tr></thead>
        <tbody>
          <tr><td><strong>4K | 30p</strong></td><td>3 Mbit/s or more</td><td>Low</td><td>Long Lives</td></tr>
          <tr><td><strong>4K | 60p</strong></td><td>4 Mbit/s or more</td><td>Medium</td><td>Fast motion</td></tr>
          <tr><td><strong>6K | 30p</strong></td><td>6 Mbit/s or more</td><td>Medium</td><td>Sharp picture</td></tr>
          <tr><td><strong>6K | 50p</strong></td><td>8 Mbit/s or more</td><td>High · VR135, F135 or F120</td><td>Sharp and smooth</td></tr>
          <tr><td><strong>8K | 30p</strong></td><td>11 Mbit/s or more</td><td>High</td><td>Sharpest picture</td></tr>
        </tbody></table></div>
      <p class="note"><b>6K and 8K</b> are sent in HEVC: YouTube accepts it, some servers do not. No picture on your platform? Use 4K.</p>
    </section>

    <section class="panel">
      <h2>Picture</h2>
      <p class="sub">Chosen on the Live screen, before Start: fisheyes on the first row, equirectangular pictures on the second. Left and right eye side by side.</p>
      <div class="cards3">
        <div><b>Equirectangular VR180</b>180° each eye: the standard VR180 picture, horizon kept level.</div>
        <div><b>Equirectangular VR135</b>The central 135° of each eye: just as sharp, lighter to stream, cooler camera. Horizon kept level.</div>
        <div><b>Fisheye F180</b>The two raw lens circles, for software that converts them itself.</div>
        <div><b>Fisheye F135</b>A square fisheye of 135° across each eye, horizon kept level. The corners, beyond 90° from the centre, are black.</div>
        <div><b>Fisheye F120</b>A square fisheye of 120° across each eye that fills the square, horizon kept level.</div>
      </div>
      <p class="note"><b>F135 and F120</b> suit platforms and players whose VR rooms expect a square fisheye per eye. Like VR135, they send 56 % of VR180's pixels.</p>
      <div class="table-wrap"><table>
        <thead><tr><th>Picture size</th><th>4K</th><th>6K</th><th>8K</th></tr></thead>
        <tbody>
          <tr><td>VR180</td><td>3840 × 1920</td><td>5760 × 2880</td><td>7680 × 4320</td></tr>
          <tr><td>VR135, F135, F120</td><td>2880 × 1440</td><td>4320 × 2160</td><td>5760 × 2880</td></tr>
        </tbody></table></div>
      <div class="step"><h3><span class="n">!</span>6K | 50p: VR135, F135 or F120</h3><p>Fisheye F180 and VR180 are greyed out: they would heat the camera too fast.</p>""" +
     shot("setup-6k50", "Live setup in 6K 50p: Fisheye F180 and Equirectangular VR180 greyed out", [(160, 268, "Greyed out in 6K50")]) + """</div>
      <p class="note"><b>Camera sound:</b> the camera's microphones in stereo. Off sends video only.</p>
    </section>

    <section class="panel">
      <h2>Network</h2>
      <div class="cards3">
        <div><b>Automatic bitrate</b>The camera measures your upload before each Live and uses 80 % of it, up to 15 Mbit/s in 4K and 10 Mbit/s in 6K and 8K.</div>
        <div><b>5 GHz, channels 36–48</b>Other 5 GHz channels (DFS) may switch during a Live and cause a pause.</div>
        <div><b>Drops</b>If the Wi-Fi drops, the camera reconnects for up to 60 s and the Live resumes on its own.</div>
      </div>
      <details><summary>Secure rtmps:// servers and the camera clock</summary><div><p>A secure connection needs the right date and time. The camera sets its clock from the Internet when it joins Wi-Fi. If it says <em>Camera date and time are wrong</em>, wait a minute on Wi-Fi and press REC again.</p></div></details>
    </section>
""", 2)

# ---------------------------------------------------------------- 3. webcam
page("webcam", "VR webcam for OBS",
     "Use the QooCam 3 Ultra as a VR180, VR135 or fisheye source in OBS Studio over Wi-Fi, with VRadical.",
     """
    <section class="panel">
      <h2>The camera as a VR source in OBS</h2>
      <p class="sub">Over Wi-Fi: no cable and no extra software. The computer must be on the same network as the camera.</p>
      """ + step(1, "Turn on Webcam VR", "Camera settings → <strong>USB</strong> → <strong>Webcam VR</strong> (1). No cable is needed: this choice opens the picture to OBS.",
                 shot("usb-webcam", "Camera USB settings with Webcam VR selected", [(585, 236, "1")]) +
                 '<p class="note">Then select the <strong>VRadical Live</strong> mode and a resolution. The camera shows the address for OBS, for example <strong>Webcam VR · OBS: http://192.168.1.110:38558</strong>.</p>') +
     step(2, "Add the camera to OBS", "In OBS: <strong>Sources → + → Media Source</strong>, then fill in:",
          """<div class="obs"><div class="bar">Properties for “QooCam 3 Ultra”</div>
          <div class="row"><span>Local File</span><span><span class="box"></span>unticked</span></div>
          <div class="row"><span>Input</span><span class="val">http://192.168.1.110:38558/vr180</span></div>
          <div class="row"><span>Input Format</span><span class="val">mpegts</span></div>
          <div class="row"><span>Network Buffering</span><span class="val">1 MB</span></div>
          <div class="row"><span>Reconnect Delay</span><span class="val">2 s</span></div></div>
          <p class="note">Use the camera's own address, followed by <code>/vr180</code>, or <code>/vr135</code>, <code>/fisheye</code> (F180), <code>/f135</code> or <code>/f120</code>. In 6K | 50p, <code>/vr180</code> and <code>/fisheye</code> give VR135.</p>
          <p class="note warn"><b>Mac:</b> when macOS asks whether OBS may find devices on your local network, click <strong>Allow</strong>. Missed it? System Settings → Privacy &amp; Security → Local Network → OBS on, then restart OBS.</p>""") +
     step(3, "Set the OBS canvas", "<strong>Settings → Video</strong>: Base and Output resolution to the picture size, FPS to the camera's frame rate.",
          """<div class="table-wrap"><table>
          <thead><tr><th>Camera</th><th>VR180</th><th>VR135, F135, F120</th></tr></thead>
          <tbody><tr><td>4K</td><td>3840 × 1920</td><td>2880 × 1440</td></tr>
          <tr><td>6K</td><td>5760 × 2880</td><td>4320 × 2160</td></tr>
          <tr><td>8K</td><td>7680 × 4320</td><td>5760 × 2880</td></tr></tbody></table></div>""") + """
    </section>

    <section class="panel">
      <h2>Is it working?</h2>
      """ + check("The camera shows <strong>Webcam VR on · 4K30 · VR180</strong>.",
                  "OBS shows the picture: two eyes side by side.") + """
      <details><summary>Start, pause and stop</summary><div><ul>
        <li>The camera starts when OBS connects and stops 20 s after OBS lets go.</li>
        <li><strong>REC</strong> on the camera pauses the webcam; REC again resumes.</li>
        <li>New resolution: pause with REC, choose it, press REC, update the OBS canvas.</li>
        <li>No picture one day? The router may have given the camera a new address: read it on the camera and correct the Input.</li></ul></div></details>
      <details><summary>Over USB, for the steadiest picture</summary><div><ol>
        <li>An empty file named <code>MACHINE_DEBUG</code> must be at the root of the camera's microSD card (the VRadical Q3U Installer explains how).</li>
        <li>Connect a USB <em>data</em> cable and keep Webcam VR selected.</li>
        <li>Open <code>Q3U-Webcam.command</code> (Mac) or <code>Q3U-Webcam-Windows.cmd</code> (Windows) from the installer and leave it open.</li>
        <li>In OBS use <code>http://127.0.0.1:38558/vr180</code> as Input.</li></ol></div></details>
      <p class="note warn"><b>Privacy:</b> while Webcam VR is selected, anyone on your Wi-Fi can open the picture. Choose another USB mode when you are done.</p>
    </section>

    <section class="panel">
      <h2>Then stream from OBS</h2>
      <p class="sub">Add titles and scenes, then <strong>Settings → Stream</strong> with your platform's key, and <strong>Start Streaming</strong>. HEVC or AV1 if your platform accepts them.</p>
    </section>
""", 3)

# ---------------------------------------------------------------- 4. heat + messages
MESSAGES = [
    ("Connect the camera to Wi-Fi (…) to go live", "Connect the camera to a Wi-Fi network with Internet."),
    ("For Live, select 4K 30p or 60p, 6K 30p or 50p, or 8K 30p", "Choose one of the five Live resolutions."),
    ("Invalid address: rtmp:// or rtmps://, application and stream key", "Check the server URL and the key."),
    ("Upload too slow for 6K50: 4.2 Mbps measured, 8 Mbps needed", "Move closer to the router or choose a lower resolution."),
    ("Network test failed. Try again.", "Check the Internet connection, press REC again."),
    ("Camera date and time are wrong: secure connection refused", "Wait a minute on Wi-Fi, or set the date and time."),
    ("Cannot connect to the server", "Check the URL, the port, and that the server is running."),
    ("The server refused the stream (…)", "Check the key; on some platforms, create the live event first."),
    ("Connection lost: reconnecting…", "Nothing: the Live resumes on its own."),
    ("Live interrupted: connection lost", "No network for 60 s. Check the Wi-Fi, press REC."),
    ("Live is busy (phone session or recovery in progress)", "Stop the Live in the VRadical app, or wait a few seconds."),
    ("Stopped: camera at 85 °C, let it cool", "Let the camera cool, see above."),
    ("Camera too hot (83 °C): wait until it is below 80 °C", "Wait until the temperature turns white."),
    ("OBS is waiting: select the Live mode", "Select the VRadical Live mode and a resolution."),
    ("Webcam VR stopped", "Press REC to resume."),
]
page("help", "Heat and camera messages",
     "QooCam 3 Ultra with VRadical: the 85 °C heat stop and what each camera message means.",
     """
    <section class="panel">
      <h2>Heat</h2>
      <p class="sub">A Live keeps both sensors and the encoder busy without a break. The camera protects itself:</p>
      <div class="heat">
        <div><strong>80 °C</strong>the temperature on the screen turns red</div>
        <div class="hot"><strong>85 °C</strong>for 10 s: the camera stops the Live or the webcam</div>
        <div><strong>&lt; 80 °C</strong>needed to start again</div>
      </div>
      <p class="note"><b>The reading drops fast</b> once streaming stops, but the camera body stays hot and the next Live reaches 85 °C sooner. Let it cool a few minutes, or switch to 4K | 30p.</p>
      <p class="note"><b>To stream longer:</b> 4K | 30p, VR135, F135 or F120 rather than VR180, no case, no direct sun, and a small fan pointed at the camera.</p>
    </section>

    <section class="panel" id="messages">
      <h2>Camera messages</h2>
      <div class="table-wrap"><table>
        <thead><tr><th>Message</th><th>What to do</th></tr></thead>
        <tbody>
""" + "".join(f'          <tr><td class="msg">{m}</td><td>{d}</td></tr>\n' for m, d in MESSAGES) + """        </tbody></table></div>
    </section>

    <section class="panel">
      <h2>Good to know</h2>
      <div class="cards3">
        <div><b>11 languages</b>The Live screens follow the camera's language.</div>
        <div><b>No copy on the card</b>A Live is not recorded on the microSD card: record it on your platform or in OBS.</div>
        <div><b>Recording unchanged</b>The Video mode records as before. Only the Live mode turns REC into a Live.</div>
        <div><b>Factory software</b>Restore in VRadical Q3U Jailbreak, or the VRadical Q3U Installer, brings it back at any time; settings and files are kept.</div>
        <div><b>Updates</b>0.5.0 installs over an earlier VRadical (0.3.0 to 0.4.2); camera settings, calibration and card files are kept.</div>
      </div>
    </section>
""", 4)
print("ok")
