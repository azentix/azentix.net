# Generates the Seedfarer pages (en + uk). Run: python3 seedfarer/gen.py
import pathlib

ROOT = pathlib.Path(__file__).parent
UPDATED = {"en": "November 30, 2026", "uk": "30 листопада 2026"}

T = {
    "en": dict(
        name="Seedfarer: Cozy Farm", short="Seedfarer", overview="Overview", support="Support", privacy="Privacy",
        other="Українською", other_href="/seedfarer/uk", other_over="Про гру", other_sup="Підтримка", other_priv="Політика приватності",
    ),
    "uk": dict(
        name="Seedfarer: Затишна ферма", short="Seedfarer", overview="Про гру", support="Підтримка", privacy="Приватність",
        other="In English", other_href="/seedfarer", other_over="Overview", other_sup="Support", other_priv="Privacy policy",
    ),
}


def base(lang):
    return "/seedfarer" if lang == "en" else "/seedfarer/uk"


def page(lang, key, title, desc, body):
    t = T[lang]
    b = base(lang)
    nav = "".join(
        f'<a href="{b}/{p}"{" aria-current=\"page\"" if k == key else ""}>{t[k]}</a>'
        for k, p in (("overview", ""), ("support", "support/"), ("privacy", "privacy/"))
    )
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#0e1f12">
  <meta property="og:title" content="{t['name']}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="https://azentix.net/seedfarer/img/home_{lang}.jpg">
  <link rel="icon" href="/seedfarer/img/icon.png">
  <link rel="stylesheet" href="/seedfarer/seedfarer.css">
</head>
<body>
<div class="ambient"><i></i><i></i><i></i></div>

<header class="topbar">
  <div class="wrap">
    <a class="brand" href="{b}/"><img src="/seedfarer/img/icon.png" alt="">Seedfarer <small>by Azentix</small></a>
    <nav>
      {nav}
    </nav>
  </div>
</header>
{body}
<footer>
  <div class="wrap">
    <span>&copy; 2026 Azentix</span>
    <span><a href="/">azentix.net</a><a href="{b}/support/">{t['support']}</a><a href="{b}/privacy/">{t['privacy']}</a><a href="mailto:support@azentix.net">support@azentix.net</a></span>
  </div>
</footer>
</body>
</html>
"""


def doc(lang, side_title, toc, h1, intro, other_link, sections):
    aside = "".join(f'\n  <a href="#{i}">{n}</a>' for i, n, _ in sections)
    art = "".join(f'\n\n  <h2 id="{i}">{n}</h2>\n  {html}' for i, n, html in sections)
    return f"""
<main class="wrap doc">
<aside>
  <p>{side_title}</p>{aside}
</aside>
<article>
  <h1>{h1}</h1>
  <p class="intro">{intro}</p>
  <p class="langs">{other_link}</p>{art}
</article>
</main>
"""


SHOTS = ["home", "build", "orders", "factory", "islands"]
ALTS = {
    "en": ["The farm with fields, a windmill and a small town", "The build menu with farm buildings",
           "Neighbours' orders to fill", "The bakery with its recipes", "New lands to unlock"],
    "uk": ["Ферма з полями, млином і містечком", "Меню будівництва з фермерськими будівлями",
           "Замовлення сусідів", "Пекарня з рецептами", "Нові землі, які можна відкрити"],
}


def overview(lang):
    t = T[lang]
    phones = "".join(
        f'\n        <img src="/seedfarer/img/{n}_{lang}.jpg" alt="{a}" width="603" height="1311" loading="lazy">'
        for n, a in zip(SHOTS, ALTS[lang])
    )
    if lang == "en":
        lead = "Plant crops, raise animals, build mills and bakeries and grow a small farm into a busy town. A calm game you can pick up for a minute or an evening."
        note = "On the App Store · Free to play · iPhone"
        store_btn = "Download on the App Store"
        pills = ["20 crops", "4 kinds of animals", "Workshops", "100+ levels", "Plays offline", "No ads", "No data collected"]
        how_label, how_title = "How it plays", "Sow, harvest, make, sell"
        how_sub = "Everything grows in real time, also while the game is closed. Come back and your fields are ready."
        steps = [("Sow and harvest", "Pick a crop, tap your plots and come back when it is ripe. Wheat takes a minute, saffron takes hours."),
                 ("Make goods", "The mill turns wheat into flour, the bakery turns flour into bread. Animals give eggs, milk, wool and honey."),
                 ("Fill orders", "Neighbours ask for goods and pay in coins and experience. New levels unlock new crops and buildings.")]
        feat_label, feat_title = "Features", "A farm that keeps growing"
        cards = [("A small town", "Houses bring residents, the town hall collects taxes and decorations give bonuses."),
                 ("New lands", "Sunny Hill, Cedar Woods, Blossom Meadows, Snowy Vale and more, each with its own scenery."),
                 ("Master stars", "After level 100 every new level gives a master star that raises all your income."),
                 ("Fair and quiet", "No ads, no subscriptions, no account. Gem packs are optional one-time purchases."),
                 ("Offline", "The game needs no internet connection and keeps your farm on your phone."),
                 ("Two languages", "Ukrainian and English, switch any time in Settings.")]
        cta_t, cta_p, cta_b = "Questions?", "Purchases, progress and how the game works are covered on the support page.", "Open support"
        how_btn = "How it plays"
    else:
        lead = "Сій, збирай урожай, заводь тварин, будуй млини й пекарні та перетворюй маленьку ферму на жваве містечко. Спокійна гра на хвилинку чи на цілий вечір."
        note = "В App Store · Безкоштовно · iPhone"
        store_btn = "Завантажити в App Store"
        pills = ["20 культур", "4 види тварин", "Майстерні", "100+ рівнів", "Без інтернету", "Без реклами", "Не збирає даних"]
        how_label, how_title = "Як грати", "Посій, збери, зроби, продай"
        how_sub = "Усе росте в реальному часі, навіть коли гра закрита. Повертайся — і поля вже дозріли."
        steps = [("Сій і збирай", "Обери культуру, торкайся грядок і повертайся, коли дозріє. Пшениця — за хвилину, шафран — за кілька годин."),
                 ("Виробляй товари", "Млин перетворює пшеницю на борошно, пекарня — борошно на хліб. Тварини дають яйця, молоко, вовну й мед."),
                 ("Виконуй замовлення", "Сусіди просять товари й платять монетами та досвідом. Нові рівні відкривають нові культури й будівлі.")]
        feat_label, feat_title = "Можливості", "Ферма, що росте разом із тобою"
        cards = [("Містечко", "Будинки приносять мешканців, ратуша збирає податки, прикраси дають бонуси."),
                 ("Нові землі", "Сонячний Пагорб, Кедровий Ліс, Квітучі Луки, Сніжна Долина та інші — кожна зі своїм пейзажем."),
                 ("Зірки майстра", "Після 100 рівня кожен новий рівень дає зірку майстра, що збільшує всі прибутки."),
                 ("Чесно й спокійно", "Без реклами, підписок і реєстрації. Самоцвіти — необов’язкові разові покупки."),
                 ("Без інтернету", "Гра не потребує з’єднання й зберігає ферму на телефоні."),
                 ("Дві мови", "Українська та англійська, перемикаються в налаштуваннях.")]
        cta_t, cta_p, cta_b = "Є питання?", "Покупки, прогрес і правила гри — на сторінці підтримки.", "Відкрити підтримку"
        how_btn = "Як грати"
    b = base(lang)
    pills_html = "".join(f'<span class="pill">{p}</span>' for p in pills)
    steps_html = "".join(f'\n        <div class="step"><h3>{h}</h3><p>{p}</p></div>' for h, p in steps)
    cards_html = "".join(f'\n        <div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in cards)
    title_main, title_sub = t["name"].split(": ")
    body = f"""
<main>
  <section class="hero">
    <div class="wrap">
      <img class="icon" src="/seedfarer/img/icon.png" alt="Seedfarer icon">
      <h1>{title_main}:<br><span class="g">{title_sub}</span></h1>
      <p class="lead">{lead}</p>
      <div class="actions">
        <a class="btn primary" href="https://apps.apple.com/app/seedfarer-cozy-farm/id6838083010" target="_blank" rel="noopener">
          <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.37 12.6c-.02-2.3 1.88-3.4 1.96-3.46-1.07-1.56-2.73-1.78-3.32-1.8-1.41-.14-2.76.83-3.47.83-.72 0-1.82-.81-3-.79-1.54.02-2.96.9-3.76 2.28-1.6 2.78-.41 6.9 1.15 9.15.76 1.1 1.67 2.34 2.86 2.3 1.15-.05 1.58-.74 2.97-.74 1.38 0 1.77.74 2.98.72 1.23-.02 2.01-1.12 2.76-2.23.87-1.28 1.23-2.52 1.25-2.58-.03-.01-2.4-.92-2.38-3.68zM14.1 5.86c.63-.77 1.06-1.83.94-2.89-.91.04-2.02.61-2.67 1.37-.58.67-1.1 1.76-.96 2.8 1.02.08 2.06-.52 2.69-1.28z"/></svg>
          {store_btn}
        </a>
        <a class="btn" href="#how">{how_btn}</a>
        <a class="btn" href="{b}/support/">{t['support']}</a>
      </div>
      <p class="note">{note}</p>
      <p class="langs">{t['other']}: <a href="{t['other_href']}/">{t['other_over']}</a></p>
      <div class="pills">
        {pills_html}
      </div>
      <div class="phones">{phones}
      </div>
    </div>
  </section>

  <section class="block" id="how">
    <div class="wrap">
      <p class="label">{how_label}</p>
      <h2 class="title">{how_title}</h2>
      <p class="sub">{how_sub}</p>
      <div class="steps">{steps_html}
      </div>
    </div>
  </section>

  <section class="block" id="features">
    <div class="wrap">
      <p class="label">{feat_label}</p>
      <h2 class="title">{feat_title}</h2>
      <div class="grid">{cards_html}
      </div>
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <div class="cta">
        <h2>{cta_t}</h2>
        <p>{cta_p}</p>
        <a class="btn primary" href="{b}/support/">{cta_b}</a>
      </div>
    </div>
  </section>
</main>
"""
    return page(lang, "overview", f"{t['name']} — " + ("a cozy farm game for iPhone" if lang == "en" else "затишна гра-ферма для iPhone"), lead, body)


def privacy(lang):
    t = T[lang]
    mail = '<a href="mailto:support@azentix.net">support@azentix.net</a>'
    if lang == "en":
        s = [
            ("summary", "Summary", "<p><strong>Seedfarer collects no personal data.</strong> It has no registration, no advertising, no analytics and no tracking, and it does not connect to our servers. The game is published by Azentix.</p>"),
            ("data", "What the game stores", "<p>Your farm, level, coins, gems, settings and chosen language are saved only on your device, in the app's own storage. They never leave the device, except as part of your own device backups (iCloud or iTunes), which Apple handles.</p>"),
            ("not", "What it never collects", "<p>The game does not collect your name, email address, phone number, contacts, location, photos, microphone or camera input, advertising identifier, browsing history or any usage statistics. It contains no third-party advertising or analytics code.</p>"),
            ("purchases", "Purchases", "<p>Gem packs are sold through Apple's In-App Purchase. Apple handles the payment; we never receive your name, Apple ID, card or billing details. The game checks the purchase on your device only to add the gems. Apple's privacy policy covers the transaction itself.</p>"),
            ("delete", "Deleting your data", "<p>Delete the app to remove all of its data from your device. You can also start over in Settings with Start over. Because we hold no data about you, there is nothing to delete on our side.</p>"),
            ("children", "Children", "<p>The game is suitable for all ages. Since it collects no personal information, it collects none from children either.</p>"),
            ("changes", "Changes", "<p>If this policy changes we will update this page and the date at the top.</p>"),
            ("contact", "Contact", f"<p>Azentix, {mail}.</p>"),
        ]
        intro = f"Last updated {UPDATED[lang]}."
    else:
        s = [
            ("summary", "Коротко", "<p><strong>Seedfarer не збирає жодних персональних даних.</strong> Немає реєстрації, реклами, аналітики й відстеження, гра не з’єднується з нашими серверами. Видавець гри — Azentix.</p>"),
            ("data", "Що зберігає гра", "<p>Твоя ферма, рівень, монети, самоцвіти, налаштування й мова зберігаються лише на пристрої, у сховищі самої гри. Вони не залишають пристрій, хіба що в складі твоїх власних резервних копій (iCloud чи iTunes), якими керує Apple.</p>"),
            ("not", "Чого гра ніколи не збирає", "<p>Гра не збирає ім’я, email, номер телефону, контакти, місцезнаходження, фото, звук із мікрофона чи зображення з камери, рекламний ідентифікатор, історію переглядів чи будь-яку статистику використання. У ній немає стороннього рекламного чи аналітичного коду.</p>"),
            ("purchases", "Покупки", "<p>Самоцвіти продаються через вбудовані покупки Apple. Оплату обробляє Apple; ми не отримуємо твого імені, Apple ID, картки чи платіжних даних. Гра перевіряє покупку на пристрої лише для того, щоб нарахувати самоцвіти. Саму транзакцію регулює політика приватності Apple.</p>"),
            ("delete", "Видалення даних", "<p>Видали гру, щоб прибрати всі її дані з пристрою. Почати заново можна й у налаштуваннях: «Почати спочатку». Оскільки ми не маємо жодних даних про тебе, на нашому боці видаляти нічого.</p>"),
            ("children", "Діти", "<p>Гра підходить для будь-якого віку. Вона не збирає персональних даних, тож не збирає їх і від дітей.</p>"),
            ("changes", "Зміни", "<p>Якщо політика зміниться, ми оновимо цю сторінку й дату вгорі.</p>"),
            ("contact", "Контакти", f"<p>Azentix, {mail}.</p>"),
        ]
        intro = f"Оновлено {UPDATED[lang]}."
    other = f'{t["other"]}: <a href="{t["other_href"]}/privacy/">{t["other_priv"]}</a>'
    h1 = "Privacy" if lang == "en" else "Політика приватності"
    body = doc(lang, t["privacy"], None, h1, intro, other, s)
    desc = "Seedfarer collects no personal data: no account, no ads, no analytics." if lang == "en" else "Seedfarer не збирає персональних даних: без реєстрації, реклами й аналітики."
    return page(lang, "privacy", f"{h1} — {t['name']}", desc, body)


def support(lang):
    t = T[lang]
    if lang == "en":
        mail = '<a href="mailto:support@azentix.net?subject=Seedfarer">support@azentix.net</a>'
        s = [
            ("contact", "Contact us", f"<p>Write to {mail}. We read every message and usually answer within two working days. It helps if you include your iPhone model, iOS version, the game version and what you did just before the problem.</p>"),
            ("start", "Getting started", "<p>Tap «Crops», pick wheat and tap your plots to sow. When the wheat is ripe, tap a plot to harvest. Hints at the top of the screen show the next step. Build new things with the hammer button.</p><h3>Why can't I build something?</h3><p>Each building needs a certain level, coins and sometimes materials. The build menu shows what is missing.</p>"),
            ("time", "Time and progress", "<p>Crops, animals and workshops keep working while the game is closed. Your farm is saved on the device automatically.</p><h3>Can I move my farm to another phone?</h3><p>Not yet: the farm lives on this device. A device backup restored to a new iPhone brings it along.</p><h3>How do I start over?</h3><p>Open Settings and choose Start over. This cannot be undone.</p>"),
            ("gems", "Gems and purchases", "<p>Gems speed up crops and production and unlock new lands. You also earn them by playing. Gem packs can be bought in the shop (tap 💎 at the top), but nothing in the game requires it. There are no ads and no subscriptions.</p><h3>I paid but the gems did not arrive</h3><p>Restart the game: an unfinished purchase is completed on the next launch. In the shop, Restore Purchases re-applies purchases tied to your Apple ID. If the gems still have not arrived, write to us with the order number from Apple's receipt email.</p><h3>Can I get a refund?</h3><p>Refunds are handled by Apple: open <a href=\"https://reportaproblem.apple.com\">reportaproblem.apple.com</a>, sign in and choose the purchase.</p>"),
            ("language", "Language", "<p>The game is in Ukrainian and English. Change it in Settings.</p>"),
            ("privacy", "Privacy", '<p>The game collects no personal data. See the <a href="/seedfarer/privacy/">privacy policy</a>.</p>'),
        ]
        h1, intro = "Support", "Help with Seedfarer: Cozy Farm."
    else:
        mail = '<a href="mailto:support@azentix.net?subject=Seedfarer">support@azentix.net</a>'
        s = [
            ("contact", "Напишіть нам", f"<p>Пишіть на {mail}. Ми читаємо кожен лист і зазвичай відповідаємо протягом двох робочих днів. Дуже допоможе, якщо вкажете модель iPhone, версію iOS, версію гри й що робили перед проблемою.</p>"),
            ("start", "Початок гри", "<p>Торкнись «Посіви», обери пшеницю й торкайся грядок, щоб посіяти. Коли пшениця дозріє, торкнись грядки, щоб зібрати. Підказки вгорі екрана показують наступний крок. Нове будуй кнопкою з молотком.</p><h3>Чому не можу щось збудувати?</h3><p>Кожна будівля потребує певного рівня, монет, а іноді й матеріалів. Меню будівництва показує, чого бракує.</p>"),
            ("time", "Час і прогрес", "<p>Посіви, тварини й майстерні працюють, навіть коли гра закрита. Ферма зберігається на пристрої автоматично.</p><h3>Чи можна перенести ферму на інший телефон?</h3><p>Поки що ні: ферма живе на цьому пристрої. Відновлення резервної копії на новому iPhone перенесе й ферму.</p><h3>Як почати заново?</h3><p>Відкрий налаштування й обери «Почати спочатку». Скасувати це неможливо.</p>"),
            ("gems", "Самоцвіти й покупки", "<p>Самоцвіти пришвидшують посіви й виробництво та відкривають нові землі. Їх також можна заробити грою. Набори самоцвітів продаються в крамниці (торкнись 💎 угорі), але гра цього не вимагає. Немає реклами й підписок.</p><h3>Я заплатив, а самоцвіти не надійшли</h3><p>Перезапусти гру: незавершена покупка завершиться під час наступного запуску. У крамниці кнопка «Відновити покупки» повторно застосовує покупки вашого Apple ID. Якщо самоцвітів досі немає, напишіть нам із номером замовлення з листа-квитанції Apple.</p><h3>Як повернути гроші?</h3><p>Повернення оформлює Apple: відкрийте <a href=\"https://reportaproblem.apple.com\">reportaproblem.apple.com</a>, увійдіть і оберіть покупку.</p>"),
            ("language", "Мова", "<p>Гра українською та англійською. Змінити мову можна в налаштуваннях.</p>"),
            ("privacy", "Приватність", '<p>Гра не збирає персональних даних. Деталі — у <a href="/seedfarer/uk/privacy/">політиці приватності</a>.</p>'),
        ]
        h1, intro = "Підтримка", "Допомога з грою Seedfarer: Затишна ферма."
    other = f'{t["other"]}: <a href="{t["other_href"]}/support/">{t["other_sup"]}</a>'
    body = doc(lang, t["support"], None, h1, intro, other, s)
    desc = "Help with Seedfarer: purchases, progress and how to play." if lang == "en" else "Допомога з Seedfarer: покупки, прогрес і правила гри."
    return page(lang, "support", f"{h1} — {t['name']}", desc, body)


for lang in ("en", "uk"):
    d = ROOT if lang == "en" else ROOT / "uk"
    for sub, fn in (("", overview), ("privacy", privacy), ("support", support)):
        out = d / sub / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(fn(lang))
print("ok")
