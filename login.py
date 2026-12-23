import sys

from playwright.sync_api import sync_playwright, TimeoutError, Error

URL = "https://sp.ritsumei.ac.jp/studentportal/s/student10"
WAIT_MINUTES = 10

print("開いた Chrome でログインしてください。")
print("「サインインの状態を維持しますか？」では「はい」を選んでください。")
print("ログインが終わると、自動で保存して閉じます。")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, channel="chrome")
    context = browser.new_context()
    page = context.new_page()

    # 学部生ページに着いたら、ログインが終わったということ
    try:
        page.goto(URL)
        page.wait_for_url(URL + "**", timeout=WAIT_MINUTES * 60 * 1000)
        cookies = context.cookies()
    except TimeoutError:
        print(f"{WAIT_MINUTES} 分たってもログインが終わりませんでした。もう一度やり直してください。")
        sys.exit(1)
    except Error:
        print("ログインの途中で止まりました。Chrome を閉じた場合や、ネットにつながっていない場合に出ます。")
        print("もう一度やり直してください。")
        sys.exit(1)

    found = False
    for cookie in cookies:
        if cookie["name"] == "ESTSAUTHPERSISTENT":
            found = True

    if found:
        context.storage_state(path="auth.json")
        print("保存しました")
    else:
        print("保存できませんでした。「サインインの状態を維持しますか？」で「はい」を選んで、もう一度やり直してください。")
        sys.exit(1)
