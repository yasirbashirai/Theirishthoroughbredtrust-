# Irish Thoroughbred Trust

Logo concepts and website plan for the Irish Thoroughbred Trust (irishthoroughbredtrust.ie),
an Irish racehorse welfare charity. Client: Sharon Ireland, with Orlagh (site admin). Designer: Hania Tariq.

- `public/logos/`: 3 original SVG logo concepts + `preview.html` / `preview.png`
- `prompts/logo-prompts.md`: AI image prompts for each concept
- `src/generate-logos.py`: script that builds the SVGs (`python3 src/generate-logos.py public/logos`)

Note: the client's reference horse comes from the Breeders' Cup logo. All horses here are drawn from scratch.

## Website prototype (built 2026-11-07)
Static HTML + Tailwind design prototype of the new site, built from the client's WordPress draft content.
- Pages: `public/index.html`, `about.html`, `schemes.html`, `support.html`, `contact.html`
- Edit pages in `src/pages/`, shared header/footer in `components/`, then run `python3 src/build.py`
- Photos in `public/images/` were cut from the client's WordPress screenshots (low-res, ~640px). Get the originals for launch.
- `_excluded-watermarked/`: 3 stock photos with "dreamstime" watermarks. Do NOT use; licensed versions needed.

### Still needed from client
- Charity / company number (footer)
- Donation provider (Stripe / PayPal / iDonate) and membership details
- Email domain: content uses @itt.ie but site is irishthoroughbredtrust.ie, confirm
- EWF name (Emergency vs Equine Welfare Fund), CEP vs "Rainbow Bridge Program" naming
- Exact URLs for organisation links marked `href="#"`; "NSPCA" may mean ISPCA
- Confirm donation impact lines (€10–€250) and membership benefits (written as placeholders)
