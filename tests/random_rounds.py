import random
exec(open(__import__('os').path.join(__import__('os').path.dirname(__file__), 'full_classroom.py')).read().split("with sync_playwright() as pw:")[0])
from playwright.sync_api import sync_playwright
random.seed(7)
with sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={"width":1440,"height":900}); errors=[]
    panel = ctx.new_page(); panel.on("pageerror", lambda e: errors.append(str(e))); panel.on("dialog", lambda d: d.accept())
    panel.goto(BASE + "index.html"); panel.evaluate("localStorage.setItem('eo-unlock', JSON.stringify('1234'))"); panel.goto(BASE + "index.html#panel"); panel.wait_for_timeout(400)
    check(J(panel, "S.teams") == 6, "Team change saved mid-round was applied at the next round")
    t = ctx.new_page(); t.on("pageerror", lambda e: errors.append("phone: " + str(e)))
    t.goto(BASE + "index.html#team"); t.evaluate("localStorage.removeItem('eo-phone')"); t.reload(); t.wait_for_timeout(500)
    code = panel.inner_text("#pCode"); t.fill("#tpCode", code); t.click("[data-code]"); t.wait_for_timeout(150)
    t.click('[data-pick="5"]'); t.fill("#tpName", "Stress"); t.click("[data-savename]"); t.wait_for_timeout(300)
    seen = set(); wins = 0
    for r in range(20):
        n = random.choice([4, 6, 8])
        if panel.locator('[data-act="next"]').count(): panel.click('[data-act="next"]'); panel.wait_for_timeout(200)
        if J(panel, "G.team") == 5: panel.click('[data-team="0"]'); panel.wait_for_timeout(150)
        panel.evaluate(f"S.modCount = {n}; S.modTypes = ['kit','lock','room','button','fine','wires','phone','sym']; store.set('eo-settings', S); G.p = makePuzzle(); G.qs = buildQuestions(); G.answers = {{}}; renderPanel();")
        panel.wait_for_timeout(200)
        mods = J(panel, "G.p.mods"); seen.update(mods)
        check(len(mods) == n and len(set(mods)) == n, f"Round {r+1}: {n} different modules {mods}")
        cols = {4:3, 6:4, 8:5}[n]
        check(panel.locator(f".bomb.c{cols}").count() == 1, f"Round {r+1}: grid has {cols} columns")
        check(J(panel, "G.qs.length") == 5 + (8 if n == 4 else n), f"Round {r+1}: {5 + (8 if n == 4 else n)} questions")
        t.wait_for_timeout(150); t.click('#v-team [data-q="p"][data-i="0"]')
        panel.click('[data-act="start"]'); panel.wait_for_timeout(150)
        for k in mods:
            solve(panel, k, mistake=(random.random() < .15 and J(panel, "G.strikes") < 2))
            if J(panel, "G.phase") == "playing": answer_open(t, panel, True)
        ok = J(panel, "G.phase") == "won"; wins += ok
        check(ok, f"Round {r+1}: defused (strikes {J(panel, 'G.strikes')})")
        res = J(panel, "G.results[5]")
        check(res is not None and t.inner_text(".sum").strip() == f"+{res['total']}", f"Round {r+1}: phone result matches (+{res['total'] if res else '?'})")
        wrong = [it for it in res["items"] if it["un"] and not it["ok"] and it["id"] != "p"]
        check(not wrong, f"Round {r+1}: every opened question answered correctly was marked correct {wrong}")
    check(seen == {'kit','lock','room','button','fine','wires','phone','sym'}, "All 8 module types appeared")
    # layout checks
    def no_hscroll(pg, sel, label):
        w = pg.evaluate(f"(() => {{ const e = document.querySelector('{sel}'); return [document.documentElement.scrollWidth, window.innerWidth]; }})()")
        check(w[0] <= w[1] + 1, f"{label}: no sideways scrolling ({w[0]} vs {w[1]})")
    for (vw, vh) in [(1280,720),(1920,1080),(1024,768)]:
        for n in [4,6,8]:
            p2 = ctx.new_page(); p2.set_viewport_size({"width":vw,"height":vh}); p2.on("pageerror", lambda e: errors.append("layout: " + str(e)))
            p2.goto(BASE + "index.html#panel"); p2.evaluate(f"S.modCount={n}; S.modTypes=['kit','lock','room','button','fine','wires','phone','sym']; G.p = makePuzzle(); G.qs = buildQuestions(); G.phase='playing'; G.endsAt=Date.now()+60000; renderPanel();"); p2.wait_for_timeout(300)
            no_hscroll(p2, "body", f"Projector {vw}x{vh}, {n} modules")
            over = p2.evaluate("[...document.querySelectorAll('.bomb .mod')].filter(m => m.scrollWidth > m.clientWidth + 2).map(m => m.getAttribute('aria-label'))")
            check(not over, f"Projector {vw}x{vh}, {n} modules: nothing spills out of a module {over}")
            p2.close()
    for (vw, vh) in [(360,740),(390,844),(414,896)]:
        for view in ["team","remote","manual","setup"]:
            p3 = ctx.new_page(); p3.set_viewport_size({"width":vw,"height":vh})
            p3.goto(BASE + f"index.html#{view}"); p3.wait_for_timeout(500)
            no_hscroll(p3, "body", f"{view} on a {vw}px phone")
            p3.close()
    print("\nERRORS:", errors or "none")
    print(f"\n{len(OKS)} passed, {len(FAILS)} failed"); [print("  FAILED:", f) for f in FAILS]
    br.close()
