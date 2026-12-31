---
name: daftar-2027
description: Make a personal 2027 planner as one offline HTML file that looks like a real leather notebook - day, week, month, year, habits, goals, Ramadan with an on/off Islamic mode, and A4 printing with the cover. Use for رزنامة ٢٠٢٧, دفتر ٢٠٢٧, أجندة, تقويم, or "2027 planner".
---
# دفتر رزنامة ٢٠٢٧

The notebook is already built and tested in `assets/planner.html`. Your job is to fill in the person's details with the script and hand over the file. This is what keeps the result the same every time.

Speak the person's own language and dialect, short.

## Rules
- Never rewrite, restyle, shorten or "improve" `assets/planner.html`, and never build a planner from zero. Do not read the whole file; it is large and holds embedded fonts.
- Do not add names, tasks or examples the person did not give.
- Ask nothing if the request is clear. With no details at all, build it with no options: the notebook itself asks for the name, cover colour and Islamic mode on first opening.

## Steps
1. Take from the request, only if mentioned: name (24 characters at most), cover colour (أخضر green, كحلي navy, عنابي burgundy, بنفسجي purple), Islamic mode (on by default; off if they want an ordinary Gregorian year), important dates in 2027, habits, goals.
2. If there are dates, habits or goals, write them to a `data.json` (format at the top of the script).
3. Run from the skill folder:
   `python3 scripts/make.py --out "<output folder>/daftar-2027.html" --name "الاسم" --color navy --islamic on --data data.json`
   Leave out what was not given. If it prints `error:`, fix that input and run it again. For another cover colour, offer the four.
4. Deliver the file. If you can publish an HTML page or artifact here, publish the same file unchanged as well: a link opens more easily on a phone. Keep it private unless the person asks to share it.
5. Reply in a few lines: touch the cover to open it (without a name, the first screen asks for it first); name, colour, Islamic mode and printing are in «إعدادات الدفتر»; writing is saved only in that browser on that device, so always open it in the same place.

No way to run Python: hand over `assets/planner.html` as it is. It works without any setup.

## What is inside (for questions)
- Pages: اليوم (hours 5 to 23), الأسبوع (Sunday to Saturday), الشهر, السنة, عاداتي (8 habits), أهدافي (8 goals, 10 steps each), رمضان (30 moons, fasting, tarawih, charity, pages read, khatma out of 604).
- «موعد مهم» adds a date that shows on the day, week, month and year.
- Islamic mode off hides every Hijri date, Ramadan and the Eids, and deletes nothing.
- Hijri dates come from the browser's Umm al-Qura calendar. Expected, depending on moon sighting: Ramadan 1448 starts Mon 8 Feb 2027; Eid al-Fitr Tue 9 or Wed 10 Mar (the person picks the real day on the Ramadan page and the notebook follows); Arafah Sat 15 May; Eid al-Adha Sun 16 May; 1449 begins Sun 6 Jun. Kuwait's national days are 25 and 26 Feb.
- Printing: «إعدادات الدفتر» then «اطبع الدفتر مع الغلاف». دفتر السنة is 84 A4 pages, الدفتر الكامل is about 450 (a page per day). Both have a coloured front and back cover. In the print window: scale 100%, margins none. Most printers leave a thin white edge. If printing is blocked inside an artifact link, open the HTML file itself in a browser.

## Changes to the design
If the person asks for a change the notebook does not offer, make it in their output copy only, with small targeted edits, never in `assets/`. Then open the copy in a browser and check that the cover opens, a page turns and writing survives a reload. Say plainly what you could not check.
