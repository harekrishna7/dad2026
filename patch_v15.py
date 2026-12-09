#!/usr/bin/env python3
"""Apply the DADSync v15 additive change to index.html and services.html.

Purely additive: inserts the Smart Police 2030 card (and its scoped CSS) and
removes nothing. Verifies the result is byte-exact against the approved v15
build (size + MD5) and fails loudly otherwise.
"""
import hashlib
import sys

INDEX_ANCHOR = """            <li>Integrations</li>
          </ul>
        </article>
"""

INDEX_ADD = """
        <!-- 7 \u2014 ADDED: DADsync Smart Police 2030 (GovTech & Public Safety Solutions) -->
        <article class="service-card reveal" id="smart-police-2030">
          <div class="svc-top">
            <div class="service-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/></svg></div>
            <span class="svc-index">07</span>
          </div>
          <h3>DADsync Smart Police 2030</h3>
          <p>AI-Powered Police Administration &amp; Digital Governance Platform designed for Police Headquarters, District Police Offices and Police Stations.</p>
          <span class="svc-stage is-plan">GovTech &amp; Public Safety Solutions</span>
          <ul class="service-tags">
            <li>Digital Police Office</li>
            <li>Personnel &amp; Duty Management</li>
            <li>AI Document OCR</li>
            <li>Police Fleet Management</li>
            <li>Headquarters Dashboard</li>
            <li>Citizen Service Portal</li>
            <li>Police Asset Management</li>
          </ul>
          <a class="svc-link" href="https://www.dadsync.in/smart-police-2030/index.html" target="_blank" rel="noopener noreferrer">Explore Smart Police 2030
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>
          </a>
        </article>
"""

SVC_CSS_ANCHOR = "@media(prefers-reduced-motion:reduce){.ds-video__play{transition:none;}}\n"
SVC_CSS_ADD = """/* ---- ADDED: Smart Police 2030 card link (additive only, scoped) ---- */
.ds-focus--sp2030{border-color:color-mix(in srgb,var(--primary) 38%,var(--border));}
.ds-focus__link{display:inline-flex;align-items:center;gap:7px;margin-top:16px;font-size:.86rem;font-weight:700;color:var(--primary);transition:gap .2s ease;}
.ds-focus__link:hover{gap:11px;}
.ds-focus__link svg{width:14px;height:14px;}
"""

SVC_CARD_ANCHOR = """            <p>Scalable virtualised environments for containers, microservices and serverless workloads, engineered for AI training and inference rather than retrofitted for it.</p>
          </article>
"""

SVC_CARD_ADD = """          <!-- ADDED: DADsync Smart Police 2030 \u2014 new additional product, nothing replaced -->
          <article class="ds-focus ds-focus--sp2030" id="smart-police-2030">
            <div class="ds-focus__icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/></svg></div>
            <h3>DADsync Smart Police 2030</h3>
            <p>AI-Powered Police Administration &amp; Digital Governance Platform designed for Police Headquarters, District Police Offices and Police Stations.</p>
            <p style="margin-top:10px;font-size:.82rem;opacity:.85;">Digital Police Office &middot; Personnel &amp; Duty Management &middot; AI Document OCR &middot; Police Fleet Management &middot; Headquarters Dashboard &middot; Citizen Service Portal &middot; Police Asset Management</p>
            <a class="ds-focus__link" href="https://www.dadsync.in/smart-police-2030/index.html" target="_blank" rel="noopener noreferrer">Explore Smart Police 2030
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>
            </a>
          </article>
"""

EXPECT = {
    "index.html": (135995, "4cdbb138ea7e0f0ca523964bf4a5f596"),
    "services.html": (39640, "dd5b421496135c7c49fd11ca1a1cf9fc"),
}


def patch(path, anchor, addition, mode):
    data = open(path, "r", encoding="utf-8", newline="").read()
    if addition.strip() and addition.strip() in data:
        print(f"{path}: already patched, skipping")
        return
    n = data.count(anchor)
    if n != 1:
        sys.exit(f"ERROR: anchor found {n} times in {path} (expected exactly 1)")
    if mode == "after":
        out = data.replace(anchor, anchor + addition, 1)
    else:  # replace anchor with addition (addition re-includes the anchor tail)
        out = data.replace(anchor, addition, 1)
    open(path, "w", encoding="utf-8", newline="").write(out)
    print(f"{path}: patched")


def main():
    patch("index.html", INDEX_ANCHOR, INDEX_ADD, "after")
    patch("services.html", SVC_CSS_ANCHOR, SVC_CSS_ADD, "after")
    patch("services.html", SVC_CARD_ANCHOR, SVC_CARD_ADD, "after")

    ok = True
    for f, (size, md5) in EXPECT.items():
        raw = open(f, "rb").read()
        got_md5 = hashlib.md5(raw).hexdigest()
        good = len(raw) == size and got_md5 == md5
        ok = ok and good
        print(f"{f}: {len(raw)} bytes (want {size}) md5={got_md5} (want {md5}) -> {'OK' if good else 'MISMATCH'}")
    if not ok:
        sys.exit("ERROR: patched files are not byte-exact v15")
    print("All files byte-exact v15.")


if __name__ == "__main__":
    main()
