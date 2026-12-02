# Irish Thoroughbred Trust

Logo concepts and website plan for the Irish Thoroughbred Trust (irishthoroughbredtrust.ie),
an Irish racehorse welfare charity. Client: Sharon Ireland, with Orlagh (site admin). Designer: Hania Tariq.

- `public/logos/`: 3 original SVG logo concepts + `preview.html` / `preview.png`
- `prompts/logo-prompts.md`: AI image prompts for each concept
- `src/generate-logos.py`: script that builds the SVGs (`python3 src/generate-logos.py public/logos`)

Note: the client's reference horse comes from the Breeders' Cup logo. All horses here are drawn from scratch.

## Website prototype (built 2026-11-07, updated to Draft 15 review 2026-12-02)
Static HTML + Tailwind design prototype of the new site, built from the client's WordPress draft content and the client's Draft 15 marked-up review (10 Nov 2026).
- Pages: `index.html`, `about.html`, `schemes.html`, `apply.html`, `education.html`, `welfare.html`, `news.html`, `get-involved.html`, `donate.html`, `faq.html`, `contact.html`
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

### Still needed from client
- Charity / company number (footer)
- Donation provider (Stripe / PayPal / iDonate) and membership details
- Email domain: content uses @itt.ie but site is irishthoroughbredtrust.ie, confirm
- EWF name (Emergency vs Equine Welfare Fund), CEP vs "Rainbow Bridge Program" naming
- Exact URLs for organisation links marked `href="#"`; "NSPCA" may mean ISPCA
- Confirm donation impact lines (€10–€250) and membership benefits (written as placeholders)
