---
name: daftar-2027
description: Make a personal 2027 planner as one offline HTML file that looks like a real leather notebook - day, week, month, year, habits, goals, and Ramadan with an on/off Hijri mode (الوضع الهجري). Use for رزنامة ٢٠٢٧, دفتر ٢٠٢٧, أجندة, تقويم, or "2027 planner".
---
# دفتر رزنامة ٢٠٢٧

The notebook is already built and tested in `assets/planner.html`. Your job is to fill in the person's details with the script and hand over the file. This is what keeps the result the same every time.

Speak the person's own language and dialect, short.

## Rules
- Never rewrite, restyle, shorten or "improve" `assets/planner.html`, and never build a planner from zero. Do not read the whole file; it is large and holds embedded fonts.
- Do not add names, tasks or examples the person did not give.
- Ask nothing if the request is clear. With no details at all, build it with no options: the notebook itself asks for the name, cover colour and Hijri mode on first opening.

## Steps
1. Take from the request, only if mentioned: name (24 characters at most), cover colour (أخضر green, كحلي navy, عنابي burgundy, بنفسجي purple), Hijri mode (on by default; off if they want an ordinary Gregorian year), important dates in 2027, habits, goals.
2. If there are dates, habits or goals, write them to a `data.json` (format at the top of the script).
3. Run from the skill folder:
   `python3 scripts/make.py --out "<output folder>/daftar-2027.html" --name "الاسم" --color navy --hijri on --data data.json`
   Leave out what was not given. If it prints `error:`, fix that input and run it again. For another cover colour, offer the four.
4. Deliver it as a private link whenever you can create an artifact here, because the link is what saves the person's writing by itself and shows it on every device they sign in on. Publish the same file unchanged, and declare exactly these two capabilities on it: `{"db": {}, "user": {}}` (with the built-in Artifact tool, pass them as `capabilities`; with the claude-artifacts tools, publish first, then call `declare_capabilities`, and read the declaration back). Without them the link still opens but keeps the writing in that one browser only, so say so if you could not declare them. Per the official help pages, storing data in an artifact needs a paid plan (Pro and up): on a free plan, deliver the file and explain that it saves in that browser, with the backup buttons in settings. Also give the file itself. When you update a notebook that already has a link, publish to the same link: a new link starts empty.
5. Reply in a few lines: it opens by itself on today's page (without a name, the first screen asks for it first, then touch the cover); name, colour, Hijri mode and the backup copy are in «إعدادات الدفتر»; writing saves by itself. On the link it follows their account to any device, and the «احفظ» flag turns to «محفوظ» when it has landed. In the file alone it stays in that browser on that device.

No way to run Python: hand over `assets/planner.html` as it is. It works without any setup.

## What is inside (for questions)
- Pages: اليوم (hours 5 to 23), الأسبوع (Sunday to Saturday), الشهر, السنة, عاداتي (8 habits), أهدافي (8 goals, 10 steps each), رمضان (30 moons, fasting, tarawih, charity, pages read, khatma out of 604).
- «موعد مهم» adds a date that shows on the day, week, month and year.
- Hijri mode off hides every Hijri date, Ramadan and the Eids, and deletes nothing.
- Hijri dates come from the browser's Umm al-Qura calendar. Expected, depending on moon sighting: Ramadan 1448 starts Mon 8 Feb 2027; Eid al-Fitr Tue 9 or Wed 10 Mar (the person picks the real day on the Ramadan page and the notebook follows); Arafah Sat 15 May; Eid al-Adha Sun 16 May; 1449 begins Sun 6 Jun. Kuwait's national days are 25 and 26 Feb.
- Saving: every edit saves within about a second; «احفظ» on top of the notebook saves at once and says where it went. On a link with the two capabilities, each person's writing is private to their own account, even from whoever shared the link. People outside the owner's organization cannot save on someone else's link, so each person makes their own notebook with this skill.
- Backup, in the file version only: «إعدادات الدفتر» then «نزّل نسخة» and «رجّع نسخة».
- There is no print layout.

## Changes to the design
If the person asks for a change the notebook does not offer, make it in their output copy only, with small targeted edits, never in `assets/`. Then open the copy in a browser and check that the cover opens, a page turns and writing survives a reload (on a link too). Say plainly what you could not check.
