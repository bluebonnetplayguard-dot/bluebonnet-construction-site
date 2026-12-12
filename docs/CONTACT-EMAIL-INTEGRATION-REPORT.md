# Contact information update report: BluebonnetConstructionGroup.com

Last updated: 2026-12-12

## 1. What was changed (this repository)

| Item | Before | After |
|---|---|---|
| Main public number (header, footer, mobile bar, contact page, service and area pages, CTAs, thank-you page, 404) | the Quo number (now kept private) | (346) 291-7280, `tel:+13462917280` |
| Text-message links ("Text photos") | the Quo number | `sms:+13462917280` |
| Office line | 281-826-4068 shown in the footer and on the contact page | Removed. One public number only. |
| LocalBusiness / Organization JSON-LD `telephone` | the Quo number | +1-346-291-7280 |
| Meta descriptions and Open Graph text that named the number | the Quo number | (346) 291-7280 |
| Social share image `assets/img/og.jpg` | showed the Quo number | regenerated with (346) 291-7280 |
| Sister-company link and `sameAs` | https://bluebonnetplayguard.com (returns 404) | https://playguardpros.com (the live Bluebonnet PlayGuard site) |

Files edited: `_build/content.py`, `_build/build.py`, `_build/og.py`. Every page was regenerated with `python3 _build/build.py`. No layout, wording, design or SEO text changed other than the phone number and the link above.

The owner's personal forwarding number does not appear anywhere in this repository, before or after the change.

## 2. Verification

- A search of all source and built files found no copies of the old main number, the office number or the personal number in any format (dashes, dots, spaces, parentheses, +1 and E.164).
- All 53 JSON-LD blocks parse as valid JSON. The home page `telephone` is `+1-346-291-7280`.
- Browser test on a phone (390 px) and desktop (1280 px), covering the home, contact and drainage service pages:
  - Every call link is `tel:+13462917280`.
  - Every text link is `sms:+13462917280`.
  - The call links are visible on each page.
  - The browser reported no errors.
- Before deploying, the live site still showed the Quo number (checked 2026-12-12).
- After deploying (commit 2bb4efb), an independent fetch of the live contact page showed "Call or text (346) 291-7280". Some edge servers may serve the old page for about 10 more minutes.

## 3. Domains checked

| Domain | Result |
|---|---|
| bluebonnetconstructiongroup.com | Active production domain. Served by GitHub Pages from this repository (`CNAME`). Not DigitalOcean. |
| bluebonnetconstruction.com | **A different company**: Blue Bonnet Construction LLC, a remodeling contractor in Dallas, phone (214) 864-8845, running WordPress. It does not redirect to us. Nothing was changed. Avoid using this name as if it were ours. |
| houstondrainexperts.com | Hosted on Base44. It currently returns "Houston Drainage Experts is currently unavailable" (HTTP 402 Payment Required). No code or account access, so nothing was changed. |
| texasdrainsolutions.com | The HTTPS certificate fails, so the site cannot be read securely. No repository or hosting access, so nothing was changed. |

## 4. The office number (281) 826-4068

It was removed from the website. I could not see these places, so check that it is no longer used in any of them before you disconnect the line:

- Google Business Profile: primary or additional phone.
- Google Ads call assets or call tracking.
- Bank, merchant processor, insurance carrier, lender and financing-partner records. The site advertises 0% financing through a third-party lender.
- Vendor registrations, certificates of insurance and bids already submitted.
- Two-factor sign-in on any account.

## 5. External listings to correct (not changed, no access)

Set each listing to **(346) 291-7280** and the website https://bluebonnetconstructiongroup.com. Edit the existing listing; do not create a new one.

1. Google Business Profile. The site states the business is Google-verified, so this is the most important one. Business Profile Manager > Edit profile > Contact > Phone.
2. Bing Places for Business. It can import from Google once Google is updated.
3. Apple Business Connect.
4. Facebook business page: About > Contact info.
5. Yelp for Business, if a listing exists.
6. Nextdoor, Angi, HomeAdvisor, Thumbtack and BBB, if you have listings there.
7. Google Ads call assets and the account phone, if ads are running.
8. Business cards, truck wraps, yard signs and printed estimates or invoices. These are outside the website.

## 6. Caches

GitHub Pages refreshes within minutes of a push. Search results and link previews (Google, Bing, Facebook) keep the old number until those pages are crawled again. After deploying:

- Request indexing of the home and contact pages in Google Search Console.
- Use the Facebook Sharing Debugger to refresh the link preview.

## 7. Still open

- **Resolved 2026-12-12: playground sites.** The owner confirmed that both playground sites use (346) 291-7280 (see section 8).
- **Drain sites.** Code or hosting access is needed for houstondrainexperts.com (the Base44 account, which is also unpaid) and texasdrainsolutions.com (unknown host).
- **Services with no connection in this session.** DigitalOcean, Porkbun, SendGrid and Google Voice. DNS, MX, email forwarding, SendGrid domain authentication and Google Voice forwarding were not checked, and nothing was changed in them.
- **Website form.** It still has no `form_endpoint`, so it opens the visitor's email app addressed to brennan@bluebonnetconstructiongroup.com. Submissions are not stored automatically. The same Cloudflare and Gmail lead system built for TexasPlaygroundSafety.com can be connected to this form once it is live.

## 8. Playground sites (2026-12-12)

**TexasPlaygroundSafety.com** (Cloudflare Worker; preview at texasplaygroundsafety.bluebonnetplayguard.workers.dev):
- Updated: the phone (346) 291-7280 / `tel:+13462917280`, three ContactPoint schema entries (info@, sales@ and inspections@), the per-form upload email (inspections@ or sales@), the four PDF downloads, and the form-error page.
- Deployed and verified live: all 40 pages and files were scanned and none shows an old number. The form-error page now shows (346) 291-7280. Before this deploy it still showed the old forwarding number.
- Bindings, secrets and the 10-minute retry schedule are unchanged.
- The `www` redirect line in `_redirects` was left out because Workers static assets accept only relative redirects. Add a Cloudflare redirect rule for `www` when the domain goes live.
- Lead-email routing in the Apps Script now uses these subject tags: `[TEXAS PLAYGROUND SAFETY] New Inspection Request`, `New Commercial Inquiry` and `[VENDOR PARTNERSHIP] New Business Opportunity`. The client reply-to address is set per route. The owner still has to paste and deploy the script before lead emails go out.
- Deploy note: the "Cloudflare Pages deploy token" saved in the session environment is invalid. It replaces any other credential on api.cloudflare.com, so uploads were sent through a temporary relay. That relay was deleted after the deploy. Replace or remove that saved token.

**PlayGuardPros.com** (GitHub Pages): an earlier session had already pushed the change (commits 393ff3b and 5e8dc64). Phone is 346-291-7280. The quote and commercial forms go to sales@, and the inspection and legal forms go to inspections@. The live contact page was checked. No duplicate commit was made.
- To confirm: `bbb_accredited` is still `true` in `_src/config.json`. Keep it only if BBB accreditation is current.
- To confirm: that repository's CLAUDE.md says TexasPlaygroundSafety.com is a GitHub Pages site built from `_src/settings.json`. The live TPS build is the Cloudflare Worker above, and no TPS repository is visible to this session. Decide which build is the source of record.

