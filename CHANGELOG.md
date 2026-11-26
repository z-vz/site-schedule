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
- **Availability**: Who's on it / Usual crew buttons show Free, Busy n/m, Booked or the leave type for the chosen dates, free people first. The date picker shows free-staff dots per day and a who's-free summary.
- **Leave** (annual leave, RDO, sick, away): stored with the person, not as a job. Add it by right-clicking or long-pressing a name, or from the ⋯ menu. It shows in People view, and across Jobs view when that person is selected; click it to edit. It counts as busy for clashes and free days, and the PDF lists it.
- **Pick on the schedule**: choosing visit dates switches to the People view. Tap a day in someone's row, then the end day in the same row. Each row is a visit (several people with the same dates merge into one visit). The picked days are bold orange boxes. "Use calendar instead" is still there.
- **Job view**: right-click a job name or visit bar (or use the "Job view" link in the job form or visit editor) to see one job laid out like the People view, with its details at the top, other work greyed, clashes, an Unassigned row, a deliveries row and "+ Add visits".
- **Allocations**: Employees / Subcontractors / Hire items, with a Filter button next to + Add job. Names and pickers are grouped by type.
- Esc closes any dialog.
- The schedule opens on **Monday of the current week**, on phone and desktop (Today goes there too).
- **Tags**: jobs can have several tags (for example Roof jobs, Sydney jobs, Make-safes). **Untagged** is a fixed tag: picking any other tag clears it, and picking it clears the others. Manage tags from ⋯ → Tags… The Filter has "Jobs by tag" tickboxes (including Untagged) that hide jobs from the Jobs view, People view, Coming up and the PDF. Tags show on job lines (dots on phones), in job view and on the PDF job sheets.
- **Move jobs while picking**: existing visits and diamonds can still be dragged while picking dates (a plain tap picks the day). In row-per-person views, drag a visit up or down onto someone else's row to hand it to them.
- **Installable app** (Android and iPhone): web app manifest with proper icons; a service worker so it opens without signal (network first, so updates show straight away; job data isn't cached by it). ⋯ → "Install app on this device" uses Android's install prompt, or shows the Add to Home Screen steps on iPhone.
- Fixes: month labels overlapped when the 1st fell on a weekend or midweek; the Cloudflare build script works with the current source again.

Still planned: resizing visits on a phone, email notifications.
