import streamlit as st

st.set_page_config(
    page_title="Секретно • Лично тебе 💌", page_icon="💌", layout="centered"
)

# Стили, шрифты и анимация падающих сердечек
st.markdown(
    """
    <style>
    @import url('https://googleapis.com');

    .stApp {
        background: linear-gradient(135deg, #fff5f7 0%, #fce4ec 50%, #f8bbd0 100%) !important;
        color: #4a353b !important;
        font-family: 'Montserrat', sans-serif;
    }
    p, span, label, div, h1, h2, h3 {
        color: #4a353b !important;
    }
    .stButton > button {
        background: linear-gradient(135deg, #ffffff 0%, #fff0f5 100%) !important;
        color: #8c2d48 !important;
        border: 1.5px solid #f48fb1 !important;
        border-radius: 15px !important;
        font-weight: 600 !important;
        padding: 12px 20px !important;
        box-shadow: 0 4px 12px rgba(244, 143, 177, 0.25) !important;
        transition: all 0.3s ease !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 16px rgba(244, 143, 177, 0.4) !important;
        border-color: #d81b60 !important;
    }
    .stTextArea textarea {
        background-color: #ffffff !important;
        color: #4a353b !important;
        border: 1.5px solid #f48fb1 !important;
        border-radius: 15px !important;
    }
    .envelope-box {
        background: rgba(255, 255, 255, 0.92) !important;
        border: 2px solid #f48fb1;
        border-radius: 25px;
        padding: 55px 25px;
        text-align: center;
        box-shadow: 0 20px 40px rgba(216, 27, 96, 0.15);
        margin-top: 30px;
        position: relative;
    }
    .letter-card {
        background: rgba(255, 255, 255, 0.95) !important;
        border-radius: 22px;
        padding: 35px 28px;
        box-shadow: 0 12px 32px rgba(216, 27, 96, 0.1);
        border: 1.5px solid #f8bbd0;
        text-align: center;
        margin: 20px 0;
        animation: fadeIn 0.7s ease-in-out;
    }
    .coupon-card {
        background: #fffafb !important;
        border: 2px dashed #ec407a !important;
        border-radius: 16px;
        padding: 18px;
        text-align: center;
        margin: 10px 0;
    }
    .romantic-title {
        font-family: 'Cormorant Garamond', serif;
        font-size: 36px;
        font-weight: 700;
        color: #8c2d48 !important;
        margin-bottom: 12px;
    }
    .romantic-text {
        font-size: 17px;
        color: #5c434a !important;
        line-height: 1.7;
    }
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(12px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .hearts {
        position: fixed;
        top: 0; left: 0; width: 100%; height: 100%;
        pointer-events: none;
        z-index: 0;
        overflow: hidden;
    }
    .heart {
        position: absolute;
        font-size: 20px;
        animation: fall 8s linear infinite;
        opacity: 0.6;
    }
    @keyframes fall {
        0% { transform: translateY(-10vh) rotate(0deg); opacity: 0.8; }
        100% { transform: translateY(110vh) rotate(360deg); opacity: 0; }
    }
    </style>
    <div class="hearts">
        <div class="heart" style="left: 10%; animation-delay: 0s;">🤍</div>
        <div class="heart" style="left: 25%; animation-delay: 2s;">🌸</div>
        <div class="heart" style="left: 45%; animation-delay: 4s;">✨</div>
        <div class="heart" style="left: 65%; animation-delay: 1s;">💗</div>
        <div class="heart" style="left: 85%; animation-delay: 3s;">🤍</div>
    </div>
""",
    unsafe_allow_html=True,
)

if "opened" not in st.session_state:
    st.session_state.opened = False
if "step" not in st.session_state:
    st.session_state.step = 0
if "no_clicks" not in st.session_state:
    st.session_state.no_clicks = 0
if "selected_coupon" not in st.session_state:
    st.session_state.selected_coupon = None

# --- ЭКРАН 1: КОНВЕРТ ---
if not st.session_state.opened:
    st.markdown(
        '<div class="envelope-box">'
        '<p style="color: #ad536d !important; letter-spacing: 3px; font-size: 12px; text-transform: uppercase; font-weight: 600;">Секретно • Не для посторонних глаз</p>'
        '<h1 class="romantic-title" style="font-size: 44px;">Тому, кто делает мой дом уютным 💌</h1>'
        '<p style="color: #7a5c64 !important; font-size: 16px; margin-bottom: 20px;">Пока у нас совпало свободное время между делами и сменами, я решила оставить тебе кое-что необычное...</p>'
        "</div>",
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3)
    with col2:
        st.write("")
        if st.button("❤️ Открыть конверт ❤️", use_container_width=True):
            st.session_state.opened = True
            st.rerun()

# --- ЭКРАН 2: СЛАЙДЫ ПРО ВАС ---
else:
    slides = [
        {
            "title": "Чистосердечное признание 🏡",
            "text": "Да, я вечно делаю вид, что пытаюсь выгнать тебя из дома и отправить по делам, когда ты остаёшься. Но это мой главный блеф - на самом деле наши редкие общие выходные я жду больше всего на свете.",
        },
        {
            "title": "Наши вечера вдвоём 🎬",
            "text": "Когда твои смены и моя учёба наконец отпускают нас обоих, начинается моё любимое время. Обожаю наши вечерние просмотры... и особенно то, во что они иногда плавно перетекают, когда выключается экран 😉",
        },
        {
            "title": "Небольшой апгрейд ✨",
            "text": " Колечко от тебя на безымянном пальце уже есть, но надо бы сделать ему официальный апгрейд статуса 💍 Да и будущего мужа выгонять из дома уже точно не по правилам, так что подумай над этим...",
        },

        {
            "title": "Вместо тысячи слов 🤍",
            "text": "В суете рабочих дней и бесконечных пар я не всегда успеваю это сказать, но ты - моё главное спокойствие и лучший выбор. Никуда я тебя на самом деле не отпущу, даже не мечтай ❤️",
        },
    ]

    if st.session_state.step < len(slides):
        current = slides[st.session_state.step]
        st.markdown(
            f'<div class="letter-card">'
            f'<p style="font-size: 12px; color: #ad536d !important; letter-spacing: 2px;">СТРАНИЦА {st.session_state.step + 1} ИЗ {len(slides)}</p>'
            f'<div class="romantic-title">{current["title"]}</div>'
            f'<div class="romantic-text">{current["text"]}</div>'
            f"</div>",
            unsafe_allow_html=True,
        )

        col_prev, col_next = st.columns(2)
        with col_prev:
            if st.session_state.step > 0:
                if st.button("← Предыдущая", use_container_width=True):
                    st.session_state.step -= 1
                    st.rerun()
        with col_next:
            if st.button("Читать дальше →", use_container_width=True):
                st.session_state.step += 1
                st.rerun()

    # --- ЭКРАН 3: КУПОНЫ, ЗАПИСКА И ПРИКОЛ ---
    else:
        st.markdown(
            '<div class="letter-card">'
            '<div class="romantic-title">Твой личный бонус 🎟️</div>'
            '<div class="romantic-text">Выбери любой привилегированный купон на наш общий вечер или выходной:</div>'
            "</div>",
            unsafe_allow_html=True,
        )

        coupons = [
            "✨ Исполнение одного твоего секретного желания без вопросов",
            "🍔 Вкусный ужин по твоему спецзаказу (готовлю или заказываем)",
            "🎮 Вечер полного релакса: никаких дел, только отдых и обнимашки",
            "🎟️ Джекпот: право выбрать абсолютно любое наше совместное приключение",
        ]

        c_left, c_right = st.columns(2)
        for i, coupon in enumerate(coupons):
            target_col = c_left if i % 2 == 0 else c_right
            with target_col:
                if st.button(coupon, key=f"c_{i}", use_container_width=True):
                    st.session_state.selected_coupon = coupon

        if st.session_state.selected_coupon:
            st.markdown(
                f'<div class="coupon-card">'
                f'<p style="margin: 0; font-size: 13px; color: #ad536d !important; font-weight: 600;">КУПОН АКТИВИРОВАН ✨</p>'
                f'<h3 style="margin: 8px 0; color: #8c2d48 !important;">{st.session_state.selected_coupon}</h3>'
                f'<p style="margin: 0; font-size: 13px;">Сделай скрин и предъяви мне для немедленного исполнения 🤍</p>'
                f"</div>",
                unsafe_allow_html=True,
            )

        st.divider()

        # Поле для ответного сообщения
        st.markdown(
            '<div class="romantic-title" style="font-size: 28px; text-align: center;">Оставь ответную записку ✍️</div>',
            unsafe_allow_html=True,
        )
        reply = st.text_area(
            "Записка:",
            label_visibility="collapsed",
            placeholder="Напиши, что будем смотреть вечером или что думаешь про намёк...",
        )
        if st.button("Запечатать и отправить 💌", use_container_width=True):
            if reply:
                st.markdown(
                    f'<div class="letter-card" style="padding: 18px;">'
                    f'<p style="margin: 0; font-weight: 600;">«{reply}»</p>'
                    f'<p style="margin: 6px 0 0 0; font-size: 13px; color: #ad536d !important;">Скинь мне скриншот! 🤍</p>'
                    f"</div>",
                    unsafe_allow_html=True,
                )
            else:
                st.warning("Напиши хотя бы пару слов 😊")

        st.divider()

        # Прикол про выгоняние из дома
        st.markdown(
            '<p style="text-align: center; font-weight: 600; font-size: 18px; color: #8c2d48 !important;">Контрольный вопрос: ты сегодня уходишь по делам или остаёшься со мной?</p>',
            unsafe_allow_html=True,
        )
        no_texts = [
            "Ухожу, раз выгоняешь 🚪",
            "Точно ухожу!",
            "Ошибка 404: дверь заперта 🔒",
            "Никуда ты не пойдёшь, жми слева 😂",
            "Всё, выбора нет, оставайся ❤️",
        ]
        b1, b2 = st.columns(2)
        with b1:
            if st.button("Остаюсь с тобой! ❤️", use_container_width=True):
                st.balloons()
                st.markdown(
                    '<div class="letter-card"><div class="romantic-title">Отличный выбор! 🥰</div><div class="romantic-text">Жду тебя дома. Выбирай фильм на вечер... 🤍😉</div></div>',
                    unsafe_allow_html=True)
        with b2:
            txt = no_texts[min(st.session_state.no_clicks, len(no_texts) - 1)]
            if st.button(txt, use_container_width=True):
                st.session_state.no_clicks += 1
                st.rerun()
