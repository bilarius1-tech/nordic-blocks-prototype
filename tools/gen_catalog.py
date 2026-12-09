import html, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def esc(s): return html.escape(s)

# --- Реестр сущностей: id -> (название, ключ). Страница entities.html строится из ENTITIES ниже.
ENT_NAMES = {"text":"Текст","image":"Изображение","button":"Кнопка / ссылка","container":"Контейнер / карточка","icon":"Иконка",
 "badge":"Метка","divider":"Разделитель","list":"Список","video":"Видео","form":"Форма","embed":"Встраиваемый элемент"}
ENTS = {}
def ents(family, comp, ids, layout):
    ENTS[(family, comp)] = (ids, layout)

# ---- Таблица «из каких сущностей собран блок» (одно место правды для карточек и страницы сущностей) ----
ents("header","simple",["image","text","button","icon"],"одна строка: логотип слева, меню и кнопка справа")
ents("header","centered",["image","text","button","icon"],"колонка по центру: логотип, под ним меню и кнопка")
ents("header","with-topbar",["image","text","button","icon","divider"],"две строки: верхняя полоса контактов и основная строка")
ents("hero","image-right",["text","button","image","container"],"2 колонки 1,05 : 1, по центру по вертикали")
ents("hero","image-left",["text","button","image","container"],"2 колонки 1,05 : 1, порядок колонок обратный")
ents("hero","background",["text","button","container"],"1 колонка до 640 px, выравнивание влево; фото — фон секции")
ents("about","text-image",["text","image","button","container"],"2 колонки 1 : 1; цифры — группа в строку")
ents("about","timeline",["text","divider"],"строки: колонка года 120 px + колонка текста")
ents("about","impact-numbers",["text","divider","container"],"ряд из 4 цифр, ниже текст в 2 колонки")
ents("features","card-row",["text","container","image","button"],"сетка 3 колонки, gap 24")
ents("features","icon-list",["text","list","icon"],"сетка 2 колонки, gap 32 × 48")
ents("features","alternating",["text","image","button"],"строки по 2 колонки, чередование сторон")
ents("help","donate-amounts",["text","container","button","badge"],"2 колонки 1 : 1; справа карточка с суммой")
ents("help","ways",["text","container","icon","button"],"сетка 3 колонки")
ents("help","requisites",["text","list","container","button","divider"],"2 колонки 1,6 : 1; слева таблица, справа QR")
ents("team","cards-grid",["text","image","container"],"сетка 4 колонки, gap 24")
ents("team","featured-lead",["text","image","list"],"2 колонки 1 : 1,2; под ними сетка 2 × 2")
ents("news","cards",["text","image","badge","container","button"],"сетка 3 колонки")
ents("news","list",["text","badge","divider","button"],"строки: дата 140 px, заголовок, метка")
ents("news","events",["text","badge","icon","container","button"],"столбец карточек: дата, описание, кнопка")
ents("documents","file-list",["text","icon","button","divider"],"столбец строк: иконка, название, кнопка")
ents("documents","category-cards",["text","container","list","icon"],"сетка 3 колонки")
ents("gallery","grid",["text","image"],"сетка 3 колонки, квадратные превью")
ents("gallery","mosaic",["text","image","button"],"сетка 4 колонки, ячейки разного размера")
ents("gallery","slider",["text","image","button"],"горизонтальная лента, прокрутка со «прилипанием»")
ents("testimonials","cards",["text","container","image","icon"],"сетка 3 колонки")
ents("testimonials","single-quote",["text","image"],"1 колонка по центру, max 780")
ents("testimonials","video",["video","text","image","button"],"2 колонки 1,2 : 1")
ents("faq","accordion",["text","list","button"],"2 колонки 1 : 2")
ents("faq","two-columns",["text","list","button"],"2 колонки 1 : 1")
ents("cta","banner",["text","button"],"1 колонка по центру, max 720")
ents("cta","contacts-form",["text","list","icon","form","container"],"2 колонки 1 : 1")
ents("cta","inline-form",["text","form"],"2 колонки 1 : 1,1; форма в строку")
ents("footer","columns",["image","text","list","divider","icon"],"4 колонки 1,5 : 1 : 1 : 1,3; снизу строка юр. информации")
ents("footer","minimal",["image","text","list"],"одна строка: логотип, ссылки, подпись")

def ent_chips(family, comp):
    ids = ENTS.get((family, comp), ([], ""))[0]
    return " ".join(f'<a class="chip" href="entities.html#e-{i}">{ENT_NAMES[i]}</a>' for i in ids) + ' <span class="chip soon">+ фон секции</span>'

def spec(family, comp, fields, changes, mobile, data):
    f="".join(f"<li><code>{k}</code> — {v}</li>" for k,v in fields)
    return f'''<div class="spec"><dl>
<dt>Семейство</dt><dd><code>{family}</code></dd>
<dt>Вид (ключ композиции)</dt><dd><code>data.composition = "{comp}"</code></dd>
<dt>Поля содержимого</dt><dd><ul style="margin:0;padding-left:18px">{f}</ul></dd>
<dt>Собран из сущностей</dt><dd>{ent_chips(family, comp)}</dd>
<dt>Компоновка</dt><dd>{esc(ENTS.get((family, comp), ([], "—"))[1])}</dd>
</dl><dl>
<dt>Меняется при смене вида</dt><dd>{changes}</dd>
<dt>На телефоне</dt><dd>{mobile}</dd>
<dt>Фон</dt><dd>общий для всех блоков: <code>bg.type</code> = color / photo / photo-dark / gradient / transparent (переключатель справа вверху).</dd>
<dt>Пример данных</dt><dd><details><summary>JSON</summary><pre>{esc(json.dumps(data,ensure_ascii=False,indent=2))}</pre></details></dd>
</dl></div>'''

def variant(vid, family_title, family, comp, title, spec_html, block):
    return f'''
<article class="variant" id="{vid}" data-family="{family}" data-composition="{comp}">
  <header><h3>{title}</h3><code>{family} / {comp}</code></header>
  {spec_html}
  <div class="stage">
    <figure class="device desktop"><figcaption>Компьютер · контейнер шире 640 px</figcaption><div class="frame">{block}</div></figure>
    <figure class="device phone"><figcaption>Телефон · 390 px</figcaption><div class="frame"></div></figure>
  </div>
</article>'''

def blk(family, comp, bg, photo, inner):
    return f'''<section class="blk blk-{family}" data-type="{family}" data-composition="{comp}" data-bg="{bg}">
<div class="blk__bg" style="background-image:url(assets/ph-{photo}.svg)"></div>
<div class="blk__inner">{inner}</div>
</section>'''

def icon(n): return f'<svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-{n}"/></svg>'
def img(n, alt): return f'<img class="ph" src="assets/ph-{n}.svg" alt="{alt}">'

# ---------------- HERO ----------------
hero_text = '''<div class="hero__text">
<p class="eyebrow">Региональная АНО «Опора рядом»</p>
<h1>Помогаем семьям пройти трудный период вместе</h1>
<p class="lead" style="margin-top:18px">Бесплатные консультации, продукты и вещи, помощь с учёбой детей. Всё это работает благодаря частным пожертвованиям и волонтёрам.</p>
<div class="btns"><a class="btn btn--primary" href="#">Помочь сейчас</a><a class="btn btn--ghost" href="#">Нужна помощь</a></div>
<div class="hero__stats"><div><b>1 240</b><span>семей получили помощь</span></div><div><b>86</b><span>волонтёров</span></div></div>
</div>'''
def hero_block(comp,bg,photo):
    return blk("hero",comp,bg,photo, f'<div class="hero__grid">{hero_text}<div class="hero__media">{img(photo,"Фото-заглушка: волонтёры и семья")}</div></div>')

hero_fields=[("eyebrow","короткая надпись над заголовком (необязательно)"),("title","заголовок"),("text","подзаголовок"),
 ("primaryButton {label, href}","главная кнопка"),("secondaryButton {label, href}","вторая кнопка (необязательно)"),
 ("stats[] {value, label}","до 3 цифр (необязательно)"),("image {src, alt}","фото; при <code>background</code> уходит в фон секции")]
def hero_data(comp, bgtype):
    return {"type":"hero","data":{"composition":comp,"eyebrow":"Региональная АНО «Опора рядом»","title":"Помогаем семьям пройти трудный период вместе","text":"Бесплатные консультации, продукты и вещи…","primaryButton":{"label":"Помочь сейчас","href":"#help"},"secondaryButton":{"label":"Нужна помощь","href":"#contacts"},"stats":[{"value":"1 240","label":"семей получили помощь"}],"image":{"src":"assets/ph-1.svg","alt":"…"}},
            "section":{"bg":{"type":bgtype,"image":"assets/ph-1.svg","overlay":0.6},"scheme":"auto","padding":"m"}}

hero_vs = [
 variant("hero-image-right","Hero","hero","image-right","Hero · фото справа",
  spec("hero","image-right",hero_fields,"базовый вид: текст слева, фото справа.","одна колонка: текст, ниже фото; кнопки на всю ширину.",hero_data("image-right","color")),
  hero_block("image-right","color",1)),
 variant("hero-image-left","Hero","hero","image-left","Hero · фото слева",
  spec("hero","image-left",hero_fields,"только порядок колонок: фото слева, текст справа. Поля те же, ничего не удаляется.","порядок как у image-right: текст сверху, фото снизу (на телефоне фото не уходит вверх).",hero_data("image-left","gradient")),
  hero_block("image-left","gradient",2)),
 variant("hero-background","Hero","hero","background","Hero · фото фоном",
  spec("hero","background",hero_fields,"поле <code>image</code> перестаёт рисоваться отдельной картинкой и становится <code>bg.image</code> секции; рекомендуется <code>bg.type = photo-dark</code>. Текст в одну колонку слева, минимальная высота 480 px.","одна колонка, высота ≥ 420 px, текст поверх затемнённого фото.",hero_data("background","photo-dark")),
  blk("hero","background","photo-dark",3, f'<div class="hero__grid">{hero_text}<div class="hero__media">{img(3,"")}</div></div>')),
]

# ---------------- FEATURES ----------------
items=[("heart","Помощь семьям","Продуктовые наборы, вещи и срочная поддержка для семей с детьми.",1),
       ("book","Занятия для детей","Бесплатные кружки и помощь с уроками для школьников.",2),
       ("users","Школа волонтёров","Обучаем новых помощников: от первой встречи до самостоятельной работы.",3)]
items6=items+[("home","Временное жильё","Помогаем найти безопасное место на первые недели.",1),
       ("sun","Летние смены","Выездные смены для детей в течение лета.",2),
       ("leaf","Эко-акции","Субботники и сбор вторсырья вместе с жителями района.",3)]
feat_fields=[("title","заголовок секции"),("intro","короткое вступление (необязательно)"),
 ("items[] {title, text}","3–6 карточек"),("items[].icon","ключ иконки (для <code>icon-list</code>)"),("items[].image {src, alt}","фото (для <code>card-row</code> и <code>alternating</code>)"),("items[].link {label, href}","ссылка «Подробнее» (необязательно)")]
def feat_data(comp):
    it={"title":"Помощь семьям","text":"Продуктовые наборы…"}
    if comp=="icon-list": it["icon"]="heart"
    else: it["image"]={"src":"assets/ph-1.svg","alt":"…"}
    return {"type":"features","data":{"composition":comp,"title":"Что мы делаем","intro":"Три направления, которые помогают людям уже сейчас.","items":[it,"…"]},"section":{"bg":{"type":"color"},"scheme":"auto","padding":"m"}}
head='<div class="section-head"><p class="eyebrow">Программы</p><h2>Что мы делаем</h2><p class="lead">Три направления, которые помогают людям уже сейчас.</p></div>'
cards="".join(f'<div class="card">{img(p,"Фото-заглушка")}<h3>{t}</h3><p>{d}</p><a class="more" href="#">Подробнее →</a></div>' for _,t,d,p in items)
lst="".join(f'<li><span class="ico">{icon(i)}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i,t,d,_ in items6)
alt="".join(f'<div class="feat-alt__row"><div class="feat-alt__media">{img(p,"Фото-заглушка")}</div><div><h3>{t}</h3><p>{d}</p><a class="more" href="#">Подробнее →</a></div></div>' for _,t,d,p in items)
feat_vs=[
 variant("features-card-row","","features","card-row","Преимущества и программы · карточки в ряд",
  spec("features","card-row",feat_fields,"карточка = фото + заголовок + текст + ссылка; иконка не показывается.","карточки встают друг под другом, одна колонка.",feat_data("card-row")),
  blk("features","card-row","color",1, head+f'<div class="feat-cards">{cards}</div>')),
 variant("features-icon-list","","features","icon-list","Преимущества и программы · список с иконками",
  spec("features","icon-list",feat_fields,"фото карточек скрыто (остаётся в данных), показывается <code>icon</code>; две колонки, 4–6 пунктов.","одна колонка, иконка слева от текста.",feat_data("icon-list")),
  blk("features","icon-list","photo",2, head+f'<ul class="feat-list">{lst}</ul>')),
 variant("features-alternating","","features","alternating","Преимущества и программы · чередование фото и текста",
  spec("features","alternating",feat_fields,"каждая карточка — строка на всю ширину; фото чередуется слева и справа. Иконка не показывается.","строки друг под другом, фото всегда над текстом.",feat_data("alternating")),
  blk("features","alternating","transparent",3, head+f'<div class="feat-alt">{alt}</div>')),
]

# ---------------- FAQ ----------------
qa=[("Кто может обратиться за помощью?","Любая семья, которая оказалась в трудной ситуации. Справка о доходах не нужна: достаточно оставить заявку, и мы свяжемся с вами в течение двух рабочих дней."),
    ("Помощь действительно бесплатная?","Да. Все консультации, продукты и занятия для детей бесплатны. Мы работаем на пожертвования."),
    ("Как стать волонтёром?","Заполните короткую анкету на странице «Волонтёрам». Мы пригласим вас на встречу и расскажем о задачах."),
    ("Куда уходят пожертвования?","Основная часть идёт на программы помощи. Отчёты мы публикуем раз в квартал в разделе «Документы»."),
    ("Можно ли помочь вещами?","Да, мы принимаем чистую одежду, игрушки и школьные принадлежности. Список и адреса приёма — в разделе «Как помочь»."),
    ("Работаете ли вы в других городах?","Пока только в нашем регионе, но можем подсказать организации в соседних городах.")]
faq_fields=[("title","заголовок"),("intro","вступление (необязательно)"),("items[] {question, answer}","4–10 вопросов"),("note {text, link}","строка «Не нашли ответ?» (необязательно)"),("openFirst","раскрыт ли первый вопрос (только <code>accordion</code>)")]
def faq_data(c):
    d={"composition":c,"title":"Частые вопросы","items":[{"question":qa[0][0],"answer":"…"},"…"],"note":{"text":"Не нашли ответ?","link":{"label":"Напишите нам","href":"#contacts"}}}
    if c=="accordion": d["openFirst"]=True
    return {"type":"faq","data":d,"section":{"bg":{"type":"color"},"scheme":"auto","padding":"m"}}
acc="".join(f'<details{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(qa))
cols="".join(f'<div><h3>{q}</h3><p>{a}</p></div>' for q,a in qa)
note='<p class="faq-note">Не нашли ответ? <a href="#">Напишите нам</a></p>'
faq_vs=[
 variant("faq-accordion","","faq","accordion","FAQ · аккордеон",
  spec("faq","accordion",faq_fields,"заголовок слева, вопросы справа; ответ раскрывается по клику (<code>&lt;details&gt;</code>, без скриптов).","заголовок сверху, вопросы под ним на всю ширину.",faq_data("accordion")),
  blk("faq","accordion","color",1, f'<div class="faq-acc"><div><p class="eyebrow">Вопросы и ответы</p><h2>Частые вопросы</h2><p class="lead" style="margin-top:14px">Коротко о том, как мы работаем.</p>{note}</div><div>{acc}</div></div>')),
 variant("faq-two-columns","","faq","two-columns","FAQ · две колонки вопрос-ответ",
  spec("faq","two-columns",faq_fields,"все ответы видны сразу, без раскрытия; два столбца. Поле <code>openFirst</code> не используется, но хранится.","одна колонка, вопросы подряд.",faq_data("two-columns")),
  blk("faq","two-columns","gradient",2, f'<div class="section-head"><p class="eyebrow">Вопросы и ответы</p><h2>Частые вопросы</h2></div><div class="faq-cols">{cols}</div>{note}')),
]

# ---------------- CTA ----------------
cta_fields_banner=[("title","призыв"),("text","пояснение"),("primaryButton {label, href}","главная кнопка"),("secondaryButton {label, href}","вторая кнопка (необязательно)")]
cta_fields_form=[("title, text","заголовок и вступление"),("contacts[] {label, value, href}","телефон, email, адрес"),("form.fields[] {name, label, type, required}","поля формы"),("form.submitLabel","текст кнопки"),("form.consent","текст согласия на обработку данных"),("form.action","куда отправляется (в каталоге не работает)")]
cta_fields_inline=[("title, text","заголовок и пояснение"),("form.placeholder","подсказка в поле"),("form.submitLabel","текст кнопки"),("form.note","мелкий текст под полем")]
def cta_data(c, extra):
    return {"type":"cta","data":dict({"composition":c},**extra),"section":{"bg":{"type":"color"},"scheme":"auto","padding":"m"}}
fields_html='''<label>Ваше имя<input type="text" placeholder="Анна"></label>
<label>Телефон или email<input type="text" placeholder="+7 000 000-00-00"></label>
<label>Сообщение<textarea placeholder="Расскажите, чем мы можем помочь"></textarea></label>
<label class="consent"><input type="checkbox"> Согласен(на) на обработку персональных данных</label>
<button class="btn btn--primary" type="submit">Отправить заявку</button>'''
cta_vs=[
 variant("cta-banner","","cta","banner","Контакты и призыв · баннер",
  spec("cta","banner",cta_fields_banner,"по центру: заголовок, текст и 1–2 кнопки, формы нет. Подходит между разделами и перед подвалом.","та же центровка, кнопки на всю ширину друг под другом.",cta_data("banner",{"title":"Каждый рубль — это чей-то обед","text":"…","primaryButton":{"label":"Сделать пожертвование","href":"#donate"},"secondaryButton":{"label":"Стать волонтёром","href":"#volunteer"}})),
  blk("cta","banner","photo-dark",2,'<div class="cta-banner"><h2>Каждый рубль — это чей-то обед</h2><p class="lead">Регулярные небольшие пожертвования помогают нам планировать помощь на месяцы вперёд.</p><div class="btns"><a class="btn btn--primary" href="#">Сделать пожертвование</a><a class="btn btn--ghost" href="#">Стать волонтёром</a></div></div>')),
 variant("cta-contacts-form","","cta","contacts-form","Контакты и призыв · контакты и форма",
  spec("cta","contacts-form",cta_fields_form,"слева заголовок и контакты, справа карточка с формой.","контакты сверху, форма под ними на всю ширину.",cta_data("contacts-form",{"title":"Свяжитесь с нами","contacts":[{"label":"Телефон","value":"+7 (000) 000-00-00","href":"tel:+70000000000"}],"form":{"fields":[{"name":"name","label":"Ваше имя","type":"text","required":True}],"submitLabel":"Отправить заявку","consent":"Согласен(на) на обработку персональных данных"}})),
  blk("cta","contacts-form","color",1,f'''<div class="cta-split"><div><p class="eyebrow">Контакты</p><h2>Свяжитесь с нами</h2><p class="lead" style="margin-top:14px">Оставьте заявку, и мы ответим в течение двух рабочих дней.</p>
<ul class="contact-list"><li><small>Телефон</small>+7 (000) 000-00-00</li><li><small>Email</small>hello@example.org</li><li><small>Адрес</small>г. Пример, ул. Образцовая, 1</li></ul></div>
<form class="form card">{fields_html}</form></div>''')),
 variant("cta-inline-form","","cta","inline-form","Контакты и призыв · короткая форма в строку",
  spec("cta","inline-form",cta_fields_inline,"остаётся одно поле и кнопка в строку: подписка на новости или быстрый звонок.","поле и кнопка друг под другом.",cta_data("inline-form",{"title":"Новости раз в месяц","text":"…","form":{"placeholder":"Ваш email","submitLabel":"Подписаться","note":"Без спама. Отписаться можно в любой момент."}})),
  blk("cta","inline-form","gradient",3,'''<div class="cta-inline"><div><h2>Новости раз в месяц</h2><p class="lead" style="margin-top:12px">Рассказываем, куда пошли пожертвования и что планируем.</p></div>
<div><form class="inline-form"><input type="email" placeholder="Ваш email"><button class="btn btn--primary" type="submit">Подписаться</button></form><small>Без спама. Отписаться можно в любой момент.</small></div></div>''')),
]

def family(fid,title,sub,vs):
    keys="".join(f'<a class="chip" href="#{re}">{c}</a>' for re,c in [(v.split('id="')[1].split('"')[0], v.split('data-composition="')[1].split('"')[0]) for v in vs])
    return f'''
<section class="family" id="{fid}"><div class="wrap">
<header><h2>{title}</h2><p>{sub}</p><span class="chips key">{keys}</span></header>
{"".join(vs)}
</div></section>'''

fams = family("hero","1. Hero","Первый экран. 3 вида, поля общие.",hero_vs)+family("features","2. Преимущества и программы","Семейство <code>features</code>: «программы», «направления», «чем мы полезны» — один блок с разным содержимым.",feat_vs)+family("faq","3. FAQ","Вопросы и ответы. 2 вида.",faq_vs)+family("cta","4. Контакты и призыв","Семейство <code>cta</code>: баннер, контакты с формой, короткая форма. 3 вида.",cta_vs)


# =====================================================================
# Часть 2: новые семейства
# =====================================================================
def mk(fam, comp, title, fields, changes, mobile, data, bg, photo, inner, pad="m"):
    d = {"type": fam, "data": dict({"composition": comp}, **data), "section": {"bg": {"type": bg}, "scheme": "auto", "padding": pad}}
    return variant(f"{fam}-{comp}", "", fam, comp, title, spec(fam, comp, fields, changes, mobile, d), blk(fam, comp, bg, photo, inner))

def sym(n): return f'<svg class="sym" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-{n}"/></svg>'
LOGO = '<a class="logo" href="#"><span class="logo__mark"></span>Опора рядом</a>'
NAV = '<nav class="nav"><a href="#">О нас</a><a href="#">Программы</a><a href="#">Новости</a><a href="#">Документы</a><a href="#">Контакты</a></nav>'
BURGER = f'<button class="burger" type="button" aria-label="Меню">{sym("menu")}</button>'
DONATE_BTN = '<a class="btn btn--primary" href="#">Помочь</a>'
menu_data = [{"label":"О нас","href":"#about"},{"label":"Программы","href":"#programs"},"…"]

# ---------------- HEADER ----------------
hdr_fields=[("logo {text, image, href}","логотип: картинка и/или название"),("menu[] {label, href}","3–6 пунктов; подменю нет"),("button {label, href}","кнопка «Помочь» (необязательно)"),("topbar {phone, email, links[]}","верхняя полоса (только <code>with-topbar</code>)"),("sticky","закреплять при прокрутке (настройка секции, не вида)")]
header_vs=[
 mk("header","simple","Шапка · логотип слева, меню справа",hdr_fields,"базовый вид: логотип, меню и кнопка в одну строку.","меню скрыто за кнопкой-«бургером», кнопка «Помочь» уходит в меню.",{"logo":{"text":"Опора рядом","href":"/"},"menu":menu_data,"button":{"label":"Помочь","href":"#help"}},"color",1,
    f'<div class="hdr">{LOGO}{NAV}{DONATE_BTN}{BURGER}</div>',"s"),
 mk("header","centered","Шапка · по центру",hdr_fields,"логотип по центру, меню и кнопка в строке под ним.","логотип слева и «бургер» справа, как у <code>simple</code>.",{"logo":{"text":"Опора рядом","href":"/"},"menu":menu_data,"button":{"label":"Помочь","href":"#help"}},"photo",2,
    f'<div class="hdr hdr--centered">{LOGO}<div class="hdr__row">{NAV}{DONATE_BTN}</div>{BURGER}</div>',"s"),
 mk("header","with-topbar","Шапка · с полосой контактов",hdr_fields,"добавляется верхняя полоса: телефон, email, ссылки на соцсети; основная строка как у <code>simple</code>.","верхняя полоса оставляет только телефон; меню за «бургером».",{"logo":{"text":"Опора рядом"},"menu":menu_data,"topbar":{"phone":"+7 (000) 000-00-00","email":"hello@example.org","links":[{"label":"Телеграм","href":"#"}]},"button":{"label":"Помочь","href":"#help"}},"gradient",3,
    f'<div class="topbar"><span>{sym("phone")}+7 (000) 000-00-00</span><span class="hide-m">{sym("mail")}hello@example.org</span><span class="sp hide-m"><a class="link" href="#">Телеграм</a></span><span class="hide-m"><a class="link" href="#">ВКонтакте</a></span></div><div class="hdr">{LOGO}{NAV}{DONATE_BTN}{BURGER}</div>',"s"),
]

# ---------------- ABOUT ----------------
about_fields=[("eyebrow, title, text","надпись, заголовок и основной текст"),("image {src, alt}","фото (<code>text-image</code>)"),("facts[] {value, label}","2–4 цифры (<code>text-image</code>, <code>impact-numbers</code>)"),("milestones[] {year, title, text}","вехи (<code>timeline</code>)"),("button {label, href}","ссылка «Читать подробнее» (необязательно)")]
about_text='<p class="eyebrow">О нас</p><h2>Мы работаем с 2014 года и остаёмся рядом с семьями</h2><p class="lead" style="margin-top:16px">«Опора рядом» — вымышленная региональная организация. Наша миссия: чтобы никто не оставался один в трудный момент.</p>'
about_vs=[
 mk("about","text-image","О нас · текст и фото",about_fields,"базовый вид: текст и цифры слева, фото справа.","одна колонка: фото сверху, затем текст, цифры в строку с переносом.",{"title":"Мы работаем с 2014 года…","text":"…","image":{"src":"assets/ph-2.svg","alt":"…"},"facts":[{"value":"10","label":"лет работы"}],"button":{"label":"Читать подробнее","href":"/about"}},"color",2,
   f'<div class="about-ti"><div>{about_text}<div class="facts"><div><b>10</b><span>лет работы</span></div><div><b>1 240</b><span>семей</span></div><div><b>86</b><span>волонтёров</span></div></div><div class="btns"><a class="btn btn--ghost" href="#">Читать подробнее</a></div></div><div>{img(2,"Фото-заглушка: команда")}</div></div>'),
 mk("about","timeline","О нас · история по годам",about_fields,"фото скрыто; вехи идут строками, год слева. Цифры не используются.","год над текстом, одна колонка.",{"title":"Наш путь","milestones":[{"year":"2014","title":"Первая акция","text":"…"}]},"photo",1,
   '<div class="section-head"><p class="eyebrow">О нас</p><h2>Наш путь</h2></div><div class="timeline"><div class="timeline__row"><div class="timeline__year">2014</div><div><h3>Первая акция</h3><p>Пятеро друзей собрали школьные наборы для 40 детей района.</p></div></div><div class="timeline__row"><div class="timeline__year">2018</div><div><h3>Официальная регистрация</h3><p>Мы стали автономной некоммерческой организацией и открыли первый пункт помощи.</p></div></div><div class="timeline__row"><div class="timeline__year">2022</div><div><h3>Школа волонтёров</h3><p>Запустили обучение: сегодня у нас 86 активных помощников.</p></div></div><div class="timeline__row"><div class="timeline__year">2026</div><div><h3>Помощь в трёх районах</h3><p>Расширили программы и начали публиковать квартальные отчёты.</p></div></div></div>'),
 mk("about","impact-numbers","О нас · цифры и текст",about_fields,"крупные цифры в ряд сверху, текст — в две колонки ниже. Фото и вехи скрыты.","цифры 2 × 2, текст в одну колонку.",{"title":"Результаты за 2025 год","facts":[{"value":"1 240","label":"семей получили помощь"}],"text":"…"},"gradient",1,
   '<div class="section-head"><p class="eyebrow">О нас</p><h2>Результаты за 2025 год</h2></div><div class="numbers"><div><b>1 240</b><span>семей получили помощь</span></div><div><b>86</b><span>активных волонтёров</span></div><div><b>312</b><span>занятий для детей</span></div><div><b>4</b><span>района региона</span></div></div><div class="about-cols"><p>Мы строим помощь вокруг того, что нужно людям сейчас: продукты, документы, учёба детей. Каждый квартал мы публикуем отчёт о расходах.</p><p>Половина наших сотрудников — бывшие получатели помощи. Это помогает нам не терять связь с реальными потребностями семей.</p></div>'),
]

# ---------------- HELP ----------------
help_fields=[("title, text","заголовок и пояснение"),("amounts[] {value, label}","суммы-подсказки (<code>donate-amounts</code>)"),("modes[]","«Разово / Ежемесячно» (<code>donate-amounts</code>)"),("ways[] {icon, title, text, link}","способы помочь (<code>ways</code>)"),("requisites[] {label, value}","реквизиты для платёжного поручения (<code>requisites</code>)"),("qr {image, note}","QR для оплаты (<code>requisites</code>)"),("payment {provider, href}","куда ведёт кнопка оплаты (в каталоге не работает)")]
help_vs=[
 mk("help","donate-amounts","Как помочь · пожертвование на сайте",help_fields,"слева текст, справа карточка выбора суммы. Способы и реквизиты скрыты.","текст сверху, карточка суммы под ним на всю ширину; суммы в три кнопки.",{"title":"Помогите регулярно","amounts":[{"value":500},{"value":1000},{"value":3000}],"modes":["Разово","Ежемесячно"],"payment":{"provider":"form","href":"#donate"}},"color",1,
   '''<div class="help-split"><div><p class="eyebrow">Как помочь</p><h2>Помогите регулярно</h2><p class="lead" style="margin-top:16px">Ежемесячное пожертвование позволяет нам планировать помощь вперёд. Любую подписку можно отменить в один клик.</p></div>
<div class="donate card"><div class="segctl"><span>Разово</span><span class="on">Ежемесячно</span></div><div class="amounts"><span>500 ₽</span><span class="on">1 000 ₽</span><span>3 000 ₽</span></div><div class="amounts" style="grid-template-columns:1fr"><span>Другая сумма</span></div><a class="btn btn--primary" href="#">Помочь на 1 000 ₽ в месяц</a><small>Оплата банковской картой. Чек придёт на email.</small></div></div>'''),
 mk("help","ways","Как помочь · способы помочь",help_fields,"три карточки: деньгами, вещами, временем. Суммы и реквизиты скрыты.","карточки друг под другом.",{"title":"Чем вы можете помочь","ways":[{"icon":"heart","title":"Деньгами","text":"…","link":{"label":"Пожертвовать","href":"#donate"}}]},"photo",3,
   '<div class="section-head"><p class="eyebrow">Как помочь</p><h2>Чем вы можете помочь</h2></div><div class="ways"><div class="card"><span class="ico">'+icon("heart")+'</span><h3>Деньгами</h3><p>Разовый или регулярный взнос на продукты, учёбу и срочную помощь.</p><a class="btn btn--primary" href="#">Пожертвовать</a></div><div class="card"><span class="ico">'+icon("home")+'</span><h3>Вещами</h3><p>Принимаем чистую одежду, игрушки и школьные принадлежности.</p><a class="btn btn--ghost" href="#">Куда принести</a></div><div class="card"><span class="ico">'+icon("users")+'</span><h3>Временем</h3><p>Станьте волонтёром: от одного вечера в месяц.</p><a class="btn btn--ghost" href="#">Стать волонтёром</a></div></div>'),
 mk("help","requisites","Как помочь · реквизиты",help_fields,"таблица реквизитов слева, QR для оплаты справа. Суммы и способы скрыты.","таблица в одну колонку (название над значением), QR под ней.",{"title":"Реквизиты для пожертвований","requisites":[{"label":"Получатель","value":"АНО «Опора рядом»"},{"label":"ИНН","value":"0000000000"}],"qr":{"image":"assets/qr.svg","note":"Оплата по QR"}},"color",1,
   '''<div class="section-head"><p class="eyebrow">Как помочь</p><h2>Реквизиты для пожертвований</h2><p class="lead">Данные вымышленные. Назначение платежа: «Пожертвование на уставную деятельность».</p></div>
<div class="req"><dl><dt>Получатель</dt><dd>АНО «Опора рядом»</dd><dt>ИНН / КПП</dt><dd>0000000000 / 000000000</dd><dt>ОГРН</dt><dd>0000000000000</dd><dt>Расчётный счёт</dt><dd>00000 000 0 0000 0000000</dd><dt>Банк</dt><dd>Банк «Пример»</dd><dt>БИК</dt><dd>000000000</dd><dt>Корр. счёт</dt><dd>00000 000 0 0000 0000000</dd></dl>
<div class="req__qr card"><div class="qr" role="img" aria-label="QR-заглушка"></div><b>Оплата по QR</b><small>Наведите камеру банковского приложения</small><a class="btn btn--ghost" href="#">'''+sym("copy")+'''&nbsp;Скопировать реквизиты</a></div></div>'''),
]

# ---------------- TEAM ----------------
team_fields=[("title, intro","заголовок и вступление"),("people[] {name, role, text, photo}","4–8 человек"),("lead {name, role, quote, photo}","руководитель (<code>featured-lead</code>)")]
people=[("Анна Ветрова","Руководитель",1),("Игорь Сомов","Координатор программ",2),("Мария Лесная","Психолог",3),("Павел Рощин","Куратор волонтёров",4)]
cards_t="".join(f'<div class="person"><img class="avatar" src="assets/avatar-{k}.svg" alt="{n}"><h3>{n}</h3><p>{r}</p></div>' for n,r,k in people)
rows_t="".join(f'<div class="person"><img class="avatar avatar--round" src="assets/avatar-{k}.svg" alt="{n}"><div><h3>{n}</h3><p>{r}</p></div></div>' for n,r,k in people[1:]+[("Елена Озёрная","Бухгалтер",1)])
team_vs=[
 mk("team","cards-grid","Команда · карточки с фото",team_fields,"базовый вид: сетка квадратных фото с подписью.","две колонки, фото уменьшаются.",{"title":"Наша команда","people":[{"name":"Анна Ветрова","role":"Руководитель","photo":"assets/avatar-1.svg"}]},"color",1,
   f'<div class="section-head"><p class="eyebrow">Команда</p><h2>Наша команда</h2><p class="lead">Люди, которые каждый день занимаются помощью.</p></div><div class="team-grid">{cards_t}</div>'),
 mk("team","featured-lead","Команда · руководитель и список",team_fields,"руководитель выделен крупным фото и цитатой; остальные — строками с круглыми фото. Поле <code>people</code> то же.","фото руководителя сверху, цитата, затем строки по одной.",{"lead":{"name":"Анна Ветрова","role":"Руководитель","quote":"…","photo":"assets/avatar-1.svg"},"people":[{"name":"Игорь Сомов","role":"Координатор программ"}]},"photo",2,
   f'<div class="team-lead"><img class="avatar" src="assets/avatar-1.svg" alt="Анна Ветрова"><div><p class="eyebrow">Команда</p><blockquote>«Мы не решаем проблемы за людей. Мы помогаем им встать на ноги и идти дальше самим.»</blockquote><b>Анна Ветрова</b><p style="color:var(--mut)">Руководитель</p></div></div><div class="team-rows">{rows_t}</div>'),
]

# ---------------- NEWS ----------------
news_fields=[("title, intro","заголовок секции"),("items[] {title, text, date, category, image, href}","3–6 записей"),("items[].place, items[].time","место и время (<code>events</code>)"),("items[].cta","кнопка записи (<code>events</code>)"),("allLink {label, href}","ссылка «Все новости» (необязательно)")]
def news_ph(n): return img(n,"Фото-заглушка")
news_items=[("Сбор школьных наборов закончен","Собрано 120 комплектов для первоклассников. Спасибо всем!","5 декабря","Итоги",1),("Открыт набор волонтёров","Приглашаем на обучение: три вечера, бесплатно.","28 ноября","Волонтёрам",2),("Квартальный отчёт опубликован","Рассказываем, на что потрачены пожертвования.","15 ноября","Отчёты",3)]
nc="".join(f'<div class="card">{news_ph(p)}<div class="card__body"><span class="badge">{c}</span><h3>{t}</h3><p>{x}</p><time class="link" style="font-size:13px;color:var(--mut)">{d}</time></div></div>' for t,x,d,c,p in news_items)
nl="".join(f'<article><time>{d}</time><div><h3>{t}</h3><p>{x}</p></div><span class="badge">{c}</span></article>' for t,x,d,c,p in news_items)
ev=[("14","дек","Мастер-класс для родителей","19:00","Библиотека, ул. Образцовая, 1"),("21","дек","Новогодняя ёлка для семей","12:00","ДК «Пример»"),("11","янв","Сбор вещей и игрушек","10:00","Пункт помощи")]
evh="".join(f'<div class="event card"><div class="event__date"><b>{d}</b><span>{m}</span></div><div><h3>{t}</h3><div class="event__meta"><span>{sym("calendar")}{tm}</span><span>{sym("pin")}{pl}</span></div></div><a class="btn btn--ghost" href="#">Записаться</a></div>' for d,m,t,tm,pl in ev)
news_vs=[
 mk("news","cards","Новости · карточки",news_fields,"базовый вид: три карточки с фото, меткой категории и датой.","карточки друг под другом.",{"title":"Новости","items":[{"title":"Сбор школьных наборов закончен","date":"2026-12-05","category":"Итоги","image":"assets/ph-1.svg","href":"/news/1"}],"allLink":{"label":"Все новости","href":"/news"}},"color",1,
   f'<div class="section-head"><p class="eyebrow">Новости</p><h2>Что у нас нового</h2></div><div class="news-cards">{nc}</div><div class="btns"><a class="btn btn--ghost" href="#">Все новости</a></div>'),
 mk("news","list","Новости · список с датами",news_fields,"фото скрыты; строки: дата, заголовок с анонсом, метка. Компактно, подходит для длинных лент.","дата над заголовком, метка скрыта в строке только если не помещается.",{"title":"Новости","items":[{"title":"…","date":"2026-12-05","category":"Итоги"}]},"transparent",2,
   f'<div class="section-head"><p class="eyebrow">Новости</p><h2>Что у нас нового</h2></div><div class="news-list">{nl}</div><div class="btns"><a class="btn btn--ghost" href="#">Все новости</a></div>'),
 mk("news","events","Новости · события",news_fields,"записи с датой-плашкой, местом, временем и кнопкой записи. Фото скрыты.","плашка даты и текст в строку, кнопка на всю ширину под ними.",{"title":"Ближайшие события","items":[{"title":"Мастер-класс для родителей","date":"2026-12-14","time":"19:00","place":"Библиотека","cta":{"label":"Записаться","href":"#"}}]},"gradient",1,
   f'<div class="section-head"><p class="eyebrow">События</p><h2>Ближайшие события</h2></div><div class="events">{ev and evh}</div>'),
]

# ---------------- DOCUMENTS ----------------
doc_fields=[("title, intro","заголовок секции"),("groups[] {title, icon}","категории (<code>category-cards</code>)"),("items[] {title, meta, file, group}","документы; <code>meta</code> — тип, размер, дата"),("note","пояснение о публикации (необязательно)")]
docs=[("Устав организации","PDF · 1,2 МБ · 2018"),("Свидетельство о регистрации","PDF · 0,4 МБ · 2018"),("Отчёт за 2025 год","PDF · 2,8 МБ · 01.2026"),("Политика обработки персональных данных","PDF · 0,3 МБ · 03.2026")]
dl="".join(f'<div class="doc"><span class="ico">{icon("book")}</span><div><b>{t}</b><small>{m}</small></div><a class="btn btn--ghost" href="#">{sym("download")}&nbsp;Скачать</a></div>' for t,m in docs)
cats=[("Учредительные","book",[("Устав","2018"),("Свидетельство","2018")]),("Отчёты","leaf",[("Отчёт 2025","01.2026"),("Отчёт 2024","01.2025"),("Финансовый отчёт","03.2026")]),("Политики","users",[("Обработка данных","03.2026"),("Пожертвования","01.2026")])]
cc="".join(f'<div class="card"><span class="ico">{icon(ic)}</span><h3>{t}</h3><ul class="plain-list">'+"".join(f'<li>{sym("file")}<a class="link" href="#">{a}</a><small>{b}</small></li>' for a,b in it)+'</ul></div>' for t,ic,it in cats)
documents_vs=[
 mk("documents","file-list","Документы · список файлов",doc_fields,"плоский список: иконка, название, тип и размер, кнопка «Скачать». Категории не нужны.","иконка и название в строку, кнопка на всю ширину под ними.",{"title":"Документы","items":[{"title":"Устав организации","meta":"PDF · 1,2 МБ · 2018","file":"/files/charter.pdf"}]},"color",1,
   f'<div class="section-head"><p class="eyebrow">Документы</p><h2>Открытая информация</h2><p class="lead">Уставные документы и отчёты — в открытом доступе.</p></div><div class="docs">{dl}</div>'),
 mk("documents","category-cards","Документы · карточки по категориям",doc_fields,"документы сгруппированы по <code>groups</code>; у каждой группы карточка со ссылками. Кнопок «Скачать» нет, только ссылки.","карточки друг под другом.",{"title":"Документы","groups":[{"title":"Отчёты","icon":"leaf"}],"items":[{"title":"Отчёт 2025","group":"Отчёты","meta":"01.2026","file":"…"}]},"photo",2,
   f'<div class="section-head"><p class="eyebrow">Документы</p><h2>Открытая информация</h2></div><div class="doc-cats">{cc}</div>'),
]

# ---------------- GALLERY ----------------
gal_fields=[("title, intro","заголовок секции"),("images[] {src, alt, caption}","6–12 фото"),("lightbox","открывать фото крупно по клику"),("allLink {label, href}","ссылка «Все фото» (необязательно)")]
gc=["Субботник во дворе","Сбор школьных наборов","Занятие для детей","Школа волонтёров","Новогодняя ёлка","Выезд в лагерь"]
gg="".join(f'<figure><img src="assets/ph-{(i%3)+1}.svg" alt="{c}"><figcaption>{c}</figcaption></figure>' for i,c in enumerate(gc))
mos=["w2 h2","","","w2","w2","",""]
gm="".join(f'<figure class="{m}"><img src="assets/ph-{(i%3)+1}.svg" alt="{c}"></figure>' for i,(m,c) in enumerate(zip(mos,gc+["Встреча волонтёров"])))
gs="".join(f'<figure><img src="assets/ph-{((i+1)%3)+1}.svg" alt="{c}"><figcaption>{c}</figcaption></figure>' for i,c in enumerate(gc))
gallery_vs=[
 mk("gallery","grid","Галерея · ровная сетка",gal_fields,"квадратные превью одинакового размера, подписи под фото.","две колонки.",{"title":"Фотогалерея","images":[{"src":"assets/ph-1.svg","alt":"…","caption":"Субботник во дворе"}],"lightbox":True},"color",1,
   f'<div class="section-head"><p class="eyebrow">Галерея</p><h2>Жизнь организации в фото</h2></div><div class="gal-grid">{gg}</div>'),
 mk("gallery","mosaic","Галерея · мозаика",gal_fields,"те же <code>images</code>, но ячейки разного размера (первое фото крупное). Подписи скрыты, остаются в <code>alt</code>.","две колонки, крупные ячейки сохраняются.",{"title":"Фотогалерея","images":[{"src":"assets/ph-1.svg","alt":"…","size":"large"}]},"gradient",2,
   f'<div class="section-head"><p class="eyebrow">Галерея</p><h2>Жизнь организации в фото</h2></div><div class="gal-mosaic">{gm}</div><div class="btns gal-more"><a class="btn btn--ghost" href="#">Все фото</a></div>'),
 mk("gallery","slider","Галерея · горизонтальная лента",gal_fields,"фото в одну строку с горизонтальной прокруткой и стрелками.","фото занимают ~80 % ширины, лента листается пальцем, стрелки скрыты.",{"title":"Фотогалерея","images":[{"src":"assets/ph-1.svg","alt":"…","caption":"Субботник во дворе"}]},"transparent",3,
   f'<div class="section-head"><p class="eyebrow">Галерея</p><h2>Жизнь организации в фото</h2></div><div class="gal-slider">{gs}</div><div class="gal-nav"><span class="ico">{icon("heart").replace("#i-heart","#i-arrow")}</span></div>'),
]

# ---------------- TESTIMONIALS ----------------
tst_fields=[("title","заголовок секции (необязательно)"),("items[] {quote, name, role, photo}","отзывы; для <code>single-quote</code> показывается один"),("video {src, poster}","видео-отзыв (<code>video</code>)"),("button {label, href}","«Читать все отзывы» (необязательно)")]
tq=[("Нам помогли в самый трудный месяц. Сейчас дочка ходит на занятия и снова улыбается.","Ольга","мама двоих детей",1),("Пришла на один вечер, осталась на два года. Здесь по-настоящему важно, что ты делаешь.","Дмитрий","волонтёр",2),("Отчёты понятные, деньги видно куда идут. Поэтому жертвую каждый месяц.","Светлана","донор",3)]
tc="".join(f'<div class="card"><div><div class="quote-mark">“</div><p>{q}</p></div><div class="who"><img class="avatar avatar--round" src="assets/avatar-{k}.svg" alt="{n}"><div><b>{n}</b><small>{r}</small></div></div></div>' for q,n,r,k in tq)
testimonials_vs=[
 mk("testimonials","cards","Отзывы · карточки",tst_fields,"три карточки с цитатой, фото и подписью.","карточки друг под другом.",{"title":"Что говорят о нас","items":[{"quote":"…","name":"Ольга","role":"мама двоих детей","photo":"assets/avatar-1.svg"}]},"color",1,
   f'<div class="section-head"><p class="eyebrow">Отзывы</p><h2>Что говорят о нас</h2></div><div class="quotes">{tc}</div>'),
 mk("testimonials","single-quote","Отзывы · одна большая цитата",tst_fields,"показывается только <code>items[0]</code> крупным текстом по центру; остальные в данных остаются.","та же центровка, размер текста меньше.",{"items":[{"quote":"…","name":"Ольга","role":"мама двоих детей","photo":"assets/avatar-1.svg"}]},"photo-dark",3,
   '<div class="quote-one"><div class="quote-mark">“</div><blockquote>Нам помогли в самый трудный месяц. Сейчас дочка ходит на занятия и снова улыбается.</blockquote><div class="who"><img class="avatar avatar--round" src="assets/avatar-1.svg" alt="Ольга"><div><b>Ольга</b><small>мама двоих детей</small></div></div><div class="dots"><i class="on"></i><i></i><i></i></div></div>'),
 mk("testimonials","video","Отзывы · видео и цитата",tst_fields,"слева видеоплеер, справа цитата и подпись. Если <code>video</code> пустое, показывается картинка из <code>items[0].photo</code>.","видео сверху, цитата под ним.",{"video":{"src":"https://example.org/video.mp4","poster":"assets/ph-2.svg"},"items":[{"quote":"…","name":"Дмитрий","role":"волонтёр"}]},"color",2,
   f'<div class="tst-video"><div class="video"><img src="assets/ph-2.svg" alt="Кадр из видео-отзыва"><span class="video__play">{icon("heart").replace("#i-heart","#i-play")}</span></div><div><p class="eyebrow">Отзывы</p><blockquote>«Пришёл на один вечер, остался на два года. Здесь по-настоящему важно, что ты делаешь.»</blockquote><div class="who"><img class="avatar avatar--round" src="assets/avatar-2.svg" alt="Дмитрий"><div><b>Дмитрий</b><small>волонтёр</small></div></div></div></div>'),
]

# ---------------- FOOTER ----------------
ftr_fields=[("logo, text","логотип и короткое описание"),("columns[] {title, links[]}","колонки ссылок (<code>columns</code>)"),("contacts {phone, email, address}","контакты (<code>columns</code>)"),("links[] {label, href}","ссылки в строку (<code>minimal</code>)"),("legal {name, inn, ogrn, policyHref}","юридическая строка; политика обработки данных обязательна"),("copyright","текст внизу")]
footer_vs=[
 mk("footer","columns","Подвал · колонки",ftr_fields,"логотип с описанием, две колонки ссылок, контакты; под ними строка с юридической информацией.","колонки друг под другом, юридическая строка переносится.",{"logo":{"text":"Опора рядом"},"text":"…","columns":[{"title":"Разделы","links":[{"label":"О нас","href":"#about"}]}],"contacts":{"phone":"+7 (000) 000-00-00","email":"hello@example.org","address":"…"},"legal":{"name":"АНО «Опора рядом»","inn":"0000000000","ogrn":"0000000000000","policyHref":"/privacy"}},"gradient",1,
   f'''<div class="ftr"><div>{LOGO}<p>Региональная АНО помощи семьям. Вымышленная организация для демонстрации.</p></div>
<div><h3>Разделы</h3><ul class="plain-list"><li><a href="#">О нас</a></li><li><a href="#">Программы</a></li><li><a href="#">Новости</a></li><li><a href="#">Документы</a></li></ul></div>
<div><h3>Помочь</h3><ul class="plain-list"><li><a href="#">Пожертвовать</a></li><li><a href="#">Стать волонтёром</a></li><li><a href="#">Реквизиты</a></li></ul></div>
<div><h3>Контакты</h3><ul class="plain-list"><li>{sym("phone")}&nbsp;+7 (000) 000-00-00</li><li>{sym("mail")}&nbsp;hello@example.org</li><li>{sym("pin")}&nbsp;г. Пример, ул. Образцовая, 1</li></ul></div></div>
<div class="ftr__bar"><span>© 2026 АНО «Опора рядом»</span><span>ИНН 0000000000 · ОГРН 0000000000000</span><a href="#" class="sp">Политика обработки персональных данных</a></div>''',"m"),
 mk("footer","minimal","Подвал · одна строка",ftr_fields,"всё в одну строку: логотип, ссылки, подпись. Колонки и контакты скрыты.","логотип, ссылки с переносом, подпись.",{"logo":{"text":"Опора рядом"},"links":[{"label":"Политика конфиденциальности","href":"/privacy"}],"copyright":"© 2026 АНО «Опора рядом»"},"color",1,
   f'<div class="ftr-min">{LOGO}<nav class="nav"><a href="#">О нас</a><a href="#">Документы</a><a href="#">Контакты</a><a href="#">Политика конфиденциальности</a></nav><small>© 2026 АНО «Опора рядом» · ИНН 0000000000</small></div>',"s"),
]

# =====================================================================
# Сущности (entities.html)
# =====================================================================
COMMON = {
 "placement": [("align","выравнивание: влево / центр / вправо","наследует от контейнера"),("width","ширина: авто / по колонке / 100 %","авто"),("spacingTop, spacingBottom","отступы сверху и снизу, токен xs…xl","spacing.stack")],
 "adapt":     [("hideOn","скрыть: никогда / на телефоне / на компьютере","никогда"),("orderMobile","порядок на телефоне","как на компьютере")],
 "advanced":  [("anchorId","якорь для ссылки на элемент","—"),("ariaLabel","подпись для скринридера","авто")],
}
GROUPS = [("content","Содержание"),("placement","Размещение"),("look","Внешний вид"),("adapt","Адаптивность"),("advanced","Дополнительно")]

def S(*rows): return [tuple(r.split("|")) for r in rows]

ENTITIES = [
 dict(id="text", name="Текст", sub=["заголовок","подзаголовок","абзац","надпись","цитата"], tokens="typography.scale, typography.weights, color.roles",
  example='''<div class="ent-grid">
<div class="sample"><code>heading</code><h2>Заголовок раздела</h2></div>
<div class="sample"><code>subheading</code><h3>Подзаголовок</h3></div>
<div class="sample"><code>paragraph</code><p class="lead" style="font-size:16px;color:var(--mut)">Абзац: до 70 знаков в строке, межстрочный 1,5. Можно выделять <b>жирным</b> и добавлять <a class="link" href="#">ссылку</a>.</p></div>
<div class="sample"><code>label</code><p class="eyebrow" style="margin:0">Надпись над заголовком</p></div>
<div class="sample"><code>quote</code><blockquote class="ent-quote">«Мы помогаем людям встать на ноги.»<small>Анна Ветрова, руководитель</small></blockquote></div></div>''',
  content=S("kind|вид: заголовок / подзаголовок / абзац / надпись / цитата|абзац","text|текст; в абзаце — жирный, курсив, ссылка|—","level|уровень заголовка h1–h4 (для SEO, без влияния на размер)|h2","author|подпись цитаты|—"),
  look=S("size|размер из шкалы: display, h1, h2, h3, body, small|по виду","weight|начертание: обычный / полужирный / жирный|по виду","color|роль цвета: основной / приглушённый / акцент|основной","transform|регистр (для надписи)|заглавные для label"),
  placement=[], adapt=S("autoScale|размер сам уменьшается по шкале на телефоне|вкл"), advanced=S("lineClamp|обрезать до N строк|—","measure|ширина строки в знаках|70"),
  mobile="Размеры берутся из шкалы телефона: h1 48 → 32 px, h2 34 → 26 px, абзац 18 → 16 px. Выравнивание сохраняется; цитата не меняется, только размер."),
 dict(id="image", name="Изображение", sub=["фото","иллюстрация","галерея"], tokens="radius, shadow, aspect-ratios",
  example='''<div class="ent-grid ent-grid--3"><div class="sample"><code>photo · 4:3</code><img class="ph" src="assets/ph-1.svg" alt="Фото-заглушка"></div>
<div class="sample"><code>illustration · 1:1 · contain</code><div class="ent-illu"><img src="assets/ph-3.svg" alt=""></div></div>
<div class="sample"><code>gallery · 3 × 2</code><div class="ent-thumbs"><img src="assets/ph-1.svg" alt=""><img src="assets/ph-2.svg" alt=""><img src="assets/ph-3.svg" alt=""><img src="assets/ph-2.svg" alt=""><img src="assets/ph-3.svg" alt=""><img src="assets/ph-1.svg" alt=""></div></div></div>''',
  content=S("kind|фото / иллюстрация / галерея|фото","src, alt|файл и описание (alt обязателен)|—","caption|подпись|—","items[]|картинки галереи|—","link|ссылка с картинки|—"),
  placement=S("ratio|пропорции: 4:3 / 3:2 / 1:1 / 16:9 / свободно|4:3","fit|обрезать (cover) / вписать (contain)|cover","focal|точка фокуса при обрезке|центр"),
  look=S("radius|скругление из темы|radius.lg","shadow|тень: нет / мягкая|нет","border|рамка|нет"),
  adapt=S("ratioMobile|свои пропорции на телефоне|как на компьютере","columnsMobile|колонок в галерее на телефоне|2"),
  advanced=S("lightbox|открывать крупно по клику|выкл","loading|ленивая загрузка|вкл"),
  mobile="Картинка занимает всю ширину колонки; пропорции можно сменить отдельно. Галерея — 2 колонки вместо 3. Если картинка рядом с текстом, на телефоне она идёт под текстом (в чередующихся рядах — над текстом)."),
 dict(id="button", name="Кнопка / ссылка", sub=["страница","внешний URL","телефон","почта"], tokens="button.*, radius, color.accent",
  example='''<div class="ent-grid"><div class="sample"><code>style: primary / secondary / ghost / link</code><div class="btns" style="margin:0"><a class="btn btn--primary" href="#">Основная</a><a class="btn btn--ghost" href="#">Второстепенная</a><a class="more" href="#" style="margin:0">Ссылка →</a></div></div>
<div class="sample"><code>kind: page · url · tel · mailto</code><div class="btns" style="margin:0"><a class="btn btn--ghost" href="#">Перейти в раздел</a><a class="btn btn--ghost" href="#">Сайт партнёра ↗</a><a class="btn btn--ghost" href="#">'''+"""<svg class="sym" viewBox="0 0 24 24"><use href="#i-phone"/></svg>"""+'''&nbsp;+7 (000) 000-00-00</a><a class="btn btn--ghost" href="#"><svg class="sym" viewBox="0 0 24 24"><use href="#i-mail"/></svg>&nbsp;Написать</a></div></div>
<div class="sample"><code>size: s · m · l</code><div class="btns" style="margin:0;align-items:center"><a class="btn btn--primary" href="#" style="min-height:36px;padding:0 14px;font-size:14px">Малая</a><a class="btn btn--primary" href="#">Средняя</a><a class="btn btn--primary" href="#" style="min-height:56px;padding:0 30px;font-size:18px">Крупная</a></div></div></div>''',
  content=S("label|текст кнопки|—","kind|куда ведёт: страница сайта / внешний URL / телефон / почта / якорь / файл|страница","target|выбор страницы, URL, номер, email, якорь или файл|—","newTab|открывать в новой вкладке (только внешний URL)|выкл"),
  placement=S("icon|иконка и её сторона|нет","fullWidth|на всю ширину|выкл"),
  look=S("style|основная / второстепенная / контурная / ссылка|основная","size|S / M / L|M","radius|скругление|button.radius"),
  adapt=S("fullWidthMobile|на всю ширину на телефоне|вкл (кроме ссылки)"),
  advanced=S("utm|метки в адрес|—","goal|цель в аналитике|—","rel|rel для внешних ссылок|noopener"),
  mobile="Кнопки в группе встают друг под другом и растягиваются на всю ширину; минимальная высота нажатия 44 px. Ссылка-текст остаётся строчной."),
 dict(id="container", name="Контейнер / карточка", sub=["группа","колонки","карточка"], tokens="surface, radius, border, spacing, shadow",
  example='''<div class="ent-grid ent-grid--3"><div class="sample"><code>card</code><div class="card" style="padding:20px"><h3>Карточка</h3><p style="color:var(--mut);margin-top:6px">Заголовок, текст и кнопка внутри одной поверхности.</p></div></div>
<div class="sample"><code>row · gap M</code><div class="ent-row"><div class="ent-box">Колонка 1</div><div class="ent-box">Колонка 2</div></div></div>
<div class="sample"><code>card + фон (градиент)</code><div class="card ent-gradcard"><h3>Карточка с фоном</h3><p>Фон — свойство контейнера.</p></div></div></div>''',
  content=S("children[]|вложенные сущности и контейнеры|—","link|сделать всю карточку ссылкой|нет"),
  placement=S("direction|стопка / строка|стопка","gap|расстояние между элементами|spacing.m","padding|внутренний отступ S / M / L|spacing.m","maxWidth|максимальная ширина|нет","alignItems|выравнивание вложенных|по началу"),
  look=S("surface|нет / карточка / рамка|нет","radius|скругление|radius.lg","background|как у секции: цвет, фото, затемнение, градиент, прозрачность|нет","shadow|тень|нет"),
  adapt=S("stackAt|ширина, при которой строка становится стопкой|640 px","paddingMobile|отступ на телефоне|× 0,65"),
  advanced=S("linkAll|вся карточка — ссылка|нет"),
  mobile="Строка автоматически превращается в стопку; отступы уменьшаются. Порядок вложенных можно поменять отдельно для телефона."),
 dict(id="icon", name="Иконка", sub=["из набора","в плашке"], tokens="icon.size, icon.shape, color.roles",
  example='''<div class="ent-grid"><div class="sample"><code>набор · размеры S / M / L</code><div class="ent-icons"><span class="ico ico--sm">'''+"""<svg viewBox="0 0 24 24"><use href="#i-heart"/></svg></span><span class="ico"><svg viewBox="0 0 24 24"><use href="#i-home"/></svg></span><span class="ico" style="width:64px;height:64px"><svg viewBox="0 0 24 24" style="width:32px;height:32px"><use href="#i-book"/></svg></span></div></div>
<div class="sample"><code>форма: без / квадрат / круг</code><div class="ent-icons"><svg class="sym" viewBox="0 0 24 24" style="width:28px;height:28px"><use href="#i-users"/></svg><span class="ico"><svg viewBox="0 0 24 24"><use href="#i-sun"/></svg></span><span class="ico ico--round"><svg viewBox="0 0 24 24"><use href="#i-leaf"/></svg></span></div></div></div>"""+"",
  content=S("name|значок из набора (около 40: сердце, дом, книга, люди, телефон, почта…)|—","svg|свой SVG (только расширенный режим)|—"),
  placement=S("position|слева / сверху от текста|задаёт блок"),
  look=S("size|S 32 / M 44 / L 64|M","shape|без плашки / квадрат / круг|квадрат","color|роль цвета|основной"),
  adapt=S("sizeMobile|размер на телефоне|как на компьютере"),
  advanced=S("decorative|декоративная (скрыта от скринридера)|вкл"),
  mobile="Размер сохраняется. В списках иконка остаётся слева от текста; над текстом — только в карточках."),
 dict(id="badge", name="Метка / бейдж", sub=["категория","статус","дата"], tokens="badge.*, color.accent, color.warm",
  example='''<div class="ent-grid"><div class="sample"><code>tone: neutral · accent · warm</code><div class="ent-icons"><span class="badge">Новости</span><span class="badge badge--accent">Сбор открыт</span><span class="badge badge--warm">Срочно</span></div></div>
<div class="sample"><code>kind: date · status</code><div class="ent-icons"><span class="badge">5 декабря 2026</span><span class="badge badge--accent">Идёт набор</span></div></div></div>''',
  content=S("text|короткий текст (до 24 знаков)|—","kind|категория / статус / дата|категория"),
  placement=[], look=S("tone|нейтральная / акцентная / тёплая|нейтральная","shape|таблетка / квадрат|таблетка","size|S / M|S"),
  adapt=[], advanced=S("link|ссылка на раздел или тег|—"),
  mobile="Не меняется. Если в строке не помещается, переносится на следующую."),
 dict(id="divider", name="Разделитель", sub=["линия","отступ","точки"], tokens="color.line, spacing",
  example='''<div class="ent-grid"><div class="sample"><code>line · full</code><hr class="divider"></div><div class="sample"><code>line · short</code><hr class="divider" style="width:64px;border-top:3px solid var(--accent)"></div><div class="sample"><code>space · L</code><div class="ent-space">пустое место 64 px</div></div></div>''',
  content=S("kind|линия / только отступ / точки|линия"),
  placement=S("width|на всю ширину / короткий|на всю ширину","space|высота отступа S…XL|spacing.l"),
  look=S("weight|толщина линии 1–3 px|1","color|цвет линии|color.line"),
  adapt=S("spaceMobile|высота отступа на телефоне|× 0,65"), advanced=[],
  mobile="Отступ уменьшается на 35 %. Линия не меняется."),
 dict(id="list", name="Список", sub=["маркеры","нумерация","галочки","с иконками","ключ-значение"], tokens="spacing.list, icon.*, color.accent",
  example='''<div class="ent-grid ent-grid--3"><div class="sample"><code>bullets</code><ul class="ent-ul"><li>Консультации</li><li>Продукты и вещи</li><li>Занятия для детей</li></ul></div>
<div class="sample"><code>checks</code><ul class="ent-checks"><li>Бесплатно</li><li>Без справок</li><li>В течение двух дней</li></ul></div>
<div class="sample"><code>key-value</code><dl class="ent-kv"><dt>Телефон</dt><dd>+7 (000) 000-00-00</dd><dt>Email</dt><dd>hello@example.org</dd><dt>Часы</dt><dd>пн–пт, 10–18</dd></dl></div></div>''',
  content=S("kind|маркеры / нумерация / галочки / иконки / ключ-значение|маркеры","items[]|пункты: текст, иконка, (термин и описание)|—"),
  placement=S("columns|1–3 колонки|1","gap|расстояние между пунктами|spacing.s"),
  look=S("marker|форма и цвет маркера|color.accent","size|размер текста|body"),
  adapt=S("columnsMobile|колонок на телефоне|1"), advanced=[],
  mobile="Всегда одна колонка. Ключ-значение: термин над значением."),
 dict(id="video", name="Видео", sub=["файл","внешний плеер"], tokens="radius, aspect-ratios",
  example='''<div class="ent-grid"><div class="sample"><code>poster 16:9</code><div class="video"><img src="assets/ph-2.svg" alt=""><span class="video__play"><svg viewBox="0 0 24 24"><use href="#i-play"/></svg></span></div><small style="color:var(--mut)">Подпись к видео</small></div></div>''',
  content=S("source|файл / внешний плеер (по ссылке)|—","poster|кадр-обложка (обязателен)|—","caption|подпись|—","transcript|текстовая расшифровка|—"),
  placement=S("ratio|16:9 / 4:3 / 1:1|16:9"),
  look=S("radius|скругление|radius.lg","playButton|вид кнопки запуска|круг"),
  adapt=S("ratioMobile|пропорции на телефоне|как на компьютере"),
  advanced=S("autoplay|автозапуск (только без звука, по умолчанию выкл)|выкл","consent|внешний плеер грузится после согласия на cookies|вкл","loop|повтор|выкл"),
  mobile="Видео на всю ширину. Внешний плеер до согласия показывает обложку и кнопку «Загрузить видео»."),
 dict(id="form", name="Форма", sub=["заявка","подписка","пожертвование"], tokens="field.*, button.*, color.error",
  example='''<div class="ent-grid"><div class="sample"><code>form · 3 поля + согласие</code><form class="form card" style="max-width:420px"><label>Имя<input type="text" placeholder="Анна"></label><label>Телефон или email<input type="text" placeholder="+7 000 000-00-00"></label><label class="consent"><input type="checkbox"> Согласен(на) на обработку персональных данных</label><button class="btn btn--primary" type="submit">Отправить</button></form></div></div>''',
  content=S("fields[]|поля: текст, email, телефон, текст-область, выбор, переключатель, флажок|имя + контакт","submitLabel|текст кнопки|Отправить","consent|согласие на обработку данных со ссылкой на политику (обязательно)|вкл","success|сообщение после отправки|«Спасибо…»"),
  placement=S("layout|поля в столбец / в строку|столбец","columns|1–2 колонки полей|1"),
  look=S("fieldStyle|рамка / подчёркивание|рамка","labels|над полем / внутри|над полем","button|как у сущности «Кнопка»|основная"),
  adapt=S("fullWidthButtons|кнопка на всю ширину|вкл"),
  advanced=S("destination|email, таблица или вебхук|email владельца","antispam|скрытое поле / капча|скрытое поле","goal|цель в аналитике|—"),
  mobile="Поля друг под другом, кнопка на всю ширину, крупные поля (высота 46 px). Строка «поле + кнопка» превращается в столбец."),
 dict(id="embed", name="Встраиваемый элемент", sub=["карта","виджет","iframe","HTML — расширенный режим"], tokens="radius, aspect-ratios",
  example='''<div class="ent-grid"><div class="sample"><code>map · до согласия</code><div class="ent-map"><span class="ent-pin"><svg viewBox="0 0 24 24"><use href="#i-pin"/></svg></span><div class="ent-map__note">Карта загрузится после согласия на сторонние сервисы<a class="btn btn--ghost" href="#" style="min-height:36px;margin-top:8px">Показать карту</a></div></div></div>
<div class="sample"><code>html · только расширенный режим</code><div class="ent-warn">Произвольный HTML не проверяется. Включается отдельным переключателем в «Дополнительно» и помечается в редакторе предупреждением.</div></div></div>''',
  content=S("kind|карта / виджет / iframe / HTML|карта","url|адрес карты, виджета или страницы (только https)|—","html|произвольный код (только расширенный режим)|—","title|подпись для скринридера (обязательна)|—"),
  placement=S("height|высота в px или пропорции|400 px"),
  look=S("radius|скругление|radius.lg","border|рамка|нет"),
  adapt=S("heightMobile|высота на телефоне|320 px"),
  advanced=S("advancedMode|разрешить произвольный HTML|выкл","consent|заглушка до согласия на cookies|вкл","sandbox|ограничения iframe|вкл"),
  mobile="Высота уменьшается; прокрутка страницы не блокируется (карта требует жеста двумя пальцами)."),
]

# =====================================================================
# Сборка страниц
# =====================================================================
SYMBOLS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="i-heart" viewBox="0 0 24 24"><path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/></symbol>
<symbol id="i-home" viewBox="0 0 24 24"><path d="M4 11l8-7 8 7v9H4z"/><path d="M10 20v-6h4v6"/></symbol>
<symbol id="i-book" viewBox="0 0 24 24"><path d="M4 5h6a2 2 0 0 1 2 2v13a2 2 0 0 0-2-2H4z"/><path d="M20 5h-6a2 2 0 0 0-2 2v13a2 2 0 0 1 2-2h6z"/></symbol>
<symbol id="i-users" viewBox="0 0 24 24"><circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.5"/><path d="M17 14c2.5 0 4 2 4 5"/></symbol>
<symbol id="i-sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6l1.4 1.4M17 17l1.4 1.4M18.4 5.6L17 7M7 17l-1.4 1.4"/></symbol>
<symbol id="i-leaf" viewBox="0 0 24 24"><path d="M5 19c0-8 5-14 15-14 0 10-6 15-14 15"/><path d="M5 19l8-8"/></symbol>
<symbol id="i-file" viewBox="0 0 24 24"><path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4"/><path d="M9 13h6M9 17h6"/></symbol>
<symbol id="i-download" viewBox="0 0 24 24"><path d="M12 4v11"/><path d="M7 11l5 5 5-5"/><path d="M5 20h14"/></symbol>
<symbol id="i-phone" viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a1 1 0 0 1-1 1A15 15 0 0 1 4 5a1 1 0 0 1 1-1z"/></symbol>
<symbol id="i-mail" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></symbol>
<symbol id="i-pin" viewBox="0 0 24 24"><path d="M12 21s7-6 7-11a7 7 0 0 0-14 0c0 5 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="i-play" viewBox="0 0 24 24"><path d="M8 5l11 7-11 7z"/></symbol>
<symbol id="i-calendar" viewBox="0 0 24 24"><rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4"/></symbol>
<symbol id="i-arrow" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>
<symbol id="i-copy" viewBox="0 0 24 24"><rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/></symbol>
</defs></svg>'''

def family(fid, title, sub, vs):
    keys = "".join(f'<a class="chip" href="#{v.split(chr(34)+"data-composition="+chr(34))[0] if False else v.split("id=")[1].split(chr(34))[1]}">{v.split("data-composition=")[1].split(chr(34))[1]}</a>' for v in vs)
    return f'''
<section class="family" id="{fid}"><div class="wrap">
<header><h2>{title}</h2><p>{sub}</p><span class="chips key">{keys}</span></header>
{"".join(vs)}
</div></section>'''

FAMS = [
 ("header","Шапка","Семейство <code>header</code>: логотип, меню, кнопка «Помочь». 3 вида.",header_vs),
 ("hero","Hero","Первый экран. 3 вида, поля общие.",hero_vs),
 ("about","О нас","Семейство <code>about</code>: миссия, история, цифры. 3 вида.",about_vs),
 ("features","Преимущества и программы","Семейство <code>features</code>: «программы», «направления», «чем мы полезны» — один блок с разным содержимым.",feat_vs),
 ("help","Как помочь и пожертвования","Семейство <code>help</code>: сумма на сайте, способы помочь, реквизиты. Объединяет «Как помочь», «Пожертвования» и «Реквизиты». 3 вида.",help_vs),
 ("team","Команда","Семейство <code>team</code>. 2 вида.",team_vs),
 ("news","Новости и события","Семейство <code>news</code>: новости и анонсы событий в одном семействе. 3 вида.",news_vs),
 ("documents","Документы","Семейство <code>documents</code>: устав, отчёты, политики. 2 вида.",documents_vs),
 ("gallery","Галерея","Семейство <code>gallery</code>. 3 вида.",gallery_vs),
 ("testimonials","Отзывы","Семейство <code>testimonials</code>. 3 вида.",testimonials_vs),
 ("faq","FAQ","Вопросы и ответы. 2 вида.",faq_vs),
 ("cta","Контакты и призыв","Семейство <code>cta</code>: баннер, контакты с формой, короткая форма. 3 вида.",cta_vs),
 ("footer","Подвал","Семейство <code>footer</code>: ссылки, контакты и юридическая строка. 2 вида.",footer_vs),
]
fams = "".join(family(fid, f"{i}. {t}", sub, vs) for i, (fid, t, sub, vs) in enumerate(FAMS, 1))
nfam = len(FAMS); nvar = sum(len(f[3]) for f in FAMS)
famnav = "".join(f'<a class="chip" href="#{fid}">{t}</a>' for fid, t, _, _ in FAMS)
tmpl = ["Фонд","Приют для животных","Волонтёрское движение","Социальный проект","Экологическая организация","Школа / кружок"]

HEAD = lambda title: f'''<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="css/blocks.css"><link rel="stylesheet" href="css/catalog.css"><link rel="stylesheet" href="css/entities.css">
</head><body>
{SYMBOLS}'''

# Оглавление: существующие семейства с видами и предлагаемые новые блоки
PROPOSED = [
 ("video", "Видео", "Один ролик или несколько: с YouTube, VK Видео, Rutube или файлом. Сейчас видео есть только как вид в отзывах."),
 ("steps", "Этапы работы", "«Как получить помощь», «Как стать волонтёром»: шаги с номерами. Похоже на «О нас · история по годам», но шаги, а не годы."),
 ("text", "Текст", "Простой текстовый блок для внутренних страниц: абзацы, список, цитата, ссылки."),
 ("heading", "Заголовок и подзаголовок", "Заголовок раздела отдельно, чтобы ставить его перед текстом, списком или кнопками на внутренних страницах."),
 ("buttons", "Кнопки", "Ряд кнопок без текста вокруг: одна или несколько, в ряд или столбиком."),
 ("slider", "Слайдер", "Слайды с фото, текстом и кнопкой, стрелки и точки. В галерее есть только горизонтальная лента фото."),
 ("divider", "Разделитель", "Линия, линия с подписью или пустой отступ между блоками. Сущность «разделитель» есть, отдельного блока нет."),
 ("partners", "Партнёры", "Логотипы партнёров и спонсоров в ряд или сеткой. Для НКО это почти обязательный блок."),
 ("map", "Контакты с картой", "Адрес, часы работы и карта. Так в каталоге появится сущность «встраиваемый элемент», которая пока не используется."),
]

def toc_html():
    items = []
    for i, (fid, t, sub, vs) in enumerate(FAMS, 1):
        links = "".join('<a href="#' + v.split('id="')[1].split('"')[0] + '">' + v.split("<h3>")[1].split("</h3>")[0].split(" · ", 1)[-1] + "</a>" for v in vs)
        items.append(f'<li><a class="toc-fam" href="#{fid}">{t}</a> <code>{fid}</code><span class="toc-views">{links}</span></li>')
    prop = "".join(f'<li><b>{t}</b> <code>{fid}</code><span class="toc-note">{note}</span></li>' for fid, t, note in PROPOSED)
    return (
        '<div class="wrap toc" id="toc">\n<h2>Оглавление</h2>\n<div class="toc-cols">\n'
        f'<div><h3>Блоки в каталоге: {nfam} семейств, {nvar} видов</h3><ol class="toc-list">{"".join(items)}</ol>\n'
        '<p class="toc-links"><a href="entities.html">Сущности: из чего собраны блоки</a></p></div>\n'
        f'<div><h3>Предлагаемые блоки: ещё не сделаны</h3><ol class="toc-list toc-proposed" start="{nfam + 1}">{prop}</ol>\n'
        '<p class="toc-note">После новых блоков соберём 5–6 стартовых шаблонов для НКО.</p></div>\n'
        '</div></div>\n\n'
    )

index = f'''{HEAD("Nordic Builder · каталог блоков")}
<div class="top"><div class="wrap">
<span class="tag">Прототип · часть 2</span>
<h1>Nordic Builder · каталог блоков</h1>
<p>Визуальный образец для проектирования Block System 2.0: простой сайт НКО. Здесь важна структура, а не красота. Вымышленная организация «Опора рядом»; фото — нейтральные заглушки.</p>
<p class="topnav"><a class="btn-top on" href="index.html">Каталог блоков ({nfam} семейств, {nvar} видов)</a><a class="btn-top" href="entities.html">Сущности: из чего собраны блоки →</a></p>
</div></div>

{toc_html()}
<div class="wrap intro">
<h2>Как устроен каталог</h2>
<ol class="chain chain--6">
<li><b>Семейство</b>один тип блока: <code>hero</code>, <code>features</code>, <code>faq</code>…</li>
<li><b>Вид</b>2–3 композиции одного блока в <code>data.composition</code>. Переключаются без потери данных.</li>
<li><b>Сущности</b>блок собран из <a href="entities.html">общих сущностей</a>: текст, кнопка, изображение… Настроек у блока нет своих.</li>
<li><b>Поля</b>содержимое одно на всё семейство. Поля, не нужные виду, прячутся, а не удаляются.</li>
<li><b>Фон</b>есть у каждого блока: цвет, фото, фото с затемнением, градиент, прозрачный. Даёт обёртка секции.</li>
<li><b>Телефон</b>вёрстка перестраивается по ширине контейнера. У каждого вида описано, как именно.</li>
</ol>
<div class="cols2">
<div class="panel"><h3>Обёртка секции (общая для всех блоков)</h3>
<p style="margin:0 0 6px">Блок описывает только своё содержимое. Фон, цветовая схема и отступы — снаружи, одинаково для всех:</p>
<pre>&lt;section class="blk" data-type="hero"
         data-composition="image-right"
         data-bg="color|photo|photo-dark|gradient|transparent"&gt;
  &lt;div class="blk__bg"&gt;&lt;/div&gt;      ← фон
  &lt;div class="blk__inner"&gt;…&lt;/div&gt;  ← содержимое блока
&lt;/section&gt;</pre>
<p style="margin:10px 0 0">Данные секции: <code>section.bg {{type, image, overlay}}</code>, <code>section.scheme</code> (auto/light/dark), <code>section.padding</code> (S/M/L). Светлые буквы на тёмном фоне включаются автоматически.</p></div>
<div class="panel"><h3>Семейства</h3>
<div class="chips">{famnav}</div>
<p style="margin:14px 0 0">Шаблоны страниц НКО (часть 3, собираются из тех же блоков):</p>
<div class="chips">{"".join(f'<span class="chip soon">{s}</span>' for s in tmpl)}</div>
<p style="margin:14px 0 0">Панель «Фон у всех блоков» не закреплена и ничего не закрывает: у каждого вида есть свой переключатель фона справа в заголовке.</p></div>
</div>
</div>

<div class="toolbar"><div class="wrap">
<div class="grp" id="bgGlobal"><span>Фон у всех блоков:</span></div>
<div class="grp"><span>Слой поверх фото:</span><input id="ov" type="range" min="0" max="100" value="55"><b id="ovv">55%</b></div>
<div class="grp" id="padGlobal"><span>Отступы секции:</span><button class="seg" type="button" data-v="32" aria-pressed="false">S</button><button class="seg" type="button" data-v="64" aria-pressed="true">M</button><button class="seg" type="button" data-v="96" aria-pressed="false">L</button></div>
</div></div>
{fams}
<div class="wrap foot">Прототип структуры. Каркас: <code>css/blocks.css</code> (токены, обёртка, блоки), <code>css/entities.css</code>, <code>css/catalog.css</code> и <code>js/catalog.js</code> — только оформление страниц. Правила — в <a href="README.md">README.md</a>.</div>
<script src="js/catalog.js"></script>
</body></html>'''
open(os.path.join(ROOT,"index.html"),"w").write(index)

# ---------- entities.html ----------
def used_in(eid):
    fam = {}
    for (f, c), (ids, _) in ENTS.items():
        if eid in ids: fam.setdefault(f, []).append(c)
    names = {fid: t for fid, t, _, _ in FAMS}
    order = [fid for fid, *_ in FAMS]
    return " ".join(f'<a class="chip" href="index.html#{f}">{names[f]} <span style="color:#8a8478">· {", ".join(fam[f])}</span></a>' for f in order if f in fam) or '<span class="chip soon">пока ни один блок не использует; кандидат — семейство «Контакты» (часть 3)</span>'

def group_html(e, key, title):
    rows = e.get(key, []) if key != "placement" or e.get("placement") else []
    li = "".join(f'<li><code>{n}</code> {d}<em>по умолч.: {df}</em></li>' for n, d, df in rows)
    common = [] if key in ("content", "look") else COMMON.get(key, [])
    # у размещения свои настройки сущности идут первыми, общие — после
    cl = "".join(f'<li class="common"><code>{n}</code> {d}<em>по умолч.: {df}</em></li>' for n, d, df in common)
    if not li and not cl: li = '<li class="common">нет своих настроек</li>'
    return f'<div class="grp-box"><h4>{title}</h4><ul>{li}{cl}</ul></div>'

cards = ""
for e in ENTITIES:
    sub = "".join(f'<span class="chip">{s}</span>' for s in e["sub"])
    groups = "".join(group_html(e, k, t) for k, t in GROUPS)
    cards += f'''
<article class="variant entity" id="e-{e["id"]}">
  <header><h3>{e["name"]}</h3><code>entity: {e["id"]}</code><span class="chips" style="margin:0 0 0 6px">{sub}</span></header>
  <div class="spec"><dl><dt>Значения по умолчанию из дизайн-системы</dt><dd><code>{e["tokens"]}</code></dd></dl>
  <dl><dt>На телефоне</dt><dd>{e["mobile"]}</dd></dl></div>
  <div class="stage">
    <figure class="device desktop"><figcaption>Компьютер · живой пример</figcaption><div class="frame"><section class="blk" data-bg="color" data-type="entity"><div class="blk__inner ent-inner">{e["example"]}</div></section></div></figure>
    <figure class="device phone"><figcaption>Телефон · 390 px</figcaption><div class="frame"></div></figure>
  </div>
  <div class="inspector"><p class="insp-title">Настройки в инспекторе (вкладки Н9). <span>Серые строки — общие для всех сущностей.</span></p><div class="groups">{groups}</div></div>
  <p class="usedin"><b>Используется в блоках:</b> {used_in(e["id"])}</p>
</article>'''

bg_demo = "".join(f'<div class="bgdemo"><section class="blk" data-bg="{t}" style="min-height:120px"><div class="blk__bg" style="background-image:url(assets/ph-1.svg)"></div><div class="blk__inner" style="padding:18px"><b>{n}</b><br><span style="color:var(--mut);font-size:14px">{d}</span></div></section></div>' for t,n,d in [("color","Цвет","цвет из темы"),("photo","Фото","светлая вуаль, настраивается"),("photo-dark","Фото с затемнением","затемнение, настраивается"),("gradient","Градиент","из пары цветов темы"),("transparent","Прозрачный","виден фон страницы")])
entnav = "".join(f'<a class="chip" href="#e-{e["id"]}">{e["name"]}</a>' for e in ENTITIES)

entities = f'''{HEAD("Nordic Builder · сущности")}
<div class="top"><div class="wrap">
<span class="tag">Прототип · часть 2</span>
<h1>Сущности: из чего собраны блоки</h1>
<p>Все блоки собираются из небольшого набора общих сущностей. У каждой сущности свои настройки, а значения по умолчанию берутся из дизайн-системы. Блок не придумывает собственных настроек цвета, кнопок, шрифтов и отступов.</p>
<p class="topnav"><a class="btn-top" href="index.html">← Каталог блоков</a><a class="btn-top on" href="entities.html">Сущности</a></p>
</div></div>

<div class="wrap intro">
<h2>Четыре уровня</h2>
<ol class="levels">
<li><span class="lv">1</span><b>Дизайн-система</b><p>Цвета и роли, шрифты и шкала размеров, кнопки, скругления, тени, отступы. Одна на сайт. Меняется в «Стилях», влияет на всё.</p><div class="chips"><span class="chip">color</span><span class="chip">typography</span><span class="chip">button</span><span class="chip">radius</span><span class="chip">spacing</span><span class="chip">shadow</span></div></li>
<li><span class="lv">2</span><b>Система сущностей</b><p>11 общих кирпичей: текст, изображение, кнопка, контейнер, иконка, метка, разделитель, список, видео, форма, встраиваемый элемент. Свои настройки, значения по умолчанию из уровня 1.</p></li>
<li><span class="lv">3</span><b>Компоновка</b><p>Секция, контейнер, колонки, сетка, группы, выравнивание, отступы. Расставляет сущности. Фон — свойство секции, контейнера и карточки.</p></li>
<li><span class="lv">4</span><b>Библиотека блоков</b><p>Готовые блоки (семейства и виды): hero, команда, новости… Каждый — это заготовка из сущностей и компоновки. Пользователь выбирает блок и правит его сущности.</p></li>
</ol>
<div class="cols2">
<div class="panel rule"><h3>Правило</h3><p style="margin:0">Ни один блок не изобретает свои настройки цвета, кнопок, типографики или отступов. Он только <b>выбирает</b> значения из дизайн-системы (например, <code>button.style = primary</code>, <code>text.size = h2</code>, <code>padding = M</code>).</p></div>
<div class="panel rule"><h3>Кто с чем работает</h3><p style="margin:0">Пользователь НКО <b>не собирает блок из сущностей сам</b>: он выбирает готовый блок и правит его сущности — текст, фото, кнопки. Сущности и компоновку собирает разработчик блоков. Расширенный режим (произвольный HTML, свой CSS) выключен по умолчанию.</p></div>
</div>
<h2 style="margin-top:28px">Инспектор: пять групп настроек</h2>
<p style="margin:0 0 10px;max-width:820px">У каждой сущности настройки сгруппированы одинаково, как вкладки Н9: <b>Содержание</b> (что показываем), <b>Размещение</b> (где и как расположено), <b>Внешний вид</b> (стиль из дизайн-системы), <b>Адаптивность</b> (что меняется на телефоне), <b>Дополнительно</b> (редко нужное). На телефоне вкладки идут одной колонкой, по 5–10 полей.</p>
<div class="chips">{entnav}</div>
</div>
{cards}

<section class="family"><div class="wrap">
<header><h2>Не сущности, а свойства и система</h2><p>Фон и компоновка есть у всех блоков, но это не отдельные сущности.</p></header>
<article class="variant" id="p-background"><header><h3>Фон · свойство секции, контейнера и карточки</h3><code>section.bg / container.bg</code></header>
<div class="spec"><dl><dt>Типы</dt><dd><code>color</code>, <code>photo</code> (светлая вуаль), <code>photo-dark</code> (затемнение), <code>gradient</code>, <code>transparent</code>; видео-фон — вариант фото (<code>video</code> + постер), только на компьютере, на телефоне заменяется постером.</dd><dt>Значения по умолчанию</dt><dd>цвет и градиент — из <code>color.*</code> дизайн-системы; цветовая схема (светлая/тёмная) подбирается сама.</dd></dl>
<dl><dt>Настройки</dt><dd><b>Содержание:</b> тип, цвет, фото, видео-постер · <b>Внешний вид:</b> плотность слоя 0–100 %, градиент (пара цветов, угол) · <b>Размещение:</b> положение и фокус фото · <b>Адаптивность:</b> другое фото или слой на телефоне · <b>Дополнительно:</b> параллакс, фиксированный фон (по умолчанию выкл).</dd></dl></div>
<div class="bgdemos">{bg_demo}</div></article>
<article class="variant" id="p-layout"><header><h3>Компоновка · система размещения</h3><code>layout</code></header>
<div class="spec"><dl><dt>Что входит</dt><dd><b>Секция</b> — полоса на всю ширину с фоном и отступами S/M/L. <b>Контейнер</b> — ширина контента (до 1120 px). <b>Колонки и сетка</b> — 1–4 колонки, соотношения, <code>gap</code>. <b>Группа</b> — стопка или строка сущностей. <b>Выравнивание</b> и <b>отступы</b> — из токенов <code>spacing.*</code>.</dd></dl>
<dl><dt>На телефоне</dt><dd>Контейнер уже 640 px: колонки превращаются в одну, строки — в стопки, отступы × 0,65, порядок колонок задаётся отдельно (<code>orderMobile</code>).</dd></dl></div>
<div class="layout-demos">
<div class="sample"><code>группа: стопка</code><div class="ent-col"><div class="ent-box">1</div><div class="ent-box">2</div></div></div>
<div class="sample"><code>группа: строка</code><div class="ent-row"><div class="ent-box">1</div><div class="ent-box">2</div></div></div>
<div class="sample"><code>колонки 2 : 1</code><div class="ent-row" style="grid-template-columns:2fr 1fr"><div class="ent-box">2</div><div class="ent-box">1</div></div></div>
<div class="sample"><code>сетка 3 колонки</code><div class="ent-row" style="grid-template-columns:repeat(3,1fr)"><div class="ent-box">1</div><div class="ent-box">2</div><div class="ent-box">3</div><div class="ent-box">4</div><div class="ent-box">5</div><div class="ent-box">6</div></div></div>
<div class="sample"><code>выравнивание: по центру</code><div class="ent-col" style="align-items:center"><div class="ent-box" style="width:50%">50 %</div><div class="ent-box" style="width:30%">30 %</div></div></div></div></article>
</div></section>
<div class="wrap foot">Прототип структуры. Назад: <a href="index.html">каталог блоков</a> · <a href="README.md">README.md</a></div>
<script src="js/catalog.js"></script>
</body></html>'''
open(os.path.join(ROOT,"entities.html"),"w").write(entities)
print("families",nfam,"variants",nvar)
