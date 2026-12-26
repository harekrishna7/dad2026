#!/usr/bin/env python3
"""DADsync v15_v5 patch: adds the Christmas 2026 / New Year 2027 animated banner.

Applies to the live v15 index.html (135,995 bytes, md5 4cdbb138ea7e0f0ca523964bf4a5f596):
  * inserts the xmas-banner.css <link> just before </head>
  * replaces the single-line .ai-topbar div with the festive banner markup
Nothing else is touched. Result must be 138,369 bytes,
md5 b47136076ca97b0f1a6794e857790241.
"""
import hashlib
import sys

OLD_TOPBAR = '<div class="ai-topbar"><a href="index.html" aria-label="DADSync AI"><img src="ai-logo-mark.png" alt="DADSync AI Logo" width="36" height="36"></a></div>'
NEW_TOPBAR = '<div class="ai-topbar"><a href="index.html" aria-label="DADSync AI"><img src="ai-logo-mark.png" alt="DADSync AI Logo" width="36" height="36"></a>\n  <div class="dsx-banner" aria-hidden="true">\n    <span class="dsx-snow"></span>\n    <span class="dsx-snow dsx-snow--b"></span>\n    <span class="dsx-stars"></span>\n    <span class="dsx-lights"></span>\n\n    <span class="dsx-prop dsx-tree"><img src="assets/xmas/tree.webp" alt="" width="34" height="34" loading="lazy" decoding="async"></span>\n    <span class="dsx-prop dsx-snowman"><img src="assets/xmas/snowman.webp" alt="" width="34" height="34" loading="lazy" decoding="async"></span>\n    <span class="dsx-prop dsx-gifts"><img src="assets/xmas/gifts.webp" alt="" width="34" height="34" loading="lazy" decoding="async"></span>\n    <span class="dsx-prop dsx-gifts dsx-gifts--b"><img src="assets/xmas/gifts.webp" alt="" width="30" height="30" loading="lazy" decoding="async"></span>\n\n    <span class="dsx-runner dsx-santa"><img src="assets/xmas/santa.webp" alt="" width="38" height="38" loading="lazy" decoding="async"></span>\n    <span class="dsx-runner dsx-elf1"><img src="assets/xmas/elf1.webp" alt="" width="38" height="38" loading="lazy" decoding="async"></span>\n    <span class="dsx-runner dsx-elf2"><img src="assets/xmas/elf2.webp" alt="" width="38" height="38" loading="lazy" decoding="async"></span>\n    <span class="dsx-runner dsx-reindeer"><img src="assets/xmas/reindeer.webp" alt="" width="38" height="38" loading="lazy" decoding="async"></span>\n\n    <span class="dsx-stage">\n      <span class="dsx-slide dsx-slide--1">\n        <span class="dsx-xmas">Merry <i>Christmas</i> <b>2026</b></span>\n      </span>\n      <span class="dsx-slide dsx-slide--2">\n        <span class="dsx-ny-title">WELCOME 2027</span>\n        <span class="dsx-ny-sub">A new year of AI, data &amp; connection</span>\n      </span>\n      <span class="dsx-slide dsx-slide--3">\n        <span class="dsx-ny-para">Thank you for a remarkable 2026. In 2027 we keep building AI infrastructure, real-time data sync and cloud intelligence for <b>Northeast India</b>.</span>\n      </span>\n      <span class="dsx-slide dsx-slide--4">\n        <span class="dsx-ny-cta">Let&rsquo;s Build a <span>Smarter, More Connected</span> Northeast India.</span>\n      </span>\n    </span>\n  </div>\n  <span class="dsx-sr">DADSync wishes you a Merry Christmas 2026 and a Happy New Year 2027. Let&rsquo;s build a smarter, more connected Northeast India.</span>\n</div>'
LINK_LINE = '<link rel="stylesheet" href="assets/xmas/xmas-banner.css?v=3">\n'
EXPECTED_SIZE = 138369
EXPECTED_MD5 = "b47136076ca97b0f1a6794e857790241"


def main():
    path = "index.html"
    with open(path, "r", encoding="utf-8", newline="") as fh:
        html = fh.read()

    if NEW_TOPBAR in html:
        print("already patched")
    else:
        if html.count(OLD_TOPBAR) != 1:
            sys.exit("ERROR: .ai-topbar line not found exactly once")
        if html.count("</head>") != 1:
            sys.exit("ERROR: </head> not found exactly once")
        html = html.replace(OLD_TOPBAR, NEW_TOPBAR, 1)
        html = html.replace("</head>", LINK_LINE + "</head>", 1)
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(html)

    data = open(path, "rb").read()
    size = len(data)
    md5 = hashlib.md5(data).hexdigest()
    print("size=%d md5=%s" % (size, md5))
    if size != EXPECTED_SIZE or md5 != EXPECTED_MD5:
        sys.exit("ERROR: result does not match the approved v15_v5 build")
    print("OK: index.html matches the approved v15_v5 build byte-for-byte")


if __name__ == "__main__":
    main()
