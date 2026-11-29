import time, json, re
from playwright.sync_api import sync_playwright
BASE = "http://localhost:8765/"
FAILS, OKS = [], []
def check(cond, msg):
    (OKS if cond else FAILS).append(msg); print(("PASS " if cond else "FAIL ") + msg)

def J(pg, expr): return pg.evaluate(expr)

def solve(panel, k, mistake=False):
    p = lambda e: J(panel, e)
    if k == "kit":
        good = p("G.p.d.items")
        if mistake:
            bad = [x for x in p("G.p.items") if x not in good][0]; panel.click(f'[data-item="{bad}"]'); panel.wait_for_timeout(700)
        for it in good: panel.click(f'[data-item="{it}"]'); panel.wait_for_timeout(150)
    elif k == "lock":
        allowed = p("PERM[G.p.light]")
        if mistake:
            bad = [x for x in ["keep","shut","delay"] if x not in allowed][0]
            panel.click(f'[data-sw="{bad}"]'); panel.click('[data-ans="yes"]'); panel.wait_for_timeout(300)
        for sw in ["keep","shut","delay"]:
            if p(f"!!G.on['{sw}']"): continue
            panel.click(f'[data-sw="{sw}"]'); panel.wait_for_timeout(80)
            panel.click('[data-ans="yes"]' if sw in allowed else '[data-ans="no"]'); panel.wait_for_timeout(80)
        panel.click('[data-act="lock"]')
    elif k == "room":
        n = p("G.p.room.n")
        if mistake:
            for d in "999": panel.click(f'[data-key="{d}"]')
            panel.click('[data-key="ok"]'); panel.wait_for_timeout(300)
        for d in n: panel.click(f'[data-key="{d}"]')
        panel.click('[data-key="ok"]')
    elif k == "button":
        target = p("BTN[G.p.btn]")
        if mistake:
            for _ in range(60):
                if p("G.lamp") != target: break
                panel.wait_for_timeout(100)
            panel.click('[data-act="press"]'); panel.wait_for_timeout(300)
        for _ in range(200):
            if p("G.lamp") == target and p("G.phase") == "playing":
                panel.click('[data-act="press"]'); break
            panel.wait_for_timeout(100)
    elif k == "fine":
        amt = p("fineDue(G.p)")
        if mistake:
            panel.click('[data-fine="0"]'); panel.click('[data-act="issue"]'); panel.wait_for_timeout(300)
        panel.click('[data-fine="0"]')
        for _ in range(amt // 1000): panel.click('[data-fine="1000"]')
        for _ in range((amt % 1000) // 100): panel.click('[data-fine="100"]')
        panel.click('[data-act="issue"]')
    elif k == "wires":
        i = p("wireAnswer(G.p.wires)")
        if mistake:
            j = 0 if i != 0 else 1; panel.click(f'[data-wire="{j}"]'); panel.wait_for_timeout(300)
        panel.click(f'[data-wire="{i}"]')
    elif k == "phone":
        if mistake:
            for d in "000": panel.click(f'[data-dial="{d}"]')
            panel.click('[data-dial="call"]'); panel.wait_for_timeout(300)
        for d in p("G.p.call.num"): panel.click(f'[data-dial="{d}"]')
        panel.click('[data-dial="call"]')
    elif k == "sym":
        order = p("G.p.sym.order")
        if mistake:
            panel.click(f'[data-sym="{order[1]}"]'); panel.wait_for_timeout(700)
        for sname in order: panel.click(f'[data-sym="{sname}"]'); panel.wait_for_timeout(120)
    panel.wait_for_timeout(600)

def answer_open(phone, panel, right=True):
    """Answer every open, unanswered question on a team phone. Returns ids answered."""
    done = []
    qs = J(panel, "G.qs.map(q => ({id:q.id, c:resolve(q), n:q.opts.length, open:answerableNow(q)}))")
    for q in qs:
        if not q["open"]: continue
        btn = phone.locator(f'#v-team [data-q="{q["id"]}"]')
        if btn.count() == 0 or btn.first.is_disabled(): continue
        if phone.locator(f'#v-team [data-q="{q["id"]}"][aria-pressed="true"]').count(): continue
        c = q["c"] if q["c"] is not None else 0
        i = c if right else (c + 1) % q["n"]
        phone.click(f'#v-team [data-q="{q["id"]}"][data-i="{i}"]'); phone.wait_for_timeout(120)
        done.append(q["id"])
    return done

def join(phone, code, team_idx, name):
    phone.wait_for_selector("#tpCode", timeout=5000)
    phone.fill("#tpCode", "WXYZ"); phone.click("[data-code]"); phone.wait_for_timeout(150)
    check("No room" in phone.inner_text(".jmsg"), f"{name}: wrong room code is rejected")
    phone.fill("#tpCode", code.lower()); phone.click("[data-code]"); phone.wait_for_timeout(200)
    check(phone.locator("[data-pick]").count() > 0, f"{name}: right code (typed lowercase) opens the team step")
    check(phone.locator("[data-savename]").is_disabled(), f"{name}: Join is disabled until a team is picked")
    phone.click(f'[data-pick="{team_idx}"]'); phone.fill("#tpName", name); phone.wait_for_timeout(600)
    check(phone.input_value("#tpName") == name, f"{name}: typed name survives live updates")
    phone.click("[data-savename]"); phone.wait_for_timeout(400)
    check(name in phone.inner_text(".tp-team"), f"{name}: phone shows the team name after joining")

with sync_playwright() as pw:
    br = pw.chromium.launch()
    ctx = br.new_context(viewport={"width":1440, "height":900})
    errors = []
    def watch(pg, label):
        pg.on("pageerror", lambda e: errors.append(f"{label}: {e}"))
        pg.on("console", lambda m: errors.append(f"{label} console: {m.text}") if m.type == "error" and "favicon" not in m.text and "fonts" not in m.text and "ERR_NAME_NOT_RESOLVED" not in m.text else None)
        pg.on("dialog", lambda d: d.accept())
        return pg
    panel = watch(ctx.new_page(), "panel")
    # ---------- PIN ----------
    panel.goto(BASE + "index.html"); panel.wait_for_timeout(400)
    check(panel.is_visible("#v-lock") and not panel.is_visible("#v-setup"), "Fresh device opens on the PIN screen")
    check(panel.inner_text("#pinMsg") == "", "GitHub version shows no PIN hint")
    panel.fill("#pinIn", "0000"); panel.click("#pinGo")
    check("not correct" in panel.inner_text("#pinMsg"), "Wrong PIN is rejected")
    panel.fill("#pinIn", "1234"); panel.keyboard.press("Enter"); panel.wait_for_timeout(300)
    check(panel.is_visible("#v-setup"), "Correct PIN (Enter key) opens the Teacher menu")
    # ---------- MENU ----------
    check(panel.locator(".tile:visible").count() == 6, "Menu shows 6 screen tiles including the PDF")
    check(panel.inner_text("#teamLink").endswith("index.html#team"), "Menu shows the student phone link")
    r = ctx.request.get(BASE + "expert-manual-print.pdf"); check(r.status == 200 and r.headers.get("content-type","").startswith("application/pdf"), "PDF link downloads the manual")
    panel.select_option("#sTeams", "4"); panel.wait_for_timeout(100)
    check(panel.locator("#sNames input").count() == 4, "Changing teams to 4 shows 4 name boxes")
    check(not panel.is_disabled("#sSave"), "Save is enabled after a change")
    for k in ["wires","phone","sym"]: panel.uncheck(f'[data-type="{k}"]')
    panel.select_option("#sMods", "6"); panel.wait_for_timeout(100)
    check(J(panel, "DRAFT.modCount") == 4, "Can't choose 6 modules with only 5 types checked")
    panel.uncheck('[data-type="fine"]'); panel.wait_for_timeout(50)
    panel.click('[data-type="button"]'); panel.wait_for_timeout(50)
    check(panel.is_checked('[data-type="button"]'), "Can't uncheck below the module count")
    panel.fill('[data-name="0"]', "Alpha"); panel.click("#sSave"); panel.wait_for_timeout(200)
    check("Saved" in panel.inner_text("#sStatus") and panel.is_disabled("#sSave"), "Save applies and disables the button")
    panel.reload(); panel.wait_for_timeout(400)
    check(J(panel, "S.teams") == 4 and J(panel, "S.modCount") == 4 and J(panel, "nm(0)") == "Alpha", "Settings and names survive a reload")
    check(sorted(J(panel, "G.p.mods")) == sorted(["kit","lock","room","button"]), "Round uses only the 4 checked types")
    # ---------- PANEL ----------
    panel.click('.tile[href="#panel"]'); panel.wait_for_timeout(400)
    check(panel.is_visible("#v-panel") and panel.is_visible(".bover"), "Tile opens the projector panel on the ready screen")
    code = panel.inner_text("#pCode"); check(len(code) == 4, f"Join code shown on the projector ({code})")
    check(panel.locator(".bomb .mod").count() == 6, "4-module panel has 6 slots (4 + timer + radio)")
    check(panel.is_disabled("#bRule") and panel.is_disabled("#bPause"), "Strike and Pause are disabled before the start")
    check(panel.locator(".simnote:visible").count() == 0, "No simulated-teams note in the real version")
    # ---------- PHONES ----------
    lone = watch(br.new_context().new_page(), "lone phone")
    lone.goto(BASE + "index.html#team"); lone.wait_for_timeout(3800)
    check("Can’t reach the projector" in lone.inner_text("#v-team"), "A phone with no projector says it can’t connect")
    lone.close()
    t2 = watch(ctx.new_page(), "Bravo phone"); t2.goto(BASE + "index.html#team"); t2.wait_for_timeout(500)
    check(t2.is_visible("#v-team") and not t2.is_visible("#v-lock"), "Team phone opens with no PIN")
    check(t2.locator('a[href="#setup"]:visible').count() == 0, "Team phone has no link to the Teacher menu")
    join(t2, code, 1, "Bravo")
    t3 = watch(ctx.new_page(), "Charlie phone"); t3.goto(BASE + "index.html#team"); t3.evaluate("localStorage.removeItem('eo-phone')"); t3.reload(); t3.wait_for_timeout(500)
    join(t3, code, 2, "Charlie")
    panel.wait_for_timeout(300)
    lb = panel.inner_text(".lb")
    check("Bravo" in lb and "Charlie" in lb, "Team names chosen on phones appear on the projector leaderboard")
    remote = watch(ctx.new_page(), "remote"); remote.goto(BASE + "index.html#remote"); remote.wait_for_timeout(600)
    check(remote.locator("[data-rloud]").count() == 3 and "Bravo" in remote.inner_text("#v-remote"), "Remote lists the 3 waiting teams by name")
    # ---------- READY: predictions ----------
    t2.click('#v-team [data-q="p"][data-i="0"]'); t2.wait_for_timeout(200)
    check(t2.locator('#v-team .qcard.waiting').count() >= 4, "Locked questions are visible before the start")
    check(t2.locator('#v-team .qcard.waiting .opt').first.is_disabled(), "Locked question choices can’t be tapped")
    check("1 of 1 answered" in panel.inner_text(".wt"), "Projector answer bar counts the prediction")
    # ---------- ROUND 1: clean win ----------
    panel.click('[data-act="start"]'); panel.wait_for_timeout(400)
    check(J(panel, "G.phase") == "playing", "Start the countdown starts the round")
    t2.wait_for_timeout(200)
    check(t2.locator('#v-team [data-q="p"]').first.is_disabled(), "Prediction locks when the clock starts")
    t1 = J(panel, "G.endsAt - Date.now()"); panel.click("#bPause"); panel.wait_for_timeout(1200)
    check(J(panel, "G.phase") == "paused" and panel.is_visible(".bover"), "Pause shows the paused screen")
    panel.click('[data-act="resume"]'); panel.wait_for_timeout(100)
    check(abs((J(panel, "G.endsAt - Date.now()")) - t1) < 1500, "Timer doesn’t run while paused")
    a = answer_open(t2, panel, True); check(len(a) == 4, f"4 quiz questions open at the start ({len(a)})")
    answer_open(t3, panel, False)
    for k in J(panel, "G.p.mods"):
        solve(panel, k)
        check(J(panel, f"!!G.solved['{k}']") or J(panel, "G.phase") == "won", f"Round 1: {k} solved through the UI")
        if J(panel, "G.phase") == "playing":
            t2.wait_for_timeout(250); n = len(answer_open(t2, panel, True))
            check(n >= 1, f"Round 1: phone question(s) opened after {k} ({n})")
    check(J(panel, "G.phase") == "won" and "Panel defused" in panel.inner_text(".bover"), "All modules safe = Panel defused!")
    check(J(panel, "G.strikes") == 0 and panel.locator("text=Safety hero").count() == 1, "Zero strikes earns Safety hero")
    exp = J(panel, "G.results[1].total"); t2.wait_for_timeout(300)
    check(t2.locator(".sum").count() and t2.inner_text(".sum").strip() == f"+{exp}", f"Bravo phone shows +{exp} for the round")
    check(J(panel, "G.results[1].items.find(x => x.id === 'p').ok"), "Correct prediction (zero strikes) is scored")
    lastk = J(panel, "G.lastSolved")
    check(all(not it["un"] for it in J(panel, f"G.results[1].items.filter((x, i) => G.qs[i].unlock === '{lastk}')")), "Questions for the last module are marked as not opened")
    check(J(panel, "G.results[2].total") <= 40, "Charlie (wrong answers) scored little")
    check(J(panel, "SC[0].best") == J(panel, "G.score") and J(panel, "G.score") > 0, "Alpha keeps its round score")
    # ---------- remote penalty ----------
    remote.click('[data-rloud="2"]'); t3.wait_for_timeout(400)
    check(t3.locator(".loudbar").count() == 1, "Too loud on the remote flashes on Charlie’s phone")
    before = J(panel, "total(2)"); remote.click("[data-rundo]"); panel.wait_for_timeout(300)
    check(J(panel, "total(2)") == before + 50, "Undo gives the 50 points back")
    # ---------- next team ----------
    panel.click('[data-act="next"]'); panel.wait_for_timeout(400)
    t2.wait_for_timeout(300); t3.wait_for_timeout(100)
    check("You’re playing" in t2.inner_text("#v-team"), "Bravo’s phone says You’re playing! on its turn")
    check("You’re on deck" in t3.inner_text("#v-team"), "Charlie’s phone shows On deck")
    check(J(panel, "S.round") >= 1 and J(panel, "G.qs.length") > 0, "Next team loads a new round and questions")
    # ---------- settings from another tab: 8 modules ----------
    menu = watch(ctx.new_page(), "menu tab"); menu.goto(BASE + "index.html#setup"); menu.wait_for_timeout(400)
    for k in ["wires","phone","sym","fine"]: menu.check(f'[data-type="{k}"]')
    menu.select_option("#sMods", "8"); menu.wait_for_timeout(100)
    check(J(menu, "DRAFT.roundSec") == 480, "Choosing 8 modules sets 8 minutes")
    menu.click("#sSave"); panel.wait_for_timeout(600)
    check(J(panel, "G.p.mods.length") == 8 and panel.locator(".bomb.c5").count() == 1, "Open projector tab picks up 8 modules from the menu tab")
    check(panel.locator(".console.wide").count() == 1, "8-module layout moves the sidebar below")
    # ---------- ROUND 2: 8 modules with two mistakes ----------
    panel.click('[data-act="start"]'); panel.wait_for_timeout(300)
    menu.reload(); menu.wait_for_timeout(300); menu.select_option("#sTeams", "6"); menu.click("#sSave"); menu.wait_for_timeout(200)
    check("Finish the round first" in menu.inner_text("#sStatus"), "Menu tab refuses to change teams in the middle of a round")
    check(J(panel, "S.teams") == 4 and J(panel, "SC.length") == 4, "Projector keeps 4 teams until the round ends")
    mods = J(panel, "G.p.mods"); mistakes = 0
    for k in mods:
        if J(panel, "G.phase") != "playing": break
        mk = mistakes < 2; solve(panel, k, mistake=mk); mistakes += 1 if mk else 0
        check(J(panel, f"!!G.solved['{k}']") or J(panel, "G.phase") == "won", f"Round 2: {k} solved{' after a mistake' if mk else ''}")
        answer_open(t3, panel, True)
    check(J(panel, "G.phase") == "won" and J(panel, "G.strikes") == 2, "Round 2 won with exactly 2 strikes")
    check(J(panel, "G.fines") == 1000, "Two strikes = 1,000 baht in fines")
    # ---------- ROUND 3: three strikes explode ----------
    panel.click('[data-act="next"]'); panel.wait_for_timeout(300)
    panel.click('[data-act="start"]'); panel.wait_for_timeout(300)
    menu.evaluate("(() => { const s = JSON.parse(localStorage.getItem('eo-settings')); s.teams = 6; localStorage.setItem('eo-settings', JSON.stringify(s)); })()"); panel.wait_for_timeout(300)
    check(J(panel, "S.teams") == 4 and J(panel, "SC.length") == 4, "A team change written mid-round by another tab waits on the projector")
    for i in range(3): panel.click("#bRule"); panel.wait_for_timeout(250)
    panel.click('[data-act="next"]'); panel.wait_for_timeout(300)
    check(J(panel, "S.teams") == 6 and J(panel, "SC.length") == 6 and panel.locator("[data-team]").count() == 6, "…and is applied when the next round loads")
    panel.click('[data-act="start"]'); panel.wait_for_timeout(200)
    for i in range(3): panel.click("#bRule"); panel.wait_for_timeout(250)
    check(J(panel, "G.phase") == "lost" and "BOOM" in panel.inner_text(".bover"), "Three strikes = BOOM!")
    check(J(panel, "SC[G.team].best") == 0, "An exploded round scores 0")
    # ---------- ROUND 4: time runs out ----------
    panel.click('[data-act="next"]'); panel.wait_for_timeout(300)
    panel.click('[data-act="start"]'); panel.wait_for_timeout(200)
    panel.evaluate("G.endsAt = Date.now() + 1200"); panel.wait_for_timeout(2000)
    check(J(panel, "G.phase") == "lost" and J(panel, "G.why") == "time", "Timer reaching 0:00 = BOOM!")
    # ---------- each module type: every mistake costs a strike ----------
    for k in ["kit","lock","room","button","fine","wires","phone","sym"]:
        panel.evaluate(f"S.modTypes = ['kit','lock','room','button','fine','wires','phone','sym']; S.modCount = 4;")
        panel.click('[data-act="next"]'); panel.wait_for_timeout(200)
        panel.evaluate(f"""() => {{ const others = ['kit','lock','room','button','fine','wires','phone','sym'].filter(x => x !== '{k}'); G.p.mods = ['{k}'].concat(others.slice(0, 3)); G.qs = buildQuestions(); renderPanel(); }}""")
        panel.click('[data-act="start"]'); panel.wait_for_timeout(200)
        solve(panel, k, mistake=True)
        check(J(panel, "G.strikes") == 1 and J(panel, f"!!G.solved['{k}']"), f"{k}: a mistake gives 1 strike, then it can still be solved")
        panel.click("#bRule"); panel.click("#bRule"); panel.wait_for_timeout(300)
    # ---------- reload keeps everything ----------
    panel.click('[data-act="next"]'); panel.wait_for_timeout(200)
    oldcode = panel.inner_text("#pCode"); panel.reload(); panel.wait_for_timeout(600)
    check(panel.inner_text("#pCode") == oldcode, "Join code stays the same after reloading the projector")
    t2.wait_for_timeout(800)
    check("Bravo" in t2.inner_text(".tp-team"), "Phones stay joined after the projector reloads")
    # ---------- reset ----------
    panel.click('[data-act="reset"]'); panel.wait_for_timeout(600)
    check(panel.inner_text("#pCode") != oldcode and J(panel, "total(1)") == 0 and J(panel, "nm(1)") == "Bravo", "Reset clears scores, keeps names, makes a new code")
    t2.wait_for_timeout(500)
    check(t2.locator("#tpCode").count() == 1, "After reset, phones must join again with the new code")
    # ---------- manual ----------
    man = watch(ctx.new_page(), "manual"); man.goto(BASE + "index.html#manual"); man.wait_for_timeout(400)
    check(man.is_visible("#v-manual") and man.locator(".msec").count() == 9, "Phone manual opens with no PIN and has all 8 modules")
    check(man.locator('a[href="#setup"]:visible').count() == 0, "Phone manual has no link to the Teacher menu")
    man.locator(".v").first.click(); check(man.locator(".v.open").count() == 1, "Tapping a word shows the Thai translation")
    man.click('[data-jump="sym"]'); man.wait_for_timeout(2000)
    check(man.evaluate("document.getElementById('m-sym').getBoundingClientRect().top") < 200, "Module finder jumps to the right section")
    check(man.locator("b.vb").count() > 50, "Unit vocabulary is bold in the manual")
    # ---------- demo.html ----------
    demo = watch(ctx.new_page(), "demo"); demo.goto(BASE + "demo.html"); demo.wait_for_timeout(800)
    check(demo.locator(".cell").count() == 6 and demo.is_visible("#cell-lock"), "demo.html shows all six screens")
    demo.click('[data-enl="panel"]'); demo.wait_for_timeout(200); demo.click('#fProj [data-act="start"]'); demo.wait_for_timeout(8000)
    check(J(demo, "Object.keys(G.answers).length") >= 1, "Simulated teams answer in the demo only")
    check(J(t2, "PUB.code") == J(panel, "CODE"), "Opening the demo doesn’t disturb real phones")
    br.close()
    print("\nERRORS:", errors if errors else "none")
    print(f"\n{len(OKS)} passed, {len(FAILS)} failed")
    for f in FAILS: print("  FAILED:", f)
