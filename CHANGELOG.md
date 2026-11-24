# Changelog

## 1.0.0 (17 Oct 2026). Running live on Cloudflare
- Jobs with multiple site visits. Each visit is Booked, Tentative/quoted or Done, and each status is shaded differently.
- Notifications (◆) for deliveries, inspections and similar. Each one is Confirmed, Unconfirmed or Done, and can be dragged to a new date.
- Opens sorted by next visit. Hold a job name and drag it to set a manual order.
- One continuous timeline with Today and Go to date; narrow weekend columns.
- Day count for the next 4 weeks, Mon–Fri; "Coming up" strip for the next 14 days.
- Compact phone layout; the job column shrinks when you scroll right.
- Cloudflare Worker + D1 storage, optional PIN, syncs every 30 s, works offline from the last copy on each device.

## 2.0.0 (in development)
Done so far:
- **Pinch to zoom**: two fingers on a phone, or Ctrl/⌘ + scroll or a trackpad pinch on a computer (50–250%, remembered on each device).
- **Pick both dates at once**: a calendar where you tap the first day, then the last day, with a work-day count. It's used for visits in the job form and the visit editor. Enter after typing a new job's name opens it.
- **Archive instead of delete**: archived jobs are hidden from the chart and counts, and listed under "Archived (n)" with Restore. Deleting for good is a separate two-tap step from that list.
- **People & resources**: staff, subcontractors or equipment, managed from "People". Each visit has "Who's on it"; a job has a "Usual crew" that its visits use by default. Old visits show as yours, so no data is rewritten.
- **Jobs view: tap a name** to see that person's schedule. Jobs and visits they're not on are greyed out in place, and their next 4 weeks (booked, free, next clash) are shown. Tap the name again for everyone. Only one person at a time; it always opens on everyone.
- **People view**: one row per person (tickboxes choose who shows). Overlapping visits stack, double-bookings get a red outline, and each name shows free days or the next clash.
- **Clash warning** in the visit editor when someone is already booked elsewhere on those days.
- **Unassigned visits** get a red box, and the job is marked "Unassigned".
- Pinch zoom also makes rows a little taller (about √zoom).
- **Settings** (⋯ menu): business name (default "Evolv Projects", used on printouts), job number prefix and next number.
- **Job numbers**: new jobs fill in prefix + next number (for example "E-repair 468"), which can be changed. Saving a higher number moves the counter on, and you get a warning (not a block) if a ref is already used. The ref shows on the chart, in editors, the archive and "Coming up".
- **More job details**: job address (with a Map link), site contact name and number (with a Call link), and Job details (the old Notes). The visit editor shows the address and contact too.
- **Print 2-week schedule (PDF)** from the ⋯ menu: a chart page for Monday this week + 13 days (weekends narrow), then job sheets with address, contact, client, details, visits and deliveries. With a person selected, it prints just their schedule.
- **Desktop**: the mouse wheel scrolls sideways over the days and up/down over the job names; drag an empty square to move around (a click still adds).
- The ⋯ menu also has People, Archived jobs, and Sort (the sort button moves there on phones).
- Tidier with lots of jobs and people: the name row is one swipeable line on phones; "Coming up" is one scrolling row everywhere; short bars with several people show the first initial + count (for example "Z +2"); the People view drops the 4-week line, since it's already under each name.
- Test site: a bigger sample (8 people including subbies and equipment, 13 jobs across six weeks).
- Fixes: month labels overlapped when the 1st fell on a weekend or midweek; the Cloudflare build script works with the current source again.

Still planned: resizing visits on a phone, email notifications.
