# Emergency Override

A *Keep Talking and Nobody Explodes*–style speaking game for **Unit 6: Know the Rules** (New Frontiers 3, Mattayom 3).

One team plays at a time. Their **operator** stands at the laptop and is the only person who can see the emergency panel on the projector. The rest of the team are **experts**: they sit with their backs to the screen and hold the defusal manual, which has all the rules but no view of the panel. They can only win by talking to each other in English. Every other team answers silent questions on a phone while they watch, so nobody just sits and waits.

## Contents

1. [Quick start on GitHub Pages](#quick-start-on-github-pages)
2. [Files](#files)
3. [Screens and who can open them](#screens-and-who-can-open-them)
4. [Teacher PIN](#teacher-pin)
5. [Roles](#roles)
6. [How a round works](#how-a-round-works)
7. [Class settings](#class-settings)
8. [Strikes, fines and scoring](#strikes-fines-and-scoring)
9. [What is randomized](#what-is-randomized)
10. [The eight modules](#the-eight-modules)
11. [The waiting-team phone](#the-waiting-team-phone)
12. [The teacher remote](#the-teacher-remote)
13. [The expert manual](#the-expert-manual)
14. [Unit 6 language practiced](#unit-6-language-practiced)
15. [Limits and next steps](#limits-and-next-steps)
16. [Changing the content](#changing-the-content)

## Quick start on GitHub Pages

1. Create a new **public** repository on GitHub.
2. Upload every file in this folder to the top level of the repository.
3. Open **Settings → Pages**, choose **Deploy from a branch**, pick `main` and `/ (root)`, and save.
4. After about a minute, the game is live at `https://YOUR-USERNAME.github.io/REPOSITORY-NAME/`.
5. Open that address on the classroom laptop, enter the teacher PIN, and you’ll land on the **Teacher menu**.
6. Print `expert-manual-print.pdf`.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The game. Opens on the Teacher menu. |
| `demo.html` | The same game, opening on a side-by-side demo of every screen. Good for practicing before class. |
| `expert-manual-print.pdf` | The printable expert manual: 6 A4 pages, black and white. Also linked from the Teacher menu. |
| `README.md` | This file. |

## Screens and who can open them

Add these endings to your GitHub Pages address. Every screen is listed on the **Teacher menu**, but students only need the waiting-team phone link and, if necessary, the phone manual. Neither of those screens links back to the menu.

| Address ending | Screen | Used by | Needs PIN |
| --- | --- | --- | --- |
| nothing, or `#setup` | Teacher menu: links to every screen, class settings, team names | Teacher | Yes |
| `#panel` | Projector panel: the emergency panel, timer, strikes, answer bars, leaderboard | Laptop on the projector | Yes |
| `#remote` | Teacher remote: Too loud buttons, undo, answer bars | Teacher’s phone | Yes |
| `#demo` | Every screen side by side | Teacher, for practice | Yes |
| `#team` | Waiting-team phone: join, name the team, answer questions, see results | One phone per waiting team | No |
| `#manual` | Phone copy of the expert manual, with tap-for-Thai words | Playing team, as a backup | No |

## Teacher PIN

The menu, panel, remote and demo ask for a PIN once on each device, and the device remembers it after that. The default PIN is **1234**.

To change it, open `index.html` and `demo.html` in a text editor (or GitHub’s pencil icon), find this line near the top of the script, and change the number:

```js
const TEACHER_PIN = "1234";
```

This keeps curious students out of the teacher screens, but it isn’t real security. Anyone who reads the page source can find the PIN.

## Roles

| Role | Who | What they do |
| --- | --- | --- |
| Operator | 1 student from the playing team | Stands at the laptop. Describes what they see, asks permission, and presses the controls. The only person allowed to touch the laptop. |
| Experts | The rest of the playing team | Sit with their backs to the screen and hold the printed manual. They find the right rule and tell the operator what to do. |
| On deck | The team that plays next | Answers the questions like every waiting team, and also chooses its operator. |
| Waiting teams | Every other team | Answer the same silent questions on one phone per team. |
| Teacher | You | Starts each round, gives extra strikes if needed, and penalizes loud teams from the remote. |

## How a round works

1. The panel shows **“[Team name], you’re up”**. You can tap a different team there if needed.
2. The operator comes to the laptop, and the experts turn their backs to the screen.
3. Waiting teams answer the **prediction** on their phones. It locks when the clock starts.
4. You press **Start the countdown**. The alarm sounds, the timer starts, and four **unit quiz** questions open on every waiting phone.
5. The operator and experts solve the modules **in any order**. Each module’s corner light turns green and shows **Safe** when it’s solved.
6. Each time a module turns green, its **watch-and-listen** question(s) open on every waiting phone at the same moment.
7. The round ends when every module is safe (**Panel defused!**), when the team gets three strikes, or when the timer reaches 0:00 (**BOOM!**).
8. All answers lock, and every waiting phone shows its results. Points go onto the leaderboard.
9. Tap **Next team**. A new random panel and a new set of questions load, and the jobs move along one team.

## Class settings

All settings are on the Teacher menu. Changes don’t take effect until you press **Save settings**. Saved settings apply to the next round that hasn’t started. The number of teams can only be changed between rounds: during a round the menu says “Finish the round first.”

| Setting | Options | Notes |
| --- | --- | --- |
| Number of teams | 2 to 10 |  |
| Modules per round | 4, 6 or 8 | Layout: 4 modules = 3 × 2 grid with the sidebar on the right. 6 modules = 4 × 2 grid with the sidebar below. 8 modules = 5 × 2 grid with the sidebar below. The timer and the comms radio always take up two extra slots. |
| Module types | Any of the 8 types | Each round picks at random from the checked types. You must check at least as many types as the number of modules. |
| Time for each team | Any time from 1 to 20 minutes, in 15-second steps | Type a number of minutes (for example 2.5 or 7.25) or use the −30 s / +30 s buttons. Changing the number of modules fills in the suggested time: 4 minutes for 4 modules, 6 for 6, 8 for 8. |
| Team names | Up to 20 characters | Teams can name themselves when they join on a phone. You can edit any name here. |
| Offline mode: no phones | On or off | See [Offline mode](#offline-mode). |

Settings, team names, scores and the join code are saved in the browser on that laptop, so a tournament can continue into the next lesson. **Reset all scores** on the panel clears the scores, keeps the names and makes a new join code.

### Changing the time on the projector

- **Before a round:** the ready screen shows *Time for this round* with −30 s / +30 s. This changes only that round, never below 30 seconds, and doesn’t change your saved setting.
- **During a round:** the **+30 s** button next to Pause adds 30 seconds if a team needs help. It also works while the round is paused.

## Offline mode

Use offline mode when phones can’t connect, or when you don’t want phones in class. Tick **Offline mode: no phones** on the Teacher menu and press **Save settings**.

- **Experts:** use the printed manual, as usual.
- **Waiting teams:** watch and listen quietly. There are no phone questions, and the ready screen tells them so.
- **Penalties:** the **Too loud −50** buttons, with **Undo**, appear on the projector’s sidebar.
- **The projector:** shows *Offline mode: no phones* instead of the join code, and the end screens don’t mention phones.
- **Scores:** the playing team’s round score, minus any penalties.
- **Phones that were already joined:** they show *No phones today*.
- **Turning it off:** the questions and the join code come back, and joined phones return without rejoining.

**If the school internet is down:** download `index.html` to the laptop (or a USB drive) and open it by double-clicking. The whole game, including offline mode, works with no internet. The only difference is plainer fonts.

## Strikes, fines and scoring

**Strikes.** Every mistake is a strike: a wrong item, a forbidden lever, a wrong room, a wrong fine, a wrong wire, a wrong number, a symbol pressed in the wrong order, or pressing the button at the wrong moment. You can also give a strike yourself with **Give a strike**. Each strike:
- adds a **500 baht fine**,
- takes **15 seconds** off the clock,
- lights one of the three strike boxes.

**Losing.** Three strikes, or the timer reaching 0:00, and the panel explodes. The team scores 0 for that round.

**The playing team’s score:**
```
round score = seconds left × 10 − fines ÷ 5
```
So each strike costs 100 points, on top of the 15 seconds. A team keeps its **best** round score. A round with zero strikes earns the **Safety hero** badge.

**Waiting-team points:**

| Question type | Points if correct |
| --- | --- |
| Prediction | 20 |
| Unit quiz | 10 each |
| Watch and listen | 15 each |

**Penalties.** **Too loud** on the teacher remote takes 50 points from a team. Use it for loud talking or for giving hints to the playing team.

**Leaderboard total** = best round score + all question points − penalties.

## What is randomized

Every round:
- **Modules:** which module types appear (out of the checked types) and where they are on the panel.
- **Puzzles:** inside every module: the disaster, the warning-light color, the safe room, the button word and color, the rule broken and whether the person is a child or an adult, the number and colors of the wires, the emergency, and the symbol column.
- **The supply crate:** the order of its 8 keys.
- **Permission questions:** the phrase on each lever (“May I…?”, “Can I…?”, “Do you mind if I…?”, “Would it be OK if I…?”).
- **The waiting-team questions:** which watch-and-listen questions appear, the order of every answer choice, and the 4 unit quiz questions. The quiz questions rotate through a bank of 38.

**Every waiting team gets exactly the same questions in a round**, so it stays fair. The manual never changes, so watching earlier rounds helps students learn the language and the rules but doesn’t give away the answers.

## The eight modules

Each module has a corner light that turns green when it’s safe. Any mistake is a strike.

### 1. Supply crate

**The operator sees:** a screen with a picture and a short description of a disaster, and 8 supply keys.

**To solve:** the operator describes the disaster, and the experts find it in the table and name exactly two items. The operator taps those two keys.

| Disaster | Clues the operator sees | Take these two |
| --- | --- | --- |
| Flood | water everywhere, the street is like a river | whistle and radio |
| Fire | smoke, very hot | dust mask and flashlight |
| Earthquake | the floor is shaking, books are falling | first aid kit and whistle |
| Storm | very strong wind, trees are falling | radio and blanket |
| Gas leak | a strange smell, people are coughing | dust mask and water |
| Power cut | the lights are off, computers stopped | flashlight and can opener |

**Language:** describing a scene (“There is…”, “I can see…”), plus emergency kit vocabulary.

### 2. Permission lock

**The operator sees:** a caged warning light (red, yellow, blue or green) and three levers: *Keep the blue wire*, *Shut the red valve* and *Delay the alarm*.

**To solve:** tapping a lever shows a permission question, which the operator must read aloud. Then the operator taps **They said yes** or **They said no**. Once every allowed lever is up, the operator taps **Lock the levers**.

| If the light is… | Allow | Do not allow |
| --- | --- | --- |
| Red | shut the red valve, keep the blue wire | delay the alarm |
| Yellow | delay the alarm | keep the blue wire, shut the red valve |
| Blue | keep the blue wire, delay the alarm | shut the red valve |
| Green | shut the red valve | keep the blue wire, delay the alarm |

**Strikes:** allowing a forbidden lever, or locking without every allowed lever up.

**Language:** asking for and responding to permission (Section B): “May I…?”, “Can I…?”, “Do you mind if I…?”, “Would it be OK if I…?”, “Yes, you may.”, “I would rather you didn’t.”

### 3. Safe place keypad

**The operator sees:** a green screen with three details (floor, door color, what the room is next to), a 3-digit display and a keypad.

**To solve:** the experts find the one room that matches all three details exactly, and the operator types the number and taps **Enter**.

| Room | Floor | Door | Next to |
| --- | --- | --- | --- |
| 128 | 1 | Blue | the library |
| 184 | 2 | Red | the library |
| 246 | 2 | Red | the stairs |
| 290 | 3 | Red | the kitchen |
| 315 | 1 | Red | the elevator |
| 333 | 2 | Blue | the kitchen |
| 402 | 1 | Green | the stairs |
| 455 | 3 | Green | the library |
| 507 | 1 | Green | the kitchen |
| 568 | 3 | Blue | the elevator |
| 619 | 2 | Green | the elevator |
| 721 | 3 | Blue | the stairs |

**Language:** exchanging details (Section D): *details, look for, exactly, place*.

### 4. The button

**The operator sees:** a big round button with a word on it, and a light strip that changes color every 1.4 seconds.

**To solve:** the experts check the word and tell the operator which color to wait for. The operator presses when the strip shows that color. The button’s own color doesn’t matter.

| Button says | Press when the strip is |
| --- | --- |
| Evacuate | Green |
| Hold | Red |
| Release | Blue |
| Abort | Yellow |

**Language:** instructions and the zero conditional (“When the light turns green, press it!”).

### 5. Rule breaker

**The operator sees:** a screen showing someone breaking a rule, a label saying whether the person is an adult or a child, and a money counter with +1000, +100, −100 and Reset.

**To solve:** the experts find the fine, and the operator builds that amount on the counter and taps **Issue fine**. **If the person is a child, the fine is half.**

| Rule broken | The operator sees | Fine (adult) | Fine (child) |
| --- | --- | --- | --- |
| Parking next to a fire hydrant | a car next to a fire hydrant | 1,000 baht | 500 baht |
| Taking photos in a museum | a camera in a museum | 400 baht | 200 baht |
| Not recycling | bottles in the wrong bin | 200 baht | 100 baht |
| Filming a movie in the cinema | a video camera in the cinema | 2,000 baht | 1,000 baht |
| Riding without a helmet | a motorcycle rider with no helmet | 600 baht | 300 baht |
| Dropping litter | rubbish on the street | 800 baht | 400 baht |

**Language:** rules and consequences (Section A): *rules, fine, trouble, punish*, plus the first conditional (“If you park here, you will get a fine.”).

### 6. Wires

**The operator sees:** three to five colored wires (red, blue, white, yellow or black), numbered from the top.

**To solve:** the experts read these rules **in order** and follow the **first** one that is true. The operator taps the wire to cut it.

1. If there are no red wires, cut the second wire.
2. If the last wire is white, cut the last wire.
3. If there is more than one blue wire, cut the last blue wire.
4. If none of these rules is true, cut the first wire.

**Language:** conditionals, ordinal numbers (first, second, last) and colors.

### 7. Emergency phone

**The operator sees:** a small screen describing an emergency, a number display and a phone keypad.

**To solve:** the experts choose the service and read the number one digit at a time. The operator dials it and taps **Call**. These are the real emergency numbers in Thailand.

| If the operator sees | Call | Number |
| --- | --- | --- |
| smoke or fire in a building | Fire department | 199 |
| someone is hurt or very sick | Ambulance | 1669 |
| a crime, like stealing | Police | 191 |
| a car accident on the highway, nobody hurt | Highway police | 1193 |
| a tourist needs help | Tourist police | 1155 |
| a flood, storm or other disaster | Disaster hotline | 1784 |

**Language:** emergencies (Section C): “There is an emergency!”, “Who should I call?”, plus numbers.

### 8. Symbol keypad

**The operator sees:** four buttons with pictures on them.

**To solve:** the operator describes the four pictures. The experts find the column that contains all four, and tell the operator to press them in the order they appear in that column, from top to bottom.

| Column 1 | Column 2 | Column 3 |
| --- | --- | --- |
| star | house | ring |
| moon | heart | flag |
| heart | cross | drop |
| drop | star | diamond |
| lightning | triangle | moon |
| arrow | diamond | house |

**Language:** describing shapes (“It looks like a house.”) and following instructions in order (“First press the moon, then the heart.”).

### Comms radio

Not a module. It shows the operator three sentence starters for whichever module they touched last.

## The waiting-team phone

**Joining.** A team opens the `#team` link and joins in two steps. First it types the 4-letter **join code** shown at the top of the projector; a wrong code shows “No room with that code.” Then it taps its team number and types a team name (up to 20 characters). The join code stays the same when the projector page reloads, so phones stay joined. **Reset all scores** on the panel makes a new code, and every phone is asked to join again. The name appears on the projector, the leaderboard and the remote. Changing team after that asks for confirmation (“Only change team if your teacher says so”).

**The screen** shows the team’s points, who is playing, a live timer and a light for each module. It also has a yellow reminder: *Silent zone: tap, don’t talk. Loud talking or hints = −50.*

**Questions each round:**

| Type | How many | Opens | Points |
| --- | --- | --- | --- |
| Prediction | 1 | Before the countdown, and locks when it starts | 20 |
| Unit quiz | 4 | When the countdown starts | 10 each |
| Watch and listen | With 4 modules: 2 per module (8). With 6 or 8 modules: 1 per module (6 or 8). | When that module turns green | 15 each |

**Watch-and-listen questions** ask about what just happened. For example:
- “What disaster did the operator describe?”
- “The operator asked, ‘Can I keep the blue wire?’ What did the experts answer?”
- “Which room was the safe place?”
- “Who did the operator call?”
- “Which symbol did the operator press first?”

**How answering works:**
- **Same for everyone:** every waiting team gets exactly the same questions, and the answer choices are in the same order on every phone.
- **Read ahead:** questions that haven’t opened yet are still visible, grayed out, so teams can read the choices in advance.
- **New questions:** when a question opens it’s marked **New**, moves to the top, and the phone vibrates if it can.
- **Changing answers:** teams can change an answer until the round ends.
- **Last module:** the questions for the module solved last never have time to open. They show as “didn’t open in time” and count for nobody, which is the same for every team.

**Results.** At the end of the round, each team sees a tick or a cross for every question, the correct answer and the points it earned.

**The playing team’s phone** says *You’re playing!* and asks them to put it away.

## The teacher remote

Open `#remote` on your phone. It shows:
- **Live round:** who is playing, and the timer.
- **Answer bars:** how many of the open questions each waiting team has answered.
- **Too loud −50** for each team. The team’s phone flashes *Too loud! −50 points*.
- **Recent penalties**, with **Undo last penalty** in case you tap the wrong team.
- A link back to the **Teacher menu**.

The projector shows the answer bars too, but it has no penalty buttons.

## The expert manual

`expert-manual-print.pdf` has 6 A4 pages, printed in black on white:

| Page | Contents |
| --- | --- |
| 1 | The rules, and a module finder: a picture of each module with its page number |
| 2 | Supply crate, Permission lock |
| 3 | Safe place keypad, The button |
| 4 | Rule breaker, Wires |
| 5 | Emergency phone, Symbol keypad |
| 6 | English–Thai word list |

Experts can split the pages between them. The only color is the small dots next to color names, and every dot is labeled with its color, so the manual works in black and white too. Unit vocabulary is in **bold**. The phone copy (`#manual`) has the same content, plus tap-for-Thai pop-ups.

## Unit 6 language practiced

- **Section A, Listening (rules and consequences):** **rules**, **crime**, **arrest**, **fine**, **punish**, **jail**, **instructions**, **trouble**. Mostly in the Rule breaker, strikes and fines.
- **Section B, Speaking (permission):** **keep**, **stay**, **bother**, **bring**, **copy**, **delay**, **lend**, **shut**, plus the permission questions and answers. Mostly in the Permission lock.
- **Section C, Reading (emergencies):** **alarm**, **emergency**, **disaster**, **kit**, **communicate**, **evacuate**, **whistle**, **manual**. Mostly in the Supply crate and Emergency phone.
- **Section D, Writing:** **follow**, **look for**, **exactly**, **find out**, **place**, **details**, **allow**, **cost**. Mostly in the Safe place keypad and Symbol keypad.
- **Grammar:** the first conditional (predictions, fines) and the zero conditional (the button, the wires).

## Limits and next steps

- **Offline mode works anywhere,** even with no internet, from a downloaded copy of `index.html`.
- **Works on any device now:** the Teacher menu, the projector panel, the printed manual and the phone manual.
- **If a phone can’t reach the projector,** it shows “Connecting to the projector…” and then “Can’t reach the projector. Ask your teacher.” instead of a fake round.
- **Only syncs inside one browser for now:** the waiting-team phones and the teacher remote stay in sync with the panel only when they’re tabs in the **same browser on the same computer**, or inside `demo.html`. Separate phones can’t reach the laptop yet.
- **To use real phones in class,** the next step is to connect the game to **Firebase Realtime Database**, so the panel, the remote and every team phone share one live round.

## Changing the content

All the game content is in plain lists near the top of the script in `index.html` (and `demo.html`):

| List | Contains |
| --- | --- |
| `DIS`, `ITEMS` | Supply crate disasters and items |
| `PERM`, `SWITCHES`, `FRAMES` | Permission lock rules, levers and question phrases |
| `ROOMS` | Safe place rooms |
| `BTN` | Button words and colors |
| `FINES` | Rule breaker rules and fines |
| `WIRE_RULES`, `wireAnswer` | Wire rules (change both together) |
| `CALLS` | Emergency phone situations and numbers |
| `SYMCOLS` | Symbol keypad columns |
| `QBANK` | Unit quiz questions (the first option is always the correct answer; the game shuffles them). There are 38 now. |

If you change any of these, update the PDF manual to match, so the experts’ rules stay correct.

## Testing

The `tests` folder has the automated checks used to test this version in a real browser (Chromium), served the same way GitHub Pages serves it:

- **`full_classroom.py`: one complete lesson, 101 checks.**
  - **PIN and menu:** PIN entry, the Teacher menu, settings and Save.
  - **Joining:** two team phones joining with wrong and right codes and naming themselves, plus the teacher remote.
  - **Rounds:** predictions, pausing, every module solved through the screen, questions opening, results and points, a penalty and undo, and the next team.
  - **Settings from another tab:** 8 modules set from a second menu tab, and the team count protected mid-round.
  - **Ending a round:** a 2-strike win, a 3-strike explosion and a timeout.
  - **Mistakes:** every module type's mistake rule.
  - **Reloads and reset:** reloading the projector, then reset.
  - **The other screens:** the phone manual and the demo.
- **`random_rounds.py`: 152 checks.**
  - **Random rounds:** 20 random rounds with 4, 6 or 8 modules and random mistakes, checking that every module, question and score is right.
  - **Layouts:** that nothing spills off the screen on projectors (1024 × 768, 1280 × 720, 1920 × 1080) or on phones (360, 390 and 414 pixels wide).

- **`offline_and_time.py`: 32 checks.**
  - **Time:** typing a custom time, the ±30 s buttons and their limits, saving, and reloading.
  - **The projector’s time controls:** the ready-screen controls and +30 s during a round and while paused.
  - **Offline mode:** switching it on and off, projector penalties and undo, phones showing *No phones today*, an offline win and BOOM, and a full round with the internet completely blocked.

To run them yourself, you need Python and Playwright (`pip install playwright` then `playwright install chromium`). Run `python3 -m http.server 8765` in this folder, then run `python3 tests/full_classroom.py`, `python3 tests/random_rounds.py` and `python3 tests/offline_and_time.py` in a second terminal.
