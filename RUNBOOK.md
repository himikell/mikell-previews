# Mikell Digital daily prospecting run

This is the procedure for the scheduled midday run. Follow it exactly. The owner
(Isaiah, isaiahh1008@gmail.com) approves every outgoing email himself.

## Fixed facts

- Agency: **Mikell Digital**, website https://mikell-digital.netlify.app
- Phone (706) 294-9691 · email isaiahh1008@gmail.com
- Mailing address for email footers (CAN-SPAM): 4512 Tarragona Ave, Augusta, GA 30906
- Offer: Local Leads Plan (see "Offer (from 2026-12-30)" below). Stripe
  products for the old Starter Site and Care Plan are archived.
- Repo: `himikell/mikell-previews`. Netlify publishes `public/` to
  mikell-digital.netlify.app on every push to `main` (about 1 minute).
- Demos live at `https://mikell-digital.netlify.app/preview/<slug>/`.
  Everything under `/preview/` is noindexed.
- Pipeline tracker (Claude Sheet): https://claude.ai/artifact/Frg6yxs6KP264aRHsW1YqZ
  (sheet "Pipeline"; columns A–O: Business, Status, Phone, Owner, Website today,
  Quoted $, Paid $, Next step, Next date, Rating, Reviews, Niche, Demo link,
  Address, Notes).

## Dashboard approvals (read these first)

Isaiah approves, edits or denies drafts on the dashboard
(https://claude.ai/artifact/W6wEnb3AqucseWeEF4m78o). Approve sends the Gmail
draft; Deny renames the draft's subject to start with "[DENIED]". Before step 1:

- **Denied:** list Gmail drafts with `subject:DENIED subject:"website mockup"`.
  For each, set that business's tracker row to Status "Lost", Notes
  "denied by Isaiah", then delete that draft (`delete_draft`). Never draft to
  that business or address again.
- **Sent:** search Gmail `in:sent subject:"website mockup"`. For each business
  whose row is still "Demo built", set Status "Contacted", Next step
  "Follow-up 1 (day 3)", Next date three business days after the sent date.
- **Emails from Isaiah's calls:** the dashboard's call desk creates a draft
  when an owner gives Isaiah their email on the phone. If a "website mockup"
  draft's body contains "[DEMO LINK", that business has no demo yet: build its
  demo (step 4), commit, verify it loads, then `update_draft` to replace the
  whole bracketed placeholder with the demo URL. Set the row to "Demo built",
  put the address in Notes as "email given by owner on call". Do not send it;
  Isaiah approves it on the dashboard. The dashboard refuses to send a draft
  that still has the placeholder.
- **Phone-only rows:** a business with a phone but no published email stays
  "Researching" with Notes starting "phone only" and Next step "Call". That puts
  it on Isaiah's call desk. Don't guess or scrape an email for it.
- **Website check before the call desk (strict):** Isaiah found that a call-desk
  lead (Arbor Services Unlimited) already had a website. A missing website field
  on Google is NOT proof of no website. Before a row goes to, or stays on, the
  call desk, search the business name with its city, and its phone number, and
  look at directory listings (Angi, HomeAdvisor, BBB, Yelp, Houzz,
  thisoldhouse.com, todayshomeowner.com, serviceagent.ai, Facebook "About") for a
  domain. If a domain is listed, try to load it. A working site that is decent →
  set Disqualified, Notes "Has a website: <domain> (checked <date>)". A site that
  is thin or broken → keep it, and describe it in "Website today". Also confirm
  the Google review count still meets the rule.
- **Warm leads (site listed but not loadable), from 2027-01-01:** when a
  business meets the rating and review rule and has a phone, but its listed
  domain can't be loaded from the run, do NOT disqualify it. Add it as
  "Researching", Next step "Call", Notes starting "phone only. WARM LEAD (site
  unverified):", then the domain and this pitch: open the site before calling;
  down or thin → pitch the full Local Leads Plan; working → pitch upkeep (they
  keep their site, and the monthly plan covers site upkeep, Google profile
  upkeep, review cards and a monthly report). No demo and no email for these.
  Never promise a number of leads or rankings.
- **Offer (from 2026-12-30): the Local Leads Plan.** Sell more calls from
  Google, not "a website". Founding price (first 5 clients) $297 setup, then
  $97/mo; standard $497 setup + $97/mo; or $0 upfront at $149/mo on a 12-month
  term. Never quote $600 or $550 again, and never promise a number of leads or
  rankings. Prioritize tree/stump, HVAC and roofing prospects when choosing
  which to research and build demos for. Demos may include a `reviews` list in
  the batch JSON (each {"text","name"}), but only short review text copied
  word for word from the business's Google listing; leave it out otherwise.
- **The Google listing's own Website button is the strongest signal.** On
  2026-12-30 Isaiah's browser read the Website button on each lead's Google Maps
  listing: 24 of 55 "no website" leads actually had one there that web searches
  had missed. When you can see a Google listing's website link (in its Google
  Business Profile page, a cached copy, or a directory that copies it), always
  try that domain first. A row whose Notes contain "Google listing checked" has
  already been verified this way: don't undo that result. New rows the task adds
  can't get that check from here, so write "Google listing not checked yet" in
  their Notes, so Isaiah knows to look before calling.
- **Backlog sweep (until done):** every run, recheck up to 20 "Researching"
  call-desk rows whose Notes don't contain "Website rechecked", highest rating x
  reviews first, using the check above. Append "Website rechecked <date>" to the
  Notes of each row you keep. Report how many were rechecked and which ones you
  disqualified.

Every outreach subject must contain the words "website mockup" (the template
already does; follow-ups reply in the same thread). That is how the dashboard
finds the drafts.

## Calling rules (all states)

- Call only the business's own listed number, about the business. Dial by
  hand: no autodialers, no prerecorded messages, no texts unless the owner
  agreed on the call.
- Call between 8 AM and 8 PM in the owner's local time (the call desk shows it).
- If anyone asks not to be called again, log "Don't call again" on the desk.
  The desk hides it for good. Also set its tracker row to "Lost" with Notes
  "Do not call". The run must never draft an email to a row marked that way.

## Steps

1. **Read the tracker** so you never re-prospect a business already listed
   (any status, including Disqualified and Lost).
2. **Find leads across the country.** Each run, target **10 new qualified
   prospects** (published email, demo built) and **up to 20 new phone-only
   leads**. Use `prospects/markets.json`: count tracker rows per metro (match
   on the Address column) and work the **3 metros with the fewest rows**, so
   every run covers new ground. Never prospect in the `hold_states` listed
   there. Every Address must end with the 2-letter state, e.g. "Macon, GA", so
   the call desk can work out the owner's local time. If a run is cut short,
   save what you have: tracker rows first, then demos, in one commit and push
   (each push is a Netlify deploy, so never push more than once per run).
   Niches: tree service, roofing, landscaping, auto repair, HVAC, fencing,
   concrete, pressure washing, junk removal. Skip franchises and chains.
   Qualify only if ALL are true:
   - 4.5+ Google stars and 50+ reviews.
   - Website on Google is missing, dead, a "Coming Soon"/parked page, or thin
     (under ~400 words, no photos, no quote form, not mobile-friendly).
     Verify by actually loading the site, not from a directory listing.
   - A **business email address is published** by the business itself (its
     Google profile, Facebook page, BBB, or own site). Never guess or construct
     an address. No published email → add the row as "Researching" with a note
     "phone only" and do not build a demo.
   Log every business you checked: qualified ones as "Demo built", rejected
   ones as "Disqualified" with the reason in Notes.
3. **Build demos** for qualified prospects. Write
   `prospects/batch-YYYY-MM-DD.json` using the same fields as
   `prospects/batch-2026-12-02.json`, then run
   `python3 tools/build_demo.py prospects/batch-YYYY-MM-DD.json`.
   Content rules: only verified public facts (name, phone, address, hours,
   rating, review count, services they list). No invented reviews,
   testimonials, awards, certifications, years in business or prices.
   Anything inferred goes in the `confirm` list.
4. **Check each demo** renders (Playwright + Chrome screenshot at 1280px and
   390px, no page errors, no horizontal scroll), then commit and push to
   `main`. Wait ~60 s and confirm each `/preview/<slug>/` URL returns the page.
5. **Draft emails in Gmail** with the Gmail connector's `create_draft`. NEVER
   send. One draft per prospect, to the published business email only.
   Template (fill the brackets with verified facts; keep it under 120 words):

   > Subject: A website mockup for [Business]
   >
   > Hi [Owner first name, or "there"],
   >
   > I'm Isaiah with Mikell Digital, a small web design studio. I came across
   > [Business] on Google: [one true, specific observation, e.g. "4.9 stars
   > from 133 reviews, but no website on your listing"].
   >
   > I built a free mockup of what your site could look like, using your
   > public info: [demo link]
   >
   > If you like it, I'll have it live within a week, plus clean up your
   > Google profile and make review cards for your trucks. Founding price:
   > $297 setup, then $97/month (cancel anytime), or $0 upfront at $149/month.
   > No obligation either way.
   >
   > Isaiah Harris · Mikell Digital · (706) 294-9691
   > https://mikell-digital.netlify.app
   >
   > Mikell Digital, 4512 Tarragona Ave, Augusta, GA 30906.
   > Not interested? Reply "no thanks" and I won't email again.

6. **Follow-ups.** For tracker rows with Status "Contacted" whose Next date is
   today or earlier, draft one short follow-up reply in the same Gmail thread
   (day 3), and a final one at day 8. After that set Status "Lost". If a reply
   arrived in Gmail, summarize it in Notes, set Status ("Interested" or
   "Lost"), and draft a response for approval. Anyone who said no or asked not
   to be contacted: set "Lost", note "do not contact", draft nothing.
7. **Update the tracker** rows (Status "Demo built", demo link, Next step
   "Approve + send Gmail draft", Next date today).
8. **Report** in a short final message: prospects checked, qualified, demos
   published (links), drafts waiting in Gmail, replies received, and anything
   that needs Isaiah. Also note today's Stripe collected revenue if any.

## Never

- Send an email, text or invoice yourself.
- Create, change or refund anything in Stripe.
- Email an address you guessed or that a third-party data broker supplied.
- Contact anyone marked "do not contact".
- Put a business's demo anywhere but `/preview/` with its concept banner.
