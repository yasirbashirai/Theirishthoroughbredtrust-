# Irish Thoroughbred Trust

Logo concepts and website plan for the Irish Thoroughbred Trust (irishthoroughbredtrust.ie),
an Irish racehorse welfare charity. Client: Sharon Ireland, with Orlagh (site admin). Designer: Hania Tariq.

- `public/logos/`: 3 original SVG logo concepts + `preview.html` / `preview.png`
- `prompts/logo-prompts.md`: AI image prompts for each concept
- `src/generate-logos.py`: script that builds the SVGs (`python3 src/generate-logos.py public/logos`)

Note: the client's reference horse comes from the Breeders' Cup logo. All horses here are drawn from scratch.

## Website prototype (built 2026-11-07, updated to Draft 15 review 2026-12-02)
Static HTML + Tailwind design prototype of the new site, built from the client's WordPress draft content and the client's Draft 15 marked-up review (10 Nov 2026).
- Pages: `index.html`, `about.html`, `schemes.html`, `apply.html`, `education.html`, `welfare.html`, `aftercare.html`, `news.html`, `get-involved.html`, `donate.html`, `contact.html`
- Edit pages in `src/pages/`, shared header/footer in `components/`, then run `python3 src/build.py`
- Photos in `public/images/` are the client-supplied originals from the Draft 15 document (~48 images). The old low-res WordPress crops have been replaced.
- `_excluded-watermarked/`: 3 stock photos with "dreamstime" watermarks. Do NOT use; licensed versions needed.

### Draft 15 changes applied
- All photography replaced with the client's supplied images
- About Us: full long-form copy and the "ITT Contributors and Their Work" section added
- New page: `welfare.html` (Horse Welfare & Research) — Social Licence to Operate, Five Freedoms, Five Domains, assessment tools, lameness, aftercare organisations
- Education: full thoroughbred history added (three foundation sires, Eclipse, genetics, pedigree, steeplechasing, references)
- Wording corrected per client marks: no "training the horses" phrasing, "Knowledge is the best care" heading removed, CLG statement in footer
- Mobile: fixed horizontal overflow caused by left/right reveal animations under 1024px

### Draft 17 content pass (December 2026)
Applied the client's 10 November 2026 marked-up document (D17) across all pages:
- About: exact Vision, Mission and Values copy; removed struck-through Debby Ewing; linked all publications and professional profiles; all organisation links corrected
- Home: full general-overview intro and objectives; "foalhood to life's end" wording; photo gallery
- Education: fuller Eclipse and Godolphin histories, Wikipedia link, "beyond racing" copy, clickable references
- Welfare: The Three Fs (Friends, Forage & Freedom), Paddy Wall report link, framework and assessment-tool links, lameness tools and research, research/education resources, aftercare links, photo gallery
- Schemes: exact SNS wording (including "not for horses directly leaving training"), CEP application note, corrected provider links
- News: "Our first SNS thoroughbred" feature, upcoming events, get involved; Get Involved: Support Us intro, newsletter sign-up
- Contact: photo strip; Footer: CLG established with A&L Goodbody
- All images supplied in the client's `Downsloads.rar` are now used on their corresponding pages

### Draft 18 revision (December 2026)
Applied the client's D18 marked-up feedback:
- Removed the FAQ page and its navigation links
- New `aftercare.html` page: aftercare/retraining by country plus the full relevant-organisations list (moved from About and Welfare)
- Home: softened "three schemes" claim; removed the "nutrition, rearing and early training" and "welfare during racing career" stage copy; Dundalk logo and prominence
- About: "people behind ITT" wording, added William Micklem, added Dundalk logo, removed Debby Ewing (as D17), contributors linked
- Schemes: removed "funding matched" claims; SNS now covers any thoroughbred whether it raced or not; EWF/ERT/CEP links; transport wording corrected; CEP image changed
- Welfare: replaced the SLO diagram with photography, verified Dr Wall and external links, lameness and assessment links
- Education: uncropped founder-sire and Twilight images, Dundalk logo
- Contact and Donate wording corrected; photo set rebalanced to reduce cross-page duplication
- All supplied imagery is used; photographs are now assigned per page (no cross-page repeats of photos)

### Still needed from client
- Charity / company number (footer)
- Donation provider (Stripe / PayPal / iDonate) and membership details
- Email domain: content uses @itt.ie but site is irishthoroughbredtrust.ie, confirm
- EWF name (Emergency vs Equine Welfare Fund), CEP vs "Rainbow Bridge Program" naming
- Confirm whether `apply.html` should remain, be merged into Welfare Schemes, or be repurposed (D18 query)
- Confirm William Micklem's profile/publications and the Dundalk partnership wording/logo approval
- Confirm donation impact lines (€10–€250) and membership benefits (written as placeholders)
