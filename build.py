#!/usr/bin/env python3
"""Assemble mwacoustic.com from Diane Meier's 'MW Acoustics Website' doc (Sep 10 2026) + Brand Guide WE02. No new copy — see COPY-SOURCES.md."""
import html, pathlib, re, hashlib, urllib.error, urllib.parse, urllib.request
ROOT=pathlib.Path(__file__).parent; SITE=ROOT/"site"; E=html.escape
NAV=[("Home","index.html"),("About","about.html"),("Products","products.html"),("Software","software.html"),("Press","press.html"),("Contact","contact.html")]
LINES=[  # Bennett, "Speaker Hardware products" email 2026-09-10; only Neodymium is live
 ("Ferrite","ferrite",False),("Alnico","alnico",False),("Neodymium","neodymium",True),("Field Coil","fieldcoil",False)]
COMPONENTS=[  # file, alt — one of each part type, four manufacturers; photos from the app's own authorised supplier catalog (see COPY-SOURCES.md)
 ("bc-de250.jpg","B&C DE250 compression driver"),("dayton-cf50n.jpg","Dayton Audio CF50N carbon-fibre midrange"),("eminence-delta12a.jpg","Eminence Delta-12A woofer"),
 ("jantzen-superior-zcap.jpg","Jantzen Audio Superior Z-Cap capacitor"),("jantzen-air-core-coil.jpg","Jantzen Audio air-core inductor"),("jantzen-mox-resistor.jpg","Jantzen Audio MOX resistor")]
COMPONENTS_NOTE="SDS has a full catalog of verified and measured components."
ATTRS=["Neodymium Magnet topology","Carbon Fiber diaphragms on all drivers","Transmission line nested cabinet","Advanced 3D Printing","CNC Machined Aluminum","Constrained layer damping","Acoustic Lens and Horn"]
ATTR_IMG=["neodymium.jpg","carbon-fiber.jpg","transmission-line.jpg","3d-printing.jpg","cnc-aluminum.jpg","damping.jpg","lens-horn.jpg"]  # site/assets/img/attrs/ — sources in COPY-SOURCES.md

def nav_html(current):
    items=[]
    for l,h in NAV:
        cur=' aria-current="page"' if h==current else ''
        if l=="Products":
            menu="".join(
                f'<li><a href="products.html#{s}">{E(n)}</a></li>' if live else
                f'<li><a class="soon" href="products.html#{s}" aria-disabled="true">{E(n)}<small>Coming soon</small></a></li>'
                for n,s,live in LINES)
            items.append(f'<li><a href="{h}"{cur}>Products</a><ul class="menu">{menu}</ul></li>')
        else: items.append(f'<li><a href="{h}"{cur}>{E(l)}</a></li>')
    return "".join(items)

CSS_VER=hashlib.md5((SITE/"assets/styles.css").read_bytes()).hexdigest()[:8]

def clean_urls(html, fn, domain="mwacoustic.com"):
    """Extensionless internal links (GitHub Pages serves /x for x.html) + canonical tag."""
    html = re.sub(r'href="index\.html(#[^"]*)?"', lambda m: 'href="/%s"' % (m.group(1) or ""), html)
    html = re.sub(r'href="([a-z0-9-]+)\.html(#[^"]*)?"', lambda m: 'href="/%s%s"' % (m.group(1), m.group(2) or ""), html)
    html = re.sub(r'href="https://(mwacoustic\.com|meierwerks\.com)/([a-z0-9-]+)\.html(#[^"]*)?"', lambda m: 'href="https://%s/%s%s"' % (m.group(1), m.group(2), m.group(3) or ""), html)
    slug = "" if fn == "index.html" else fn[:-5]
    canon = '<link rel="canonical" href="https://%s/%s">' % (domain, slug)
    if 'rel="canonical"' not in html:
        html = re.sub(r'(</title>)', r'\1' + canon, html, count=1)
    return html

# ---------- Discoverability layer (2026-09-17) ----------
# Every description/OG string below is EXISTING approved copy, reused verbatim from the constants in this file
# (Diane's doc / Bennett's emails — see COPY-SOURCES.md). Invariant 1 holds: no new sentences were written here.
DOMAIN="mwacoustic.com"; SITE_URL=f"https://{DOMAIN}"
# Fill these the day the accounts exist; empty string = tag is not emitted at all.
MEASURE={"ga4":"G-1T8K0LCD7F", "meta_pixel":"1951583152912310", "gsc_verify":"", "bing_verify":""}
OG_DEFAULT="assets/img/hero-neo1-card.jpg"

def measurement_head():
    t=[]
    if MEASURE["gsc_verify"]: t.append(f'<meta name="google-site-verification" content="{E(MEASURE["gsc_verify"])}">')
    if MEASURE["bing_verify"]: t.append(f'<meta name="msvalidate.01" content="{E(MEASURE["bing_verify"])}">')
    return "".join(t)

def measurement_body():
    """GA4 + Meta Pixel behind an opt-in cookie notice (2026-09-29, Bennett: "solve them all" on the legal-traps audit).
    NOTHING third-party loads before the visitor presses Accept: no gtag, no fbevents, no noscript pixel (a noscript
    <img> fires without consent, so it is gone). Decline, or a withdrawn Accept, clears the _ga/_gid/_fbp cookies.
    A Global Privacy Control signal blocks the Meta Pixel even after Accept (CCPA: GPC = opt-out of sale/sharing).
    The footer's "Cookie choices" link reopens the notice. Choice lives in localStorage under mw-consent-v1."""
    if not (MEASURE["ga4"] or MEASURE["meta_pixel"]): return ""
    g=E(MEASURE["ga4"]); p=E(MEASURE["meta_pixel"])
    notice='We would like to use Google Analytics and the Meta Pixel to count visits and measure our ads. They set cookies and send your IP address and the pages you view to Google and Meta. Nothing loads unless you accept. <a href="privacy.html">Privacy Policy</a>'
    return ('<div id="mw-consent" class="consent" role="dialog" aria-label="Cookie choices" hidden><p>'+notice+'</p>'
            '<div class="consent-actions"><button type="button" data-consent="granted">Accept</button>'
            '<button type="button" data-consent="denied">Decline</button></div></div>'
            '<script>(function(){var K="mw-consent-v1",G="'+g+'",P="'+p+'",el=document.getElementById("mw-consent"),on=false;'
            'var gpc=navigator.globalPrivacyControl===true;'
            'function get(){try{return localStorage.getItem(K)}catch(e){return null}}'
            'function put(v){try{localStorage.setItem(K,v)}catch(e){}}'
            'function add(src){var t=document.createElement("script");t.async=true;t.src=src;document.head.appendChild(t)}'
            'function load(){if(on)return;on=true;'
            'if(G){add("https://www.googletagmanager.com/gtag/js?id="+G);window.dataLayer=window.dataLayer||[];'
            'window.gtag=function(){dataLayer.push(arguments)};gtag("js",new Date());gtag("config",G);}'
            'if(P&&!gpc){!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?'
            'n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;'
            'n.version="2.0";n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];'
            's.parentNode.insertBefore(t,s)}(window,document,"script","https://connect.facebook.net/en_US/fbevents.js");'
            'fbq("init",P);fbq("track","PageView");}}'
            'function wipe(){document.cookie.split(";").forEach(function(c){var n=c.split("=")[0].trim();'
            'if(/^(_ga|_gid|_gat|_fbp|_fbc)/.test(n)){var h=location.hostname.split(".");for(var i=0;i<h.length-1;i++){'
            'var d=h.slice(i).join(".");document.cookie=n+"=;expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/;domain="+d;}'
            'document.cookie=n+"=;expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/";}})}'
            'var c=get();if(c==="granted")load();else{if(c==="denied")wipe();else el.hidden=false;}'
            'el.addEventListener("click",function(e){var b=e.target.closest("[data-consent]");if(!b)return;'
            'var v=b.getAttribute("data-consent");put(v);el.hidden=true;if(v==="granted")load();else{wipe();if(on)location.reload();}});'
            'document.addEventListener("click",function(e){if(e.target.closest("[data-consent-open]")){e.preventDefault();el.hidden=false;}});'
            'document.addEventListener("click",function(e){var a=e.target.closest("a[data-download-platform]");if(!a)return;'
            'var platform=a.getAttribute("data-download-platform")||"unknown";'
            'if(window.gtag)gtag("event","software_download_click",{platform:platform,link_url:a.href,page:location.pathname});'
            'if(window.fbq)fbq("trackCustom","SoftwareDownloadClick",{platform:platform,page:location.pathname});},true);'
            '})();</script>')

def jsonld(*blocks):
    import json
    return "".join('<script type="application/ld+json">%s</script>' % json.dumps(b, ensure_ascii=False) for b in blocks if b)

ORG_LD={"@context":"https://schema.org","@type":"Organization","name":"MW Acoustics",
 "url":SITE_URL,"logo":f"{SITE_URL}/assets/logos/division-acoustics-black.svg",
 "email":"info@meierwerks.com","parentOrganization":{"@type":"Organization","name":"MeierWerks Inc.","url":"https://meierwerks.com/"},
 "address":{"@type":"PostalAddress","addressLocality":"Kent","addressRegion":"CT","addressCountry":"US"}}

def shell(title, body, current=None, desc="MW Acoustics. A Completely Fresh and Blended Take on Audio.", og_image=None, ld=None, og_type="website"):
    img=f"{SITE_URL}/{og_image or OG_DEFAULT}"
    social=(f'<meta property="og:site_name" content="MW Acoustics"><meta property="og:type" content="{og_type}">'
            f'<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">'
            f'<meta property="og:image" content="{E(img)}"><meta property="og:locale" content="en_US">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}">'
            f'<meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{E(img)}">')
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><meta name="theme-color" content="#121211">
{social}{measurement_head()}{jsonld(*(ld or []))}
<link rel="icon" href="favicon.ico?v=2" sizes="any"><link rel="icon" href="assets/logos/tile-acoustics-green.svg?v=2" type="image/svg+xml"><link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png?v=2"><link rel="icon" type="image/png" sizes="192x192" href="icon-192.png?v=2"><link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png?v=2">
<link rel="stylesheet" href="assets/styles.css?v={CSS_VER}"></head>
<body>
<header class="site-header"><div class="wrap">
<a class="brand" href="index.html" aria-label="MW Acoustics home"><img class="tile" src="assets/logos/tile-acoustics-green.svg" alt=""><img class="divname" src="assets/logos/division-acoustics-white.svg" alt="MW Acoustics"></a>
<nav aria-label="Primary"><ul class="nav">{nav_html(current)}</ul></nav>
</div></header>
<main>{body}</main>
<footer class="site-footer"><div class="wrap">
<img src="assets/logos/mw-stamp+wordmark-white.svg" alt="MeierWerks">
<div><ul>{"".join(f'<li><a href="{h}">{E(l)}</a></li>' for l,h in NAV)}<li><a href="privacy.html">Privacy</a></li><li><a href="terms.html">Terms</a></li><li><a href="support.html">Support</a></li><li><a href="#cookie-choices" data-consent-open>Cookie choices</a></li><li><a href="https://meierwerks.com/">MeierWerks</a></li></ul>
<p class="fine">MW Acoustics is a division of MeierWerks Inc. &nbsp;·&nbsp; Kent, CT USA &nbsp;·&nbsp; <a href="mailto:info@meierwerks.com">info@meierwerks.com</a></p></div>
<div class="right">© MeierWerks Inc. All rights reserved.</div>
</div></footer>
{measurement_body()}
</body></html>'''

ABOUT_H="MW Acoustics. A Completely Fresh and Blended Take on Audio"
ABOUT_P=["Developing both hardware and software with an ear to heritage quality and an eye to modern efficiency.",
 "Our speakers incorporate new and patented materials from horn design to composites, to push the boundaries of what’s possible with an unsurpassed quality of sound.",
 "We offer software solutions, powered by WRKS, that allow anyone – from layman to professional – to design and develop the audio products of their own imagination."]
NEO_P=["MW’s hand-crafted Neo line incorporates new and patented materials from horn design to composites with revolutionary processes in manufacturing. Neo is designed to push the boundaries of what’s possible when the newest technologies are blended with heritage identity – all toward an unsurpassed quality of sound.",
 "Our Neo line incorporates: Neodymium Magnet Technology. Carbon Fiber diaphragms on all drivers. Transmission line nested cabinet. Advanced 3D Printing. CNC Machined Jewel-Quality Aluminum. Constrained layer damping. Acoustic Lens and Horn."]
NEO1_P="Neo-One, the first of the speakers to be released, is a hand-crafted, mid-sized, floor standing speaker with jewel-like detailing, and an elegant shape inspired by both the elegance of the past and the efficiency of the future. Our bead blasted aluminum satin finish contrasts with hand-rubbed, high-gloss lacquered panels, polished aluminum chamfers, and tactile leveling adjusters, in an unparalleled fit and finish reminiscent of the finest standards in craftsmanship. All designed in the service of a matchless sound quality that’s second to none."  # Diane, updated copy 2026-09-15
NEO2="A more compact bookshelf model"
NEO3="Neo-Three is the flagship of the Neo line, offering uncompromised build quality and fidelity for the most discerning listener."  # Bennett, chat, 2026-09-14 (replaces Diane's "larger floor model" line)
SDS_H1="All the Tools, Products, Tests, and Visualized Process to Build Your Own Speaker"
SDS_P="SDS, our Speaker Design Suite, powered by WRKS, allows anyone – from layman to professional – to build their own speaker. SDS is a highly intuitive program combining real-time data (from costs, to size, to materials) with onscreen visualization and sound testing."
SDS_QUOTE=("Quite frankly, it’s like nothing you’ve ever seen before.","Jay Lee")  # Diane, updated copy 2026-09-15
SDS_TAG="The Power of an Engineering Studio in the Palm of Your Hand"  # Diane, updated copy 2026-09-15
SDS_H2="The world of DIY sound just took a major leap forward"
APPSTORE="https://apps.apple.com/us/app/sds-speaker-design-suite/id6788087317"   # Bennett, chat, 2026-09-14
WINDOWS_VERSION="1.1.4.0"
WINDOWS_X64_DOWNLOAD="https://meierwerkssdsdownloads.blob.core.windows.net/windows/SDS-1.1.4.0-x64-4d4294f6830d53b1003ed140d8402f1ff7fed44ecd58e6bbc118302f7e20173f.msix"   # Immutable, final-SHA Azure blob URL only.
WINDOWS_ARM64_DOWNLOAD="https://meierwerkssdsdownloads.blob.core.windows.net/windows/SDS-1.1.4.0-arm64-f4d199a77c9f0890115f47846895fd7b65ccf1092c9db32db17d11eae0b5673e.msix" # Immutable, final-SHA Azure blob URL only.
WINDOWS_X64_SHA256="4d4294f6830d53b1003ed140d8402f1ff7fed44ecd58e6bbc118302f7e20173f"     # Full 64-character lowercase package digest.
WINDOWS_ARM64_SHA256="f4d199a77c9f0890115f47846895fd7b65ccf1092c9db32db17d11eae0b5673e"   # Full 64-character lowercase package digest.
WINDOWS_BLOB_ORIGIN="https://meierwerkssdsdownloads.blob.core.windows.net"
WINDOWS_DOWNLOAD_TIMEOUT_SECONDS=120
WINDOWS_DOWNLOAD_CHUNK_BYTES=8*1024*1024

def windows_asset_shape_valid(url, digest, architecture):
    if architecture not in ("x64", "arm64"): return False
    if not re.fullmatch(r"[0-9a-f]{64}", digest): return False
    parsed=urllib.parse.urlsplit(url)
    origin=urllib.parse.urlsplit(WINDOWS_BLOB_ORIGIN)
    if (parsed.scheme, parsed.netloc, parsed.query, parsed.fragment) != (origin.scheme, origin.netloc, "", ""): return False
    # Match the immutable filename emitted by Sign-SDSDirectRelease.ps1.
    expected=f"/windows/SDS-{WINDOWS_VERSION}-{architecture}-{digest}.msix"
    return parsed.path == expected

class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def verify_remote_windows_asset(url, digest, architecture):
    """Read the public Azure blob itself and fail unless its immutable-name digest matches its bytes."""
    request=urllib.request.Request(url, headers={
        "Accept-Encoding":"identity",
        "User-Agent":"mwacoustic-release-verifier/1",
    })
    try:
        with urllib.request.build_opener(_NoRedirect()).open(
                request, timeout=WINDOWS_DOWNLOAD_TIMEOUT_SECONDS) as response:
            if getattr(response, "status", None) != 200:
                raise RuntimeError(f"HTTP {getattr(response, 'status', 'unknown')}")
            if response.geturl() != url:
                raise RuntimeError("redirected away from the pinned Azure blob URL")
            encoding_values=response.headers.get_all("Content-Encoding") or []
            if len(encoding_values) > 1:
                raise RuntimeError("ambiguous Content-Encoding headers")
            if encoding_values and encoding_values[0].strip().lower() != "identity":
                raise RuntimeError(f"unexpected Content-Encoding {encoding_values[0]!r}")
            if response.headers.get_all("Transfer-Encoding"):
                raise RuntimeError("unexpected Transfer-Encoding header")
            if response.headers.get_all("Content-Range"):
                raise RuntimeError("unexpected Content-Range header")
            length_values=response.headers.get_all("Content-Length") or []
            if len(length_values) != 1:
                raise RuntimeError("missing or ambiguous Content-Length")
            expected_length_raw=length_values[0]
            expected_length_raw=expected_length_raw.strip()
            if not re.fullmatch(r"[1-9][0-9]*", expected_length_raw):
                raise RuntimeError(f"invalid Content-Length {expected_length_raw!r}")
            expected_length=int(expected_length_raw)
            package_hash=hashlib.sha256(); byte_count=0; prefix=b""
            while True:
                chunk=response.read(WINDOWS_DOWNLOAD_CHUNK_BYTES)
                if not chunk: break
                if len(prefix) < 4: prefix=(prefix+chunk)[:4]
                package_hash.update(chunk); byte_count+=len(chunk)
    except (OSError, ValueError, urllib.error.URLError) as exc:
        raise RuntimeError(f"could not verify public {architecture} package: {exc}") from exc
    if prefix != b"PK\x03\x04":
        raise RuntimeError(f"public {architecture} asset is not an MSIX/ZIP payload")
    if byte_count != expected_length:
        raise RuntimeError(f"public {architecture} package length changed while reading")
    actual_digest=package_hash.hexdigest()
    if actual_digest != digest:
        raise RuntimeError(
            f"public {architecture} package SHA-256 mismatch: expected {digest}, got {actual_digest}")
    print(f"verified public Windows {architecture} package: {byte_count} bytes, SHA-256 {actual_digest}")

_windows_release_inputs=(WINDOWS_X64_DOWNLOAD, WINDOWS_ARM64_DOWNLOAD,
                         WINDOWS_X64_SHA256, WINDOWS_ARM64_SHA256)
if any(_windows_release_inputs) and not all(_windows_release_inputs):
    raise RuntimeError("Windows release configuration is partial; supply both URLs and both SHA-256 values or leave all four blank")
WINDOWS_RELEASE_READY=False
if all(_windows_release_inputs):
    if not windows_asset_shape_valid(WINDOWS_X64_DOWNLOAD, WINDOWS_X64_SHA256, "x64"):
        raise RuntimeError("Windows x64 release URL/SHA configuration is not immutable and valid")
    if not windows_asset_shape_valid(WINDOWS_ARM64_DOWNLOAD, WINDOWS_ARM64_SHA256, "arm64"):
        raise RuntimeError("Windows ARM64 release URL/SHA configuration is not immutable and valid")
    if WINDOWS_X64_DOWNLOAD == WINDOWS_ARM64_DOWNLOAD:
        raise RuntimeError("Windows x64 and ARM64 release URLs must be distinct")
    verify_remote_windows_asset(WINDOWS_X64_DOWNLOAD, WINDOWS_X64_SHA256, "x64")
    verify_remote_windows_asset(WINDOWS_ARM64_DOWNLOAD, WINDOWS_ARM64_SHA256, "arm64")
    WINDOWS_RELEASE_READY=True
WINDOWS_DOWNLOAD="/download/windows" if WINDOWS_RELEASE_READY else ""
WINDOWS_DISCLOSURE="Windows 11 · x64 and ARM64" if WINDOWS_RELEASE_READY else ""
SDS_PLATFORM="SDS is a desktop application for Mac and Windows. A companion iOS app is available with limited capability; for full functionality, use the desktop version."

def download_badges(*, include_windows=False):
    apple='''<a class="store-badge apple" href="%s" rel="noopener" data-download-platform="apple" aria-label="Download SDS on the Apple App Store"><span class="store-mark apple-mark" aria-hidden="true"></span><span class="store-copy"><span class="store-kicker">Download on the</span><span class="store-title">App Store</span></span></a>''' % APPSTORE
    if not include_windows or not WINDOWS_RELEASE_READY:
        return '<div class="download-stack" role="group" aria-label="Download SDS">%s</div>' % apple
    copy='''<span class="store-mark windows-mark" aria-hidden="true"></span><span class="store-copy"><span class="store-kicker">Download for</span><span class="store-title">Windows</span></span>'''
    windows='<a class="store-badge windows" href="%s" data-download-platform="windows" aria-label="Choose a Windows download for SDS">%s</a>' % (E(WINDOWS_DOWNLOAD), copy)
    disclosure='<p class="windows-release-note">%s</p>' % E(WINDOWS_DISCLOSURE)
    legal='<p class="windows-legal-links"><a href="/terms/windows">Windows Terms of Use</a><span aria-hidden="true">·</span><a href="/privacy/windows">Windows Privacy Policy</a></p>'
    return '<div class="download-stack" role="group" aria-label="Download SDS">%s%s%s%s</div>' % (apple, windows, disclosure, legal)

def about_block(): return f'<h2>{E(ABOUT_H)}</h2><hr class="rule" style="margin-bottom:22px">' + "".join(f'<p class="lead">{E(p)}</p>' for p in ABOUT_P)

home=f'''
<section class="hero-photo"><img src="assets/img/hero-full.webp" alt="Neo One" style="object-position:center 22%"><div class="caption"><p class="eyebrow" style="color:var(--gold)">MW Acoustics</p><h1>A Completely Fresh and Blended Take on Audio</h1></div></section>
<section><div class="wrap split"><div><h2>{E(ABOUT_H)}</h2><hr class="rule" style="margin-bottom:22px"><p class="lead">{E(ABOUT_P[0])}</p><div class="buttons"><a href="about.html">About</a></div></div><img src="assets/img/neo1-light-quarter.webp" alt="Neo One" loading="lazy"></div></section>
<section class="band-black"><div class="wrap"><p class="eyebrow" style="color:var(--gold)">Products</p><h2 style="color:var(--warm-white)">The Neo Line</h2><p class="lead" style="margin-top:14px;color:var(--warm-white)">{E(NEO_P[0])}</p>
<div class="neo-trio">
<figure><img src="assets/img/neo1-studio-quarter.jpg" alt="Neo One"><figcaption>Neo One<small>Available now</small></figcaption></figure>
<figure class="hidden"><img src="assets/img/neo-two-satin.jpg" alt="Neo Two, under cover"><figcaption>Neo Two<small>Coming soon</small></figcaption></figure>
<figure class="hidden"><img src="assets/img/neo-three-satin.jpg" alt="Neo Three, under cover"><figcaption>Neo Three<small>Coming soon</small></figcaption></figure>
</div><div class="buttons"><a href="products.html">The Neo Line</a></div></div></section>
<section class="sds-hero"><img class="bg" src="assets/img/sds/sds-crossover-schematic.webp" alt="SDS crossover workspace"><div class="over"><img src="assets/logos/sds-mark.svg" alt="SDS"><p class="eyebrow" style="color:var(--gold)">Software · SDS : Speaker Design Suite</p><h2>{E(SDS_H1)}</h2><div class="buttons"><a href="software.html">Software</a>{download_badges()}</div></div></section>
'''
about=f'''
<section class="hero-photo"><img src="assets/img/cab-front.webp" alt=""><div class="caption"><p class="eyebrow" style="color:var(--gold)">About</p><h1>{E(ABOUT_H)}</h1></div></section>
<section><div class="wrap split"><div>{"".join(f'<p class="lead">{E(p)}</p>' for p in ABOUT_P)}<p class="poweredby" style="--pb:20px;margin-top:22px"><img class="pb-text" src="assets/logos/powered-by-black.svg" alt="Powered by"><img class="pb-logo" src="assets/logos/wrks-color.svg" alt="WRKS"></p></div><img src="assets/img/cab-internal.webp" alt="" loading="lazy"></div></section>
'''
lines_html="".join(
  f'<a class="line-card{" live" if live else ""}" href="#{s}"><img src="assets/img/range/{s}-floorstander.png" alt=""><div class="cap"><div class="nm">{E(n)}</div>' + ('<div class="sub">The Neo Line</div>' if live else '<span class="soon-pill">Coming soon</span>') + '</div></a>'
  for n,s,live in LINES)
products=f'''
<section id="neodymium" class="band-black"><div class="wrap"><p class="eyebrow" style="color:var(--gold)">Products</p><h1 style="color:var(--warm-white);font-size:clamp(40px,5.5vw,76px)">The Neo Line</h1>
<p class="lead" style="margin-top:14px;color:var(--warm-white)">{E(NEO_P[0])}</p><p style="color:var(--warm-white)">{E(NEO_P[1])}</p>
<ul class="attrs" style="--c:var(--warm-white)">{"".join(f'<li style="border-color:var(--silver);color:var(--warm-white)"><img src="assets/img/attrs/{img}" alt="" loading="lazy"><span class="n">{i:02d}</span>{E(a)}</li>' for i,(a,img) in enumerate(zip(ATTRS,ATTR_IMG),1))}</ul>
<div class="neo-trio">
<figure><img src="assets/img/neo1-studio-quarter.jpg" alt="Neo One"><figcaption>Neo One<small>Available now</small></figcaption></figure>
<figure class="hidden"><img src="assets/img/neo-two-satin.jpg" alt="Neo Two, under cover"><figcaption>Neo Two<small>Coming soon</small></figcaption></figure>
<figure class="hidden"><img src="assets/img/neo-three-satin.jpg" alt="Neo Three, under cover"><figcaption>Neo Three<small>Coming soon</small></figcaption></figure>
</div></div></section>
<section id="neo-one"><div class="wrap"><div style="display:flex;align-items:center;gap:22px;flex-wrap:wrap"><img src="assets/logos/neo-one-mark.svg" alt="NEO • ONE" style="width:120px;height:auto"><div><p class="eyebrow">Neo One</p><h2>Neo-One</h2></div></div><hr class="rule" style="margin-bottom:22px"><p class="lead">{E(NEO1_P)}</p>
<div class="gallery"><img class="wide" src="assets/img/neo1-studio-above.webp" alt="Neo One" loading="lazy" style="object-position:center 40%"><img src="assets/img/neo1-studio-side.jpg" alt="" loading="lazy"><img src="assets/img/neo1-light-rear.jpg" alt="" loading="lazy"><img src="assets/img/cab-front.webp" alt="" loading="lazy"><img src="assets/img/cab-internal.webp" alt="" loading="lazy"><img src="assets/img/cab-assembly-v85.webp" alt="" loading="lazy"></div>
<p class="label" style="margin-top:36px">Coming soon</p>
<div class="coming"><div class="item"><div class="nm">Neo-Two</div><p>{E(NEO2)}</p></div><div class="item"><div class="nm">Neo-Three</div><p>{E(NEO3)}</p></div></div>
<div class="buttons"><a href="contact.html">Inquire</a></div></div></section>
<section class="tight" style="border-top:1px solid var(--rule)"><div class="wrap"><p class="eyebrow">Products</p><h2>Coming soon</h2><hr class="rule">
<div class="lines lines-3">{"".join(f'<a class="line-card" id="{s}" href="#{s}"><img src="assets/img/materials/{s}.jpg" alt="{E(n)} magnet material"><div class="cap"><div class="nm">{E(n)}</div><span class="soon-pill">Coming soon</span></div></a>' for n,s,live in LINES if not live)}</div>
</div></section>
'''


# ---------- Software page: Process / Specs / Compatibility (Bennett, chat, 2026-09-14; facts from the SDS repo docs/81, docs/44, docs/47, project.yml, MW-iOS-App-Scope) ----------
PROCESS=[("Drivers","Pick a driver from the catalog, type in your own Thiele-Small set, trace a manufacturer datasheet PDF, or load FRD and ZMA measurements."),
 ("Crossover","Schematic, live response and dispersion in one document. Choose a filter family from the encyclopedia, tune components, auto-fit ideal to real parts, and read summed SPL, phase, group delay, impedance and the CTA-2034 spinorama as you work."),
 ("Enclosure","Sealed, vented, passive radiator, bandpass, isobaric, transmission line, horn or open baffle. Dial volume and tuning while loading, excursion and port velocity update live."),
 ("Workshop","The 3-D cabinet and fabrication space: materials, finishes, bracing, imported CAD, bill of materials, cut files and a price for the build."),
 ("Simulate","The FEM / BEM cockpit, in six steps: cancellation, diffraction, internal resonance, panel resonance, system radiation and distortion."),
 ("Measure","Close the loop. Capture or import a measurement, gate it, compare measured against predicted, and refine the design.")]
SPECS=[("Crossover and network","Exact nodal (MNA) circuit solver · Butterworth, Linkwitz-Riley and Bessel targets · ladder synthesis to real component values · Zobel and L-pad networks fitted to the measured impedance · filter-topology optimizer · Nelder-Mead auto-fit · CMA-ES, coordinate-descent and NSGA-II multi-objective search with a Pareto trade-off front · active / DSP crossovers with biquad export"),
 ("Enclosures","Sealed, bass reflex, bandpass, passive radiator, isobaric, transmission line, horn and open baffle · Helmholtz port tuning and auto-sizing · ABCD two-port composition for lines and horns · radiation impedance · port flow-noise (chuffing) estimate"),
 ("Horns","Compression-driver horn engine · Western Electric / Altec-style multicell horns · constant-directivity and sculpted-horn solvers · front-loaded horn family · BEM-derived mouth loading · flat-pattern development for fabrication"),
 ("Directivity and diffraction","Analytic baffle diffraction and baffle step · BEM-solved diffraction fed back into the design chart · polar engine with the full CTA-2034 spinorama · directivity balloons · source-cancellation field across every radiating aperture"),
 ("FEM / BEM","2-D exterior BEM validated to under 1 % against analytic solutions · 3-D Helmholtz BEM · interior standing-wave modes · solid-elasticity modal analysis of the assembled cabinet · panel modal solvers · GMRES iterative solver for large meshes"),
 ("Cabinet, materials and structure","In-cabinet coloration transfer per driver · two-way fluid-structure coupling between air and panels · panel radiation · modal decay (ringing) in the time domain · viscous and thermal boundary-layer loss in ports and slots · Johnson-Champoux-Allard model for stuffing · material library with finite wall impedance · structural attachment of hardware and horns · physics-placed bracing, FEM-revalidated"),
 ("Room","Image-source room prediction at the listening position · geometric ray acoustics to any reflection order · placement guidance"),
 ("Large signal","Nonlinear motor: Bl(x), Cms(x), Le(x,i) · suspension nonlinearity · voice-coil thermal model and power compression · magnetostatic solve of the real magnetic circuit · time-domain coupled solver · excursion, port-velocity and power safety gates"),
 ("Time alignment and phase","Frequency-dependent acoustic centre · minimum-phase derivation (Hilbert) · complex acoustic summation with offsets and polarity"),
 ("Measurement","Sweep, RTA, cumulative spectral decay and impedance capture · calibrated microphone profiles · FRD / ZMA import · measured-versus-predicted reconciliation"),
 ("Datasheets and catalog","Datasheet PDF reading: text extraction plus curve tracing with axis calibration and confidence scoring · 340-plus Parts Express / Dayton driver records · live bill of materials with indicative pricing"),
 ("Rendering and fabrication","Metal path-traced photoreal rendering · DXF, STL and STEP cut files from one part list with joinery, pockets and bevels · every exported part checked closed, orientable and positive-volume before it leaves the app"),
 ("MW-Assist","An assistant that observes the design, proposes fixes and applies them through the same actions the interface uses. AI orchestrates; it never simulates.")]
COMPETITORS=["SDS","VituixCAD","Hornresp","REW","COMSOL"]
COMPARE=[("Crossover design from measured FRD / ZMA",[1,1,0,0,0]),
 ("Sealed, vented, PR, bandpass, isobaric, TL, horn, open baffle",[1,2,1,0,2]),
 ("Horn design: compression, multicell, constant-directivity",[1,0,2,0,2]),
 ("Baffle diffraction and CTA-2034 spinorama",[1,1,0,0,2]),
 ("BEM / FEM on the real cabinet",[1,0,0,0,1]),
 ("Panel resonance, fluid-structure coupling, materials, stuffing",[1,0,0,0,1]),
 ("Large-signal motor, suspension and thermal behaviour",[1,0,0,0,2]),
 ("Measurement capture: sweep, RTA, CSD, impedance",[1,0,0,1,0]),
 ("Measured-versus-predicted reconciliation loop",[1,0,0,0,0]),
 ("3-D cabinet builder to DXF / STL / STEP cut files",[1,0,0,0,0]),
 ("Photoreal rendering",[1,0,0,0,0]),
 ("Parts catalog with live pricing and a one-click cart",[1,0,0,0,0]),
 ("Datasheet PDF reading and curve tracing",[1,0,0,0,0]),
 ("Built-in design assistant (MW-Assist)",[1,0,0,0,0]),
 ("One live document from driver to cut file",[1,0,0,0,0])]
CMP_LEGEND="● included · ◐ partial or build-it-yourself · – not offered"
COMPAT=[("Mac","Apple silicon Mac (M1 or later) running macOS 14 Sonoma or later. SDS is a desktop application; the physics, optimizers, Workshop and rendering live here."),
 ("Windows","Windows 11 24H2 (build 26100 or later) on an x64 or ARM64 computer, with the current supported Microsoft Edge WebView2 Runtime and the Microsoft Visual C++ 2015–2022 Redistributable matching the downloaded package architecture."),
 ("iPhone and iPad","A companion app for iOS 17 or later: measurement capture with microphone calibration, AirPlay output routing, Resources, Add-ons, orders and cart. Limited capability by design; for full functionality use the desktop version."),
 ("Microphones","Any calibrated USB measurement microphone; UMIK, ECM8000 and EMM-6 are recognised automatically. Phone-mic calibration profiles are supported."),
 ("Input","3Dconnexion SpaceMouse for six-axis viewport navigation, alongside the mouse and trackpad."),
 ("Imports","FRD and ZMA measurements, manufacturer datasheet PDFs, glTF / GLB models from Fusion 360 and other CAD, SDS project and driver files."),
 ("Exports","DXF, STL and STEP cut files, DSP biquad coefficients, measurement files and simulation reports."),
 ("Parts","Parts Express is the fulfilment partner: the bill of materials hands off to a live cart with current price and stock.")]

software=f'''
<section class="sds-hero"><img class="bg" src="assets/img/sds/sds-workshop-render-v3.webp" alt="SDS Workshop render" style="object-position:center 8%"><div class="over"><img src="assets/logos/sds-mark.svg" alt="SDS"><p class="eyebrow" style="color:var(--gold)">SDS : Speaker Design Suite</p><h1>{E(SDS_H1)}</h1><div class="buttons">{download_badges(include_windows=True)}</div></div></section>
<section><div class="wrap split"><div><p class="lead">{E(SDS_P)}</p><blockquote class="pull"><p>“{E(SDS_QUOTE[0])}”</p><cite>{E(SDS_QUOTE[1])}</cite></blockquote><p class="tagline">{E(SDS_TAG)}</p><h2 style="margin-top:22px">{E(SDS_H2)}</h2>
<div class="buttons">{download_badges(include_windows=True)}<a href="#process">Process</a><a href="#specs">Specs</a><a href="#compatibility">Compatibility</a></div>
<p class="platform-note">{E(SDS_PLATFORM)}</p>
<p class="poweredby" style="--pb:20px;margin-top:26px"><img class="pb-text" src="assets/logos/powered-by-black.svg" alt="Powered by"><img class="pb-logo" src="assets/logos/wrks-color.svg" alt="WRKS"></p></div>
<div class="laptop" aria-label="SDS workspaces cycling on a MacBook"><p class="laptop-caption" aria-live="polite">Pick a driver from the catalog, or load your own measurements</p><div class="lid" title="Click for the next workspace"><div class="screen"><img data-caption="Pick a driver from the catalog, or load your own measurements" src="assets/img/sds/workspaces/drivers.jpg" alt="SDS Drivers workspace"><img data-caption="Design the crossover and read the response as you work" src="assets/img/sds/workspaces/crossover.webp" alt="SDS Crossover workspace" loading="lazy"><img data-caption="Dial the enclosure while loading, excursion and port velocity update live" src="assets/img/sds/workspaces/enclosure.jpg" alt="SDS Enclosure workspace" loading="lazy"><img data-caption="Build the cabinet: materials, finishes, bracing, cut files and a price" src="assets/img/sds/workspaces/workshop-v2.webp" alt="SDS Workshop workspace" loading="lazy"><img data-caption="Create beautiful renders with our custom rendering engine" src="assets/img/sds/workspaces/workshop-scene.webp" alt="SDS Workshop scene render workspace" loading="lazy"><img data-caption="Simulate the whole system with the FEM / BEM cockpit" src="assets/img/sds/workspaces/simulate.jpg" alt="SDS Simulate workspace" loading="lazy"><img data-caption="Measure the real speaker and compare it against the design" src="assets/img/sds/workspaces/measure.jpg" alt="SDS Measure workspace" loading="lazy"><img data-caption="Set up the room and see the first reflections before you build" src="assets/img/sds/workspaces/measure-room.webp" alt="SDS Measure room setup workspace" loading="lazy"></div></div><div class="base"><span></span></div></div></div></section>
<section class="tight" style="padding-top:0"><div class="wrap"><div class="sds-grid"><div class="shots" aria-roledescription="carousel" aria-label="SDS workspaces"><div class="track"><div class="slide"><img src="assets/img/sds/workspaces/drivers.jpg" alt="SDS Drivers workspace" loading="lazy"></div><div class="slide"><img src="assets/img/sds/workspaces/crossover.webp" alt="SDS Crossover workspace" loading="lazy"></div><div class="slide"><img src="assets/img/sds/workspaces/enclosure.jpg" alt="SDS Enclosure workspace" loading="lazy"></div><div class="slide"><img src="assets/img/sds/workspaces/workshop-v2.webp" alt="SDS Workshop workspace" loading="lazy"></div><div class="slide"><img src="assets/img/sds/workspaces/workshop-scene.webp" alt="SDS Workshop scene render workspace" loading="lazy"></div><div class="slide"><img src="assets/img/sds/workspaces/simulate.jpg" alt="SDS Simulate workspace" loading="lazy"></div><div class="slide"><img src="assets/img/sds/workspaces/measure.jpg" alt="SDS Measure workspace" loading="lazy"></div><div class="slide"><img src="assets/img/sds/workspaces/measure-room.webp" alt="SDS Measure room setup workspace" loading="lazy"></div></div><div class="dots"><button type="button" aria-label="Drivers" aria-current="true"></button><button type="button" aria-label="Crossover"></button><button type="button" aria-label="Enclosure"></button><button type="button" aria-label="Workshop"></button><button type="button" aria-label="Workshop scene render"></button><button type="button" aria-label="Simulate"></button><button type="button" aria-label="Measure"></button><button type="button" aria-label="Measure room setup"></button></div></div><img class="t r1" src="assets/img/sds/builds/build-multicell-walnut.webp" alt="A horn-loaded speaker designed in SDS" loading="lazy"><img class="t r2" src="assets/img/sds/builds/build-horn-bookshelf-rear.webp" alt="A horn-loaded speaker with its back panel open, designed in SDS" loading="lazy"><img class="t b1" src="assets/img/sds/builds/build-horn-crossover.webp" alt="A horn-loaded two-way speaker designed in SDS" loading="lazy"><img class="t b2" src="assets/img/sds/builds/build-three-way-tower.webp" alt="A three-way tower designed in SDS" loading="lazy"><div class="t logo"><img src="assets/logos/sds-mark.svg" alt="SDS"></div></div>
<div class="components">{"".join(f'<img src="assets/img/sds/components/{f}" alt="{E(a)}" loading="lazy">' for f,a in COMPONENTS)}</div><p class="components-note">{E(COMPONENTS_NOTE)}</p></div></section>
<script>(function(){{var s=document.querySelector('.laptop .screen');if(!s)return;var imgs=[].slice.call(s.querySelectorAll('img'));if(imgs.length<2)return;if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
var order=imgs.slice();function stack(){{order.forEach(function(im,i){{im.style.zIndex=String(order.length-i)}});}}
stack();var busy=false,visible=true;var cap=document.querySelector('.laptop-caption');function setCap(im){{if(!cap)return;cap.classList.add('fade');setTimeout(function(){{cap.textContent=im.getAttribute('data-caption')||'';cap.classList.remove('fade');}},180);}}
function next(force){{if(busy||(!visible&&!force))return;busy=true;var top=order[0];top.classList.add('out');
setTimeout(function(){{top.classList.add('reset');top.classList.remove('out');order.push(order.shift());stack();setCap(order[0]);
requestAnimationFrame(function(){{requestAnimationFrame(function(){{top.classList.remove('reset');busy=false;}});}});}},820);}}
if('IntersectionObserver' in window){{new IntersectionObserver(function(e){{visible=e[0].isIntersecting;}},{{threshold:.2}}).observe(s);}}
var timer=setInterval(next,3400);s.addEventListener('click',function(){{next(true);clearInterval(timer);timer=setInterval(next,3400);}});}})();</script>
<script>(function(){{var c=document.querySelector('.sds-grid .shots');if(!c)return;var track=c.querySelector('.track'),dots=[].slice.call(c.querySelectorAll('.dots button')),slides=[].slice.call(track.children);
dots.forEach(function(d,i){{d.addEventListener('click',function(){{track.scrollTo({{left:slides[i].offsetLeft,behavior:'smooth'}});}});}});
function sync(){{var i=Math.round(track.scrollLeft/track.clientWidth);dots.forEach(function(d,n){{if(n===i)d.setAttribute('aria-current','true');else d.removeAttribute('aria-current');}});}}
var t;track.addEventListener('scroll',function(){{clearTimeout(t);t=setTimeout(sync,60);}});}})();</script>
<section id="process"><div class="wrap"><p class="eyebrow">Process</p><h2>Six workspaces. One document.</h2><hr class="rule" style="margin-bottom:26px">
<ol class="steps">{"".join(f'<li><span class="n">{i:02d}</span><div><h3>{E(n)}</h3><p>{E(t)}</p></div></li>' for i,(n,t) in enumerate(PROCESS,1))}</ol></div></section>
<section id="specs" class="band-black"><div class="wrap"><p class="eyebrow" style="color:var(--gold)">Specs</p><h2 class="poweredby" style="--pb:56px;margin-top:10px"><img class="pb-text" src="assets/logos/powered-by-white.svg" alt="Powered by"><img class="pb-logo" src="assets/logos/wrks-color.svg" alt="WRKS"></h2>
<p class="lead" style="margin-top:14px;color:var(--warm-white);max-width:60ch">WRKS is a collection of proprietary physics and simulation engines, built into our software and services.</p>
<div class="specs">{"".join(f'<div class="spec"><h3>{E(n)}</h3><p>{E(t)}</p></div>' for n,t in SPECS)}</div>
<h3 style="color:var(--warm-white);margin-top:48px">How SDS compares</h3>
<div class="tablewrap"><table class="cmp"><thead><tr><th></th>{"".join(f'<th>{E(c)}</th>' for c in COMPETITORS)}</tr></thead><tbody>{"".join('<tr><td>'+E(r)+'</td>'+"".join('<td class="v">'+('●' if v==1 else '◐' if v==2 else '–')+'</td>' for v in vs)+'</tr>' for r,vs in COMPARE)}</tbody></table></div>
<p class="fine" style="color:var(--silver);margin-top:10px">{E(CMP_LEGEND)}</p></div></section>
<section id="compatibility"><div class="wrap"><p class="eyebrow">Compatibility</p><h2>Built for Mac and Windows</h2><hr class="rule" style="margin-bottom:26px">
<dl class="compat">{"".join(f'<div><dt>{E(n)}</dt><dd>{E(t)}</dd></div>' for n,t in COMPAT)}</dl>
<div class="buttons" style="margin-top:28px">{download_badges(include_windows=True)}</div></div></section>
<section class="band-black tight" id="inquire"><div class="wrap split"><div><p class="eyebrow" style="color:var(--gold)">Learn more</p><h2 style="color:var(--warm-white)">Inquire</h2></div>
<form action="mailto:info@meierwerks.com?subject=SDS%20inquiry" method="post" enctype="text/plain">
<label style="color:var(--silver)">Name<input id="sds-name" name="name" type="text" autocomplete="name" required></label>
<label style="color:var(--silver)">Email<input id="sds-email" name="email" type="email" autocomplete="email" required></label>
<label style="color:var(--silver)">Message<textarea id="sds-message" name="message" rows="4"></textarea></label>
<button type="submit" style="background:var(--cinnabar)">Send</button></form></div></section>
'''
videos='''
<section><div class="wrap"><p class="eyebrow">Press</p><h1 style="font-size:clamp(40px,5.5vw,76px)">Press</h1><hr class="rule">
<div class="videos"><div><div class="yt"><iframe src="https://www.youtube-nocookie.com/embed/txUsUbOb2yQ" title="Revolutionizing Audio: The Rise of AI Speakers" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div><p class="label label">Revolutionizing Audio: The Rise of AI Speakers · 1BIT Podcast</p></div></div></div></section>
'''
contact='''
<section><div class="wrap"><p class="eyebrow">MW Acoustics</p><h1 style="font-size:clamp(40px,5.5vw,76px)">Contact</h1><hr class="rule" style="margin-bottom:40px">
<div class="contact"><dl><dt>Division</dt><dd>MW Acoustics, a division of MeierWerks Inc.</dd><dt>Location</dt><dd>Kent, CT USA</dd><dt>Email</dt><dd><a href="mailto:info@meierwerks.com">info@meierwerks.com</a></dd></dl>
<form action="mailto:info@meierwerks.com" method="post" enctype="text/plain">
<label>Name<input id="name" name="name" type="text" autocomplete="name" required></label>
<label>Email<input id="email" name="email" type="email" autocomplete="email" required></label>
<label>Subject<input id="subject" name="subject" type="text"></label>
<label>Message<textarea id="message" name="message" rows="6" required></textarea></label>
<button type="submit" style="background:var(--cinnabar)">Send</button></form></div></div></section>
'''

# ---------- Legal + support (verbatim). MW Acoustics owns SDS, so the SDS Privacy Policy, Terms of Use and support
# page live HERE and never on the parent meierwerks.com site (Bennett, 2026-09-16: the parent must not be entangled in the
# subsidiary's legal documents). docs/copy/privacy.txt and terms.txt are verbatim copies of the SDS app bundle's
# Privacy.md / Terms.md; re-copy them whenever the app's documents change. support-body.html is the support page body.
def legal_page(path):
    lines=[l.strip() for l in (ROOT/path).read_text().splitlines() if l.strip()]
    out=[]
    for i,l in enumerate(lines):
        if i==0: out.append(f'<h1 style="font-size:clamp(40px,5.5vw,76px)">{E(l)}</h1>')
        elif re.match(r'^\d+\. [A-Z]', l): out.append(f'<h2>{E(l)}</h2>')
        elif l.startswith(("Effective:","Last updated:","Terms version:")): out.append(f'<p class="meta">{E(l)}</p>')
        else: out.append(f'<p>{E(l)}</p>')
    return f'<section><div class="wrap legal">{"".join(out)}</div></section>'
privacy=legal_page("docs/copy/privacy.txt")
terms=legal_page("docs/copy/terms.txt")
windows_privacy=legal_page("docs/copy/windows-privacy.txt")
windows_terms=legal_page("docs/copy/windows-terms.txt")
support=f'<section><div class="wrap legal">{(ROOT/"docs/copy/support-body.html").read_text()}</div></section>'

def windows_download_page():
    def choice(name, url, digest):
        return (f'<article class="spec windows-download-choice"><h2>{E(name)}</h2>'
                f'<div class="buttons"><a href="{E(url)}" rel="noopener" data-download-platform="windows-{E(name.lower())}">Download {E(name)} package</a></div>'
                f'<p class="fine"><strong>SHA-256</strong><code class="windows-package-hash">{E(digest)}</code></p></article>')
    choices=choice("x64", WINDOWS_X64_DOWNLOAD, WINDOWS_X64_SHA256)+choice("ARM64", WINDOWS_ARM64_DOWNLOAD, WINDOWS_ARM64_SHA256)
    return (f'<section><div class="wrap legal"><p class="eyebrow">SDS for Windows</p>'
            f'<h1 style="font-size:clamp(40px,5.5vw,76px)">Download SDS for Windows</h1>'
            f'<p class="lead">Version {E(WINDOWS_VERSION)} · Windows 11 24H2 (build 26100 or later)</p>'
            '<p>Choose the package that matches <span class="path">Settings ▸ System ▸ About ▸ System type</span>.</p>'
            f'<div class="specs windows-download-grid" role="group" aria-label="Windows downloads by architecture">{choices}</div>'
            '<h2>Verify and install</h2>'
            '<p>SDS requires the current supported Microsoft Edge WebView2 Runtime and the Microsoft Visual C++ '
            '2015–2022 Redistributable matching the downloaded package architecture. Keep Windows Update current and use only Microsoft official installers if '
            'Windows reports a missing or damaged runtime.</p>'
            '<p>Before opening the package, compare its SHA-256 with the value above. In PowerShell, run '
            '<code class="command">Get-FileHash .\\SDS-package-name.msix -Algorithm SHA256</code>.</p>'
            '<p>Open the downloaded MSIX package and follow the Windows installation prompts. The verified publisher '
            'must read <strong>MeierWerks Inc.</strong></p>'
            '<p>This is a direct MeierWerks release, not a Microsoft Store package. SDS checks authenticated update '
            'metadata and offers newer packages from the same official signed channel.</p>'
            '<p>A newly signed release may initially trigger a Microsoft Defender SmartScreen reputation warning. '
            'Use <strong>More info</strong> only to inspect the publisher. Continue only when the publisher is '
            '<strong>MeierWerks Inc.</strong> and the SHA-256 matches this page. Stop if Windows shows an unknown or '
            'different publisher, the hash differs, or the signature is invalid; do not disable SmartScreen.</p>'
            '<p class="meta"><a href="/terms/windows">Windows Terms of Use</a> &nbsp;·&nbsp; '
            '<a href="/privacy/windows">Windows Privacy Policy</a> &nbsp;·&nbsp; <a href="/support">SDS Support</a></p>'
            '</div></section>')


# Per-page description + structured data. Descriptions are approved copy reused verbatim (invariant 1).
SDS_DOWNLOAD_URLS=[APPSTORE]
SDS_INSTALL_URLS=[APPSTORE]
SDS_OPERATING_SYSTEMS=["macOS 14 Sonoma or later (Apple silicon)", "iOS 17 or later (companion)"]
SDS_OFFERS=[{"@type":"Offer","name":"SDS on the Apple App Store","price":"0","priceCurrency":"USD",
             "availability":"https://schema.org/InStock","url":APPSTORE}]
if WINDOWS_RELEASE_READY:
    SDS_DOWNLOAD_URLS.extend([WINDOWS_X64_DOWNLOAD, WINDOWS_ARM64_DOWNLOAD])
    SDS_INSTALL_URLS.extend([WINDOWS_X64_DOWNLOAD, WINDOWS_ARM64_DOWNLOAD])
    SDS_OPERATING_SYSTEMS.append("Windows 11 (x64 or ARM64)")
    SDS_OFFERS.append({"@type":"Offer","name":"SDS for Windows","price":"0","priceCurrency":"USD",
                       "availability":"https://schema.org/InStock","url":f"{SITE_URL}/download/windows"})
SDS_LD={"@context":"https://schema.org","@type":"SoftwareApplication","name":"SDS / Speaker Design Suite",
 "alternateName":"Speaker Design Suite","applicationCategory":"DesignApplication","applicationSubCategory":"Loudspeaker design",
 "operatingSystem":"; ".join(SDS_OPERATING_SYSTEMS),
 "description":SDS_P,"url":f"{SITE_URL}/software","downloadUrl":SDS_DOWNLOAD_URLS,"installUrl":SDS_INSTALL_URLS,
 "softwareHelp":f"{SITE_URL}/support","image":f"{SITE_URL}/assets/img/sds/workspaces/crossover-card.jpg",
 "publisher":{"@type":"Organization","name":"MW Acoustics","url":SITE_URL},
 "offers":SDS_OFFERS,
 "featureList":[n for n,_ in PROCESS]}
NEO_LD={"@context":"https://schema.org","@type":"Product","name":"Neo One","brand":{"@type":"Brand","name":"MW Acoustics"},
 "description":NEO_P[0],"image":f"{SITE_URL}/assets/img/hero-neo1-card.jpg","url":f"{SITE_URL}/products#neodymium",
 "manufacturer":{"@type":"Organization","name":"MeierWerks Inc."}}

pages={  # fn: (title, body, nav-current, description, extra JSON-LD, og image, og type)
 "index.html":("MW Acoustics",home,"index.html",ABOUT_P[0],[NEO_LD],None,"website"),
 "about.html":("About — MW Acoustics",about,"about.html",ABOUT_P[0],[],None,"website"),
 "products.html":("Products — MW Acoustics",products,"products.html",NEO_P[0],[NEO_LD],"assets/img/neo1-render-card.jpg","product"),
 "software.html":("SDS : Speaker Design Suite — MW Acoustics",software,"software.html",SDS_P.split(". ")[0]+".",[SDS_LD],"assets/img/sds/workspaces/crossover-card.jpg","product"),
 "press.html":("Press — MW Acoustics",videos,"press.html",SDS_H2,[],None,"website"),
 "contact.html":("Contact — MW Acoustics",contact,"contact.html",ABOUT_H+".",[],None,"website"),
 "privacy.html":("Privacy Policy — MW Acoustics",privacy,None,ABOUT_H+".",[],None,"website"),
 "privacy/windows.html":("Windows Privacy Policy — MW Acoustics",windows_privacy,None,ABOUT_H+".",[],None,"website"),
 "terms.html":("Terms of Use — MW Acoustics",terms,None,ABOUT_H+".",[],None,"website"),
 "terms/windows.html":("Windows Terms of Use — MW Acoustics",windows_terms,None,ABOUT_H+".",[],None,"website"),
 "support.html":("SDS Support — MW Acoustics",support,None,SDS_PLATFORM,[],None,"website")}
if WINDOWS_RELEASE_READY:
    pages["download/windows.html"]=("Download SDS for Windows — MW Acoustics",windows_download_page(),None,
                                    "Download SDS for Windows 11 on x64 or ARM64.",[],None,"website")
else:
    stale_windows_page=SITE/"download/windows.html"
    if stale_windows_page.exists():
        stale_windows_page.unlink()
        print("removed stale download/windows.html")
def root_absolute_assets(html):
    """Make shared shell assets root-relative for pages below the site root."""
    return re.sub(r'(href|src)="(assets/|favicon|icon-192|apple-touch-icon)', r'\1="/\2', html)
for fn,(t,b,cur,dsc,ld,ogi,ogt) in pages.items():
    target=SITE/fn; target.parent.mkdir(parents=True,exist_ok=True)
    page=clean_urls(shell(t,b,cur,desc=dsc,og_image=ogi,ld=[ORG_LD]+ld,og_type=ogt), fn)
    target.write_text(root_absolute_assets(page) if "/" in fn else page); print("built",fn)

# ---------- SDS return pages (2026-11-11): /sds/purchase-complete, /sds/purchase-cancelled, /sds/billing-return ----------
# Where Stripe Checkout and the Stripe billing portal send the browser back after a purchase started inside SDS (Windows
# and Mac). They are static: no script reads the URL, nothing is personalised, no query string is handled. They go through
# shell() like every other page (same header, footer, consent notice) but are NOT in `pages`, so they stay out of the
# sitemap, NAV and footer, and each carries noindex with no canonical tag. They live one folder down, so the shell's
# relative asset paths are made root-absolute. Copy: functional return text, logged in COPY-SOURCES.md.
RETURN_PAGES={  # fn: (title, heading, paragraphs)
 "sds/purchase-complete.html":("Payment received — MW Acoustics","Payment received",
  ["Return to SDS. Your purchase unlocks within a few moments. You can close this tab.",
   "Stripe emails your receipt. Purchases follow your SDS account on Windows and Mac."]),
 "sds/purchase-cancelled.html":("Checkout cancelled — MW Acoustics","Checkout was cancelled",
  ["Nothing was charged. Return to SDS to try again."]),
 "sds/billing-return.html":("Subscription — MW Acoustics","You’re done managing your subscription",
  ["Return to SDS. You can close this tab."])}
def return_page(heading, paras):
    links='<p class="meta"><a href="terms.html">Terms of Use</a> &nbsp;·&nbsp; <a href="privacy.html">Privacy Policy</a> &nbsp;·&nbsp; <a href="support.html">SDS Support</a></p>'
    return (f'<section><div class="wrap legal"><h1 style="font-size:clamp(34px,4.5vw,56px)">{E(heading)}</h1>'
            + "".join(f'<p>{E(p)}</p>' for p in paras) + links + '</div></section>')
def nested_page(html):
    """noindex, no canonical, and root-absolute asset paths for a page that is not at the site root."""
    html=re.sub(r'<link rel="canonical"[^>]*>', '', html)
    html=html.replace('</title>', '</title><meta name="robots" content="noindex">', 1)
    return root_absolute_assets(html)
(SITE/"sds").mkdir(exist_ok=True)
for fn,(t,h,ps) in RETURN_PAGES.items():
    (SITE/fn).write_text(nested_page(clean_urls(shell(t,return_page(h,ps),None,desc=ps[0]), fn))); print("built",fn)

# ---------- robots.txt + sitemap.xml (2026-09-17) ----------
# /orders is a sign-in app: excluded here exactly as it is excluded from NAV and the footer.
import datetime
_today=datetime.date.today().isoformat()
_PRIORITY={"index.html":"1.0","software.html":"0.9","products.html":"0.9","about.html":"0.7","press.html":"0.6","contact.html":"0.6","support.html":"0.5","privacy.html":"0.3","privacy/windows.html":"0.3","terms.html":"0.3","terms/windows.html":"0.3"}
_urls="".join(
 '<url><loc>%s/%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>' %
 (SITE_URL, "" if fn=="index.html" else fn[:-5], _today, _PRIORITY.get(fn,"0.5")) for fn in pages)
(SITE/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
 '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">%s</urlset>\n' % _urls)
(SITE/"robots.txt").write_text(
 "User-agent: *\nAllow: /\nDisallow: /orders\nDisallow: /assets/portal/\n\nSitemap: %s/sitemap.xml\n" % SITE_URL)
print("built sitemap.xml + robots.txt")

# ---------- Order dashboard (2026-09-16): https://mwacoustic.com/orders ----------
# The Parts Express order dashboard is a standalone sign-in app, NOT a site page. Its source lives in portal/ and is
# copied VERBATIM: it must not go through shell() (no site nav/footer; it carries its own strict CSP and noindex)
# nor clean_urls() (which would inject a canonical tag and rewrite its hrefs). It is deliberately absent from NAV,
# the footer and any sitemap. Edit portal/orders.{html,css,js}, never the copies in site/.
import shutil
(SITE/"assets/portal").mkdir(exist_ok=True)
shutil.copyfile(ROOT/"portal/orders.html", SITE/"orders.html")
# supabase-js 2.116.0 is vendored in portal/ (was cdn.jsdelivr.net — a third-party IP leak; SRI hash unchanged)
for _f in ("orders.css","orders.js","supabase.js"): shutil.copyfile(ROOT/"portal"/_f, SITE/"assets/portal"/_f)
print("built orders.html (verbatim portal passthrough)")
