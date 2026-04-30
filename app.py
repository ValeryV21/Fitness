import streamlit as st
import anthropic
import json

# ─── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="FitForge AI — Твоят Личен Треньор",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=DM+Sans:ital,opsz,wght@0,9..40,300;0,9..40,400;0,9..40,600;1,9..40,300&display=swap');

:root {
    --bg:        #0a0a0a;
    --surface:   #111111;
    --card:      #181818;
    --border:    #2a2a2a;
    --accent:    #e8ff47;
    --accent2:   #ff4757;
    --muted:     #555;
    --text:      #f0f0f0;
    --subtext:   #999;
}

html, body, .stApp {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 0 !important; max-width: 100% !important; }

/* ── HERO ── */
.hero {
    background: linear-gradient(135deg, #0a0a0a 0%, #111 50%, #0d1a00 100%);
    border-bottom: 1px solid var(--border);
    padding: 60px 80px 40px;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: 'FITFORGE';
    position: absolute;
    right: -20px;
    top: -30px;
    font-family: 'Bebas Neue', sans-serif;
    font-size: 200px;
    color: rgba(232,255,71,0.04);
    line-height: 1;
    pointer-events: none;
    user-select: none;
}
.hero-tag {
    display: inline-block;
    background: var(--accent);
    color: #000;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 3px;
    text-transform: uppercase;
    padding: 5px 14px;
    margin-bottom: 20px;
}
.hero-title {
    font-family: 'Bebas Neue', sans-serif;
    font-size: clamp(52px, 7vw, 96px);
    line-height: 0.95;
    color: var(--text);
    margin: 0 0 20px;
    letter-spacing: 1px;
}
.hero-title span { color: var(--accent); }
.hero-sub {
    font-size: 16px;
    color: var(--subtext);
    font-weight: 300;
    max-width: 520px;
    line-height: 1.7;
}

/* ── SECTION LABELS ── */
.section-label {
    display: flex;
    align-items: center;
    gap: 12px;
    margin: 40px 0 20px;
}
.section-label-icon {
    width: 36px;
    height: 36px;
    background: var(--accent);
    color: #000;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 16px;
    font-weight: 700;
    flex-shrink: 0;
}
.section-label-text {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 26px;
    letter-spacing: 2px;
    color: var(--text);
}

/* ── FORM WRAPPER ── */
.form-wrapper {
    background: var(--bg);
    padding: 20px 80px 60px;
}

/* ── STREAMLIT WIDGETS ── */
div[data-testid="stSelectbox"] > div,
div[data-testid="stNumberInput"] > div > div,
div[data-testid="stTextInput"] > div > div,
div[data-testid="stTextArea"] > div > div {
    background: var(--card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 6px !important;
    color: var(--text) !important;
}
div[data-testid="stSelectbox"] > div:focus-within,
div[data-testid="stTextInput"] > div > div:focus-within,
div[data-testid="stTextArea"] > div > div:focus-within {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px rgba(232,255,71,0.15) !important;
}
label[data-testid="stWidgetLabel"] > div > p {
    color: var(--subtext) !important;
    font-size: 12px !important;
    font-weight: 600 !important;
    letter-spacing: 1.5px !important;
    text-transform: uppercase !important;
}
input, textarea, select {
    color: var(--text) !important;
    background: transparent !important;
}

/* ── SLIDER ── */
div[data-testid="stSlider"] div[data-testid="stThumbValue"],
div[data-testid="stSlider"] .css-1inwz65 {
    color: var(--accent) !important;
}
div[data-testid="stSlider"] > div > div > div {
    background: var(--border) !important;
}

/* ── MULTISELECT ── */
div[data-testid="stMultiSelect"] span[data-baseweb="tag"] {
    background: var(--accent) !important;
    color: #000 !important;
    font-weight: 600 !important;
}

/* ── RADIO / CHECKBOX ── */
div[data-testid="stRadio"] label,
div[data-testid="stCheckbox"] label {
    color: var(--text) !important;
}

/* ── GENERATE BUTTON ── */
.stButton > button {
    background: var(--accent) !important;
    color: #000 !important;
    border: none !important;
    border-radius: 4px !important;
    font-family: 'Bebas Neue', sans-serif !important;
    font-size: 22px !important;
    letter-spacing: 3px !important;
    padding: 18px 60px !important;
    width: 100% !important;
    cursor: pointer !important;
    transition: all 0.2s ease !important;
    margin-top: 20px !important;
}
.stButton > button:hover {
    background: #f5ff7a !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 10px 40px rgba(232,255,71,0.3) !important;
}
.stButton > button:active { transform: translateY(0) !important; }

/* ── DIVIDER ── */
.fancy-divider {
    display: flex;
    align-items: center;
    gap: 16px;
    margin: 48px 0 32px;
}
.fancy-divider-line { flex: 1; height: 1px; background: var(--border); }
.fancy-divider-dot { width: 6px; height: 6px; background: var(--accent); border-radius: 50%; }

/* ── OUTPUT AREA ── */
.output-wrapper {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 40px 48px;
    margin: 0 80px 60px;
    position: relative;
}
.output-wrapper::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, var(--accent), var(--accent2));
    border-radius: 12px 12px 0 0;
}
.output-wrapper h1, .output-wrapper h2, .output-wrapper h3 {
    font-family: 'Bebas Neue', sans-serif !important;
    letter-spacing: 2px !important;
    color: var(--accent) !important;
}
.output-wrapper h2 { font-size: 28px !important; margin-top: 32px !important; }
.output-wrapper h3 { font-size: 20px !important; color: var(--text) !important; }
.output-wrapper p, .output-wrapper li {
    color: var(--subtext) !important;
    line-height: 1.8 !important;
}
.output-wrapper strong { color: var(--text) !important; }
.output-wrapper table {
    width: 100%;
    border-collapse: collapse;
    margin: 16px 0;
}
.output-wrapper th {
    background: var(--card) !important;
    color: var(--accent) !important;
    padding: 10px 14px;
    text-align: left;
    font-size: 11px;
    letter-spacing: 2px;
    text-transform: uppercase;
    border-bottom: 1px solid var(--border);
}
.output-wrapper td {
    padding: 10px 14px;
    border-bottom: 1px solid var(--border);
    color: var(--subtext);
}

/* ── STATS BAR ── */
.stats-row {
    display: flex;
    gap: 16px;
    margin: 32px 80px;
    flex-wrap: wrap;
}
.stat-card {
    flex: 1;
    min-width: 140px;
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 20px 24px;
    position: relative;
    overflow: hidden;
}
.stat-card::after {
    content: '';
    position: absolute;
    bottom: 0; left: 0; right: 0;
    height: 2px;
    background: var(--accent);
    transform: scaleX(0);
    transition: transform 0.3s;
}
.stat-card:hover::after { transform: scaleX(1); }
.stat-num {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 36px;
    color: var(--accent);
    line-height: 1;
}
.stat-label {
    font-size: 11px;
    color: var(--muted);
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-top: 6px;
}

/* ── PROGRESS INDICATOR ── */
.generating-box {
    background: var(--card);
    border: 1px solid var(--accent);
    border-radius: 8px;
    padding: 24px 32px;
    margin: 0 80px;
    display: flex;
    align-items: center;
    gap: 16px;
}
.pulse-dot {
    width: 12px; height: 12px;
    background: var(--accent);
    border-radius: 50%;
    animation: pulse 1.2s infinite;
    flex-shrink: 0;
}
@keyframes pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.4; transform: scale(0.7); }
}
</style>
""", unsafe_allow_html=True)

# ─── Hero Header ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-tag">⚡ AI-Powered · Научно базиран</div>
    <div class="hero-title">FIT<span>FORGE</span><br>AI ТРЕНЬОР</div>
    <div class="hero-sub">
        Персонализирана тренировъчна програма, хранителен план и стратегия за трансформация —
        създадена специално за теб с изкуствен интелект.
    </div>
</div>
""", unsafe_allow_html=True)

# ─── Form ──────────────────────────────────────────────────────────────────────
st.markdown('<div class="form-wrapper">', unsafe_allow_html=True)

with st.form("fitness_form"):

    # ── 1. ДАННИ ───────────────────────────────────────────────────────────────
    st.markdown("""
    <div class="section-label">
      <div class="section-label-icon">1</div>
      <div class="section-label-text">📊 ФИЗИЧЕСКИ ДАННИ</div>
    </div>""", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        age = st.number_input("Възраст (години)", min_value=14, max_value=80, value=28)
        height = st.number_input("Височина (см)", min_value=140, max_value=220, value=178)
    with c2:
        gender = st.selectbox("Пол", ["Мъж", "Жена", "Друго"])
        weight = st.number_input("Тегло (кг)", min_value=40.0, max_value=200.0, value=82.0, step=0.5)
    with c3:
        body_fat = st.number_input("% мазнини (0 = не знам)", min_value=0.0, max_value=60.0, value=0.0, step=0.5)
        experience = st.selectbox("Ниво на опит", ["Начинаещ", "Средно напреднал", "Напреднал"])

    c4, c5 = st.columns(2)
    with c4:
        daily_activity = st.selectbox("Физическа активност в ежедневието", [
            "Предимно седяща работа", "Леко активна (малко ходене)", "Умерено активна", "Много активна (физически труд)"
        ])
    with c5:
        injuries = st.text_input("Контузии / здравословни проблеми", placeholder="Болен гръб, колене — или напишете 'Няма'")

    st.markdown('<div class="fancy-divider"><div class="fancy-divider-line"></div><div class="fancy-divider-dot"></div><div class="fancy-divider-line"></div></div>', unsafe_allow_html=True)

    # ── 2. ЦЕЛИ ────────────────────────────────────────────────────────────────
    st.markdown("""
    <div class="section-label">
      <div class="section-label-icon">2</div>
      <div class="section-label-text">🎯 ЦЕЛИ</div>
    </div>""", unsafe_allow_html=True)

    c6, c7 = st.columns(2)
    with c6:
        main_goal = st.selectbox("Основна цел", [
            "Сваляне на мазнини", "Качване на мускулна маса", "Рекомпозиция (мускули + мазнини)", "Сила и мощ", "Издръжливост", "Общо оформяне"
        ])
        deadline = st.text_input("Срок", placeholder="пр. 3 месеца, за лятото…")
    with c7:
        zones = st.multiselect("Зони за подобрение", ["Корем / Талия", "Гърди", "Гръб", "Рамене", "Ръце (бицепс/трицепс)", "Глутеус", "Крака", "Цялостно"])

    st.markdown('<div class="fancy-divider"><div class="fancy-divider-line"></div><div class="fancy-divider-dot"></div><div class="fancy-divider-line"></div></div>', unsafe_allow_html=True)

    # ── 3. ТРЕНИРОВКИ ──────────────────────────────────────────────────────────
    st.markdown("""
    <div class="section-label">
      <div class="section-label-icon">3</div>
      <div class="section-label-text">🏋️ ТРЕНИРОВКИ</div>
    </div>""", unsafe_allow_html=True)

    c8, c9, c10 = st.columns(3)
    with c8:
        training_days = st.slider("Дни тренировки / седмица", 2, 7, 4)
        location = st.selectbox("Къде тренираш", ["Фитнес зала", "Вкъщи с оборудване", "Вкъщи без оборудване", "И двете"])
    with c9:
        equipment = st.multiselect("Налична екипировка", [
            "Свободни тежести (дъмбели)", "Щанга + тежести", "Лост / успоредки", "Машини (фитнес)", "Кабелни машини",
            "Kettlebell", "Съпротивителни ластици", "Пейка за преси", "Нищо (само тяло)"
        ])
    with c10:
        preferences = st.multiselect("Предпочитания", ["Тежести / Силова работа", "HIIT", "Кардио (бягане, колело)", "Функционален тренинг", "Кросфит стил", "Плуване", "Стречинг / Мобилност"])

    st.markdown('<div class="fancy-divider"><div class="fancy-divider-line"></div><div class="fancy-divider-dot"></div><div class="fancy-divider-line"></div></div>', unsafe_allow_html=True)

    # ── 4. ХРАНЕНЕ ─────────────────────────────────────────────────────────────
    st.markdown("""
    <div class="section-label">
      <div class="section-label-icon">4</div>
      <div class="section-label-text">🥗 ХРАНИТЕЛЕН ПЛАН</div>
    </div>""", unsafe_allow_html=True)

    c11, c12 = st.columns(2)
    with c11:
        meals_per_day = st.selectbox("Хранения на ден", ["2 (IF/интермитентно гладуване)", "3 (стандартно)", "4-5 (по-чести, по-малки)", "6+ (бодибилдинг стил)"])
        allergies = st.text_input("Алергии / ограничения", placeholder="пр. лактоза, глутен, вегетарианец…")
        liked_foods = st.text_area("Предпочитани храни", placeholder="пр. пиле, яйца, ориз, броколи…", height=80)
    with c12:
        disliked_foods = st.text_area("Нежелани храни", placeholder="пр. риба, черен дроб…", height=80)
        budget = st.selectbox("Бюджет за хранене", ["Нисък (икономичен)", "Среден", "Висок (не е ограничение)"])
        supplements_ok = st.radio("Приемаш ли добавки / ОК е да препоръчам?", ["Да", "Не, само храна"])

    st.markdown('<div class="fancy-divider"><div class="fancy-divider-line"></div><div class="fancy-divider-dot"></div><div class="fancy-divider-line"></div></div>', unsafe_allow_html=True)

    # ── 5. НАЧИН НА ЖИВОТ ──────────────────────────────────────────────────────
    st.markdown("""
    <div class="section-label">
      <div class="section-label-icon">5</div>
      <div class="section-label-text">😴 НАЧИН НА ЖИВОТ</div>
    </div>""", unsafe_allow_html=True)

    c13, c14, c15 = st.columns(3)
    with c13:
        sleep = st.slider("Сън (часове/нощ)", 4, 10, 7)
    with c14:
        stress = st.selectbox("Ниво на стрес", ["Нисък", "Среден", "Висок", "Много висок"])
    with c15:
        habits = st.multiselect("Допълнителни навици", ["Алкохол (умерено)", "Алкохол (редовно)", "Пушене", "Нощен труд / нередовен сън", "Никакви"])

    st.markdown("<br>", unsafe_allow_html=True)
    submitted = st.form_submit_button("⚡ ГЕНЕРИРАЙ МОЯТА ПРОГРАМА")

st.markdown('</div>', unsafe_allow_html=True)

# ─── Generate Plan ─────────────────────────────────────────────────────────────
if submitted:
    user_data = {
        "age": age, "gender": gender, "height": height, "weight": weight,
        "body_fat": body_fat if body_fat > 0 else "Неизвестно",
        "experience": experience, "daily_activity": daily_activity, "injuries": injuries or "Няма",
        "main_goal": main_goal, "deadline": deadline or "Не е посочен",
        "focus_zones": zones if zones else ["Цяло тяло"],
        "training_days": training_days, "location": location,
        "equipment": equipment if equipment else ["Стандартна фитнес зала"],
        "preferences": preferences if preferences else ["Тежести"],
        "meals_per_day": meals_per_day, "allergies": allergies or "Няма",
        "liked_foods": liked_foods or "Всичко", "disliked_foods": disliked_foods or "Няма",
        "budget": budget, "supplements_ok": supplements_ok,
        "sleep": sleep, "stress": stress,
        "habits": habits if habits else ["Никакви"],
    }

    prompt = f"""Ти си топ-ниво персонален треньор и нутриционист. Имаш следните данни за клиент:

{json.dumps(user_data, ensure_ascii=False, indent=2)}

Направи ПЪЛНА, ДЕТАЙЛНА и ПЕРСОНАЛИЗИРАНА програма. Форматирай в Markdown. Структурирай с тези секции:

## 1. 📊 АНАЛИЗ И КАЛОРИЕН ПРИЕМ
- Изчисли BMR (Mifflin-St Jeor), TDEE с нивото на активност
- Целеви калории (дефицит/излишък/поддържане спрямо целта)
- Обясни логиката

## 2. 🥩 МАКРОНУТРИЕНТИ
Таблица: Протеин / Въглехидрати / Мазнини — грамове и % от калориите.
Обясни защо тези проценти.

## 3. 🍽️ ПРИМЕРНО СЕДМИЧНО МЕНЮ
Пълно 7-дневно меню с:
- Закуска / Обяд / Вечеря / (Снаксове ако е приложимо)
- Приблизителни порции и калории за всяко хранене
Използвай САМО предпочитаните храни и ИЗБЯГВАЙ нежеланите.

## 4. 🏋️ ТРЕНИРОВЪЧНА ПРОГРАМА ({training_days} дни/седмица)
За всеки тренировъчен ден:
**Ден X — [Група мускули]**
| Упражнение | Серии | Повторения | Почивка | Бележки |
(Минимум 5-7 упражнения на ден, включи загрявка и охлаждане)

## 5. 📈 ПРОГРЕСИЯ И ПЕРИОДИЗАЦИЯ
- Как да увеличавам тежест/обем всяка седмица
- Месечна прогресия (4-седмичен цикъл)
- Кога да правя deload

## 6. 💤 ВЪЗСТАНОВЯВАНЕ И ДОБАВКИ
- Конкретни съвети за сън и стрес менажмент
- Препоръчани добавки (ако е одобрено: {supplements_ok}) с дозировки

## 7. 🧠 ЗАЩО ТОЗИ ПОДХОД
Кратко обяснение на стратегията — свърза я директно с данните на клиента.

Бъди МНОГО конкретен. Избягвай общи съвети. Всичко трябва да е адаптирано към тези точни данни."""

    # Generating indicator
    st.markdown("""
    <div class="generating-box">
        <div class="pulse-dot"></div>
        <div>
            <strong style="color:#f0f0f0">Анализирам данните ти...</strong><br>
            <span style="color:#555;font-size:13px">Изграждам персонализирана програма — може да отнеме 30-60 секунди</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    api_key = st.secrets.get("ANTHROPIC_API_KEY", None)
    if not api_key:
        st.error("⚠️ Липсва ANTHROPIC_API_KEY в Streamlit Secrets. Добави го в Settings → Secrets.")
        st.stop()
    client = anthropic.Anthropic(api_key=api_key)
    output_placeholder = st.empty()

    full_response = ""
    with client.messages.stream(
        model="claude-sonnet-4-20250514",
        max_tokens=8000,
        messages=[{"role": "user", "content": prompt}],
        system="Ти си елитен персонален треньор и нутриционист с 15+ години опит. Отговаряш само на български език. Пишеш детайлно, конкретно и научно обосновано. Никога не даваш общи съвети — всичко е адаптирано към конкретния клиент.",
    ) as stream:
        for text in stream.text_stream:
            full_response += text
            output_placeholder.markdown(
                f'<div class="output-wrapper">{full_response}</div>',
                unsafe_allow_html=True
            )

    # Stats bar after generation
    # Simple BMR calc for display
    if gender == "Мъж":
        bmr = 10 * weight + 6.25 * height - 5 * age + 5
    else:
        bmr = 10 * weight + 6.25 * height - 5 * age - 161

    activity_mult = {"Предимно седяща работа": 1.2, "Леко активна (малко ходене)": 1.375,
                     "Умерено активна": 1.55, "Много активна (физически труд)": 1.725}
    tdee = int(bmr * activity_mult.get(daily_activity, 1.375))

    if main_goal == "Сваляне на мазнини":
        target_cal = tdee - 400
        cal_label = "Дефицит"
    elif main_goal in ["Качване на мускулна маса", "Сила и мощ"]:
        target_cal = tdee + 300
        cal_label = "Излишък"
    else:
        target_cal = tdee
        cal_label = "Поддържане"

    bmi = round(weight / ((height / 100) ** 2), 1)
    protein_g = int(weight * 2.0)

    st.markdown(f"""
    <div class="stats-row">
        <div class="stat-card">
            <div class="stat-num">{tdee}</div>
            <div class="stat-label">TDEE (ккал/ден)</div>
        </div>
        <div class="stat-card">
            <div class="stat-num">{target_cal}</div>
            <div class="stat-label">Цел · {cal_label}</div>
        </div>
        <div class="stat-card">
            <div class="stat-num">{protein_g}г</div>
            <div class="stat-label">Протеин / ден</div>
        </div>
        <div class="stat-card">
            <div class="stat-num">{bmi}</div>
            <div class="stat-label">BMI</div>
        </div>
        <div class="stat-card">
            <div class="stat-num">{training_days}х</div>
            <div class="stat-label">Тренировки / сед.</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
