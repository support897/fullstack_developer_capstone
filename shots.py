from playwright.sync_api import sync_playwright
exe="/home/hatch/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell"
OUT="/home/hatch/workspace/your_files/"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=exe)
    ctx=b.new_context(viewport={"width":1400,"height":1000})
    pg=ctx.new_page()
    # admin login/logout
    pg.goto("http://127.0.0.1:8000/admin/login/")
    pg.fill("#id_username","root"); pg.fill("#id_password","root12345"); pg.click("input[type=submit]")
    pg.wait_for_timeout(1500); pg.screenshot(path=OUT+"admin_login.png")
    pg.click("text=Log out"); pg.wait_for_timeout(1200); pg.screenshot(path=OUT+"admin_logout.png")
    # home before login
    pg.goto("http://127.0.0.1:8000/djangoapp/"); pg.wait_for_timeout(1200)
    pg.screenshot(path=OUT+"get_dealers.png")
    pg.screenshot(path=OUT+"deployed_landingpage.png")
    # login as ilse
    pg.goto("http://127.0.0.1:8000/djangoapp/login/")
    pg.fill("input[name=username]","ilse"); pg.fill("input[name=password]","ilse12345")
    pg.click("button[type=submit]"); pg.wait_for_timeout(1500)
    pg.screenshot(path=OUT+"get_dealers_loggedin.png")
    pg.screenshot(path=OUT+"deployed_loggedin.png")
    # filter by state Kansas
    pg.goto("http://127.0.0.1:8000/djangoapp/?state=Kansas"); pg.wait_for_timeout(1200)
    pg.screenshot(path=OUT+"dealersbystate.png")
    # dealer detail + reviews
    pg.goto("http://127.0.0.1:8000/djangoapp/dealer/1"); pg.wait_for_timeout(1200)
    pg.screenshot(path=OUT+"dealer_id_reviews.png")
    pg.screenshot(path=OUT+"deployed_dealer_detail.png")
    # post review before submission
    pg.goto("http://127.0.0.1:8000/djangoapp/postreview/1"); pg.wait_for_timeout(1000)
    pg.fill("textarea[name=review]","Fantastic services! Best dealer experience ever.")
    pg.check("input[name=purchase]"); pg.wait_for_timeout(500)
    pg.screenshot(path=OUT+"dealership_review_submission.png")
    pg.click("button[type=submit]"); pg.wait_for_timeout(1500)
    pg.screenshot(path=OUT+"added_review.png")
    pg.screenshot(path=OUT+"deployed_add_review.png")
    print(pg.url); print(pg.inner_text("body")[:350].replace("\n"," | "))
    b.close()
