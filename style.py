
from libs import *

BAR = '#b0c9ff'
PANEL = '#f0f5ff'
TEXT = '#8696b7'
FILTER = '#b7bbc4'
BORDER = '#aab7d0'
RED, RED_BG = '#ff6677', '#ffe8e8'
YELLOW, YELLOW_BG = '#c9a446', '#fff7ce'
GREEN, GREEN_BG = '#629660', '#e1ffdc'
PERIOD = '2022–2024'

LEVEL_COLORS = {
    'Высокий': (RED, RED_BG),
    'Средний': (YELLOW, YELLOW_BG),
    'Низкий': (GREEN, GREEN_BG),
}

_SVG = ('<svg viewBox="0 0 24 24" width="{w}" height="{w}" fill="none" stroke="{c}" stroke-width="1.3" '
        'stroke-linecap="round" stroke-linejoin="round">{p}</svg>')
ICONS = {
    'cap': '<path d="M2 9.5 12 5l10 4.5-10 4.5z"/><path d="M6 11.5v4.5c3.5 2.5 8.5 2.5 12 0v-4.5"/>',
    'tie': '<path d="M10.4 2.5h3.2l-.9 2.6 2.6 12.4L12 21.5l-3.3-4 2.6-12.4z"/><path d="M11.3 5.1h1.4"/>',
    'grid': ('<rect x="3" y="3" width="18" height="18" rx="1.5"/>'
             '<path d="M3 7.5h18M3 12h18M3 16.5h18M7.5 3v18M12 3v18M16.5 3v18"/>'),
    'bars': ('<rect x="4" y="13" width="3.2" height="7" rx=".6"/><rect x="10.4" y="9" width="3.2" height="11" rx=".6"/>'
             '<rect x="16.8" y="4" width="3.2" height="16" rx=".6"/>'),
    'people': ('<circle cx="12" cy="8" r="3"/><path d="M6.5 20v-2.5a5.5 5.5 0 0 1 11 0V20"/><circle cx="5" cy="9.5" r="2"/>'
               '<path d="M2 18v-1.5A3.5 3.5 0 0 1 5 13"/><circle cx="19" cy="9.5" r="2"/><path d="M22 18v-1.5a3.5 3.5 0 0 0-3-3.5"/>'),
    'warn': '<path d="M12 3 2 20.5h20z"/><path d="M12 9.5v5.5M12 17.6v.4"/>',
    'info': '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.6v.4"/>',
}

RAIL = [
    ('cap', 'Риск ухода', '/Риск_ухода'),
    ('cap', 'Распределение обязанностей', '/Нагрузка'),
    ('tie', 'Школы и округа', '/Школы'),
    ('grid', 'Предметы и возраст', '/Предметы_и_возраст'),
    ('grid', 'Нагрузка и риск ухода', '/Нагрузка_и_риск'),
]


CHEV = ('<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="white" stroke-width="2.4" '
        'stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg>')


def icon(name, color='white', size=40):
    return _SVG.format(w=size, c=color, p=ICONS[name])


CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&display=swap');
html, body, [class*="st-"], .stMarkdown, p, div, span, label, input {{font-family: 'Montserrat', sans-serif;}}
[data-testid="stIconMaterial"] {{font-family: 'Material Symbols Rounded' !important;}}
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="stSidebarNav"],
header[data-testid="stHeader"], [data-testid="stToolbar"], footer {{display: none !important;}}
.block-container {{padding: 1.5rem 1.5rem 2rem; max-width: 1280px;}}
.stApp {{background: white;}}
p, label, .stMarkdown {{color: {TEXT};}}
[data-testid="stVerticalBlock"] {{gap: 0.75rem;}}

.stem-bar {{background: {BAR}; border-radius: 12px; padding: 8px; margin-bottom: 16px;
           display: flex; justify-content: space-between; align-items: center; gap: 10px;}}
.stem-chip {{background: {PANEL}; border-radius: 6px; padding: 4px 22px;
            color: {TEXT}; font-weight: 600; font-size: 28px; display: flex; align-items: center;}}
.stem-chip.icon {{padding: 4px 6px;}}

.stem-rail {{display: flex; flex-direction: column; gap: 26px; padding-top: 40px; align-items: center;}}
.stem-rail a {{width: 66px; height: 66px; border-radius: 9px; background: {BAR};
              display: flex; align-items: center; justify-content: center; text-decoration: none; transition: background .15s;}}
.stem-rail a:hover {{background: #9db3e6;}}
.stem-rail a.active {{background: {TEXT};}}

.stem-card {{background: {PANEL}; border-radius: 8px; padding: 18px 16px; height: 148px; margin-bottom: 16px;
            display: flex; gap: 14px; align-items: center;}}
.stem-card .lbl {{color: {TEXT}; font-size: 14px; line-height: 1.3;}}
.stem-card .val {{color: {TEXT}; font-size: 38px; font-weight: 700; margin-top: 4px; line-height: 1.1;}}
.stem-info {{background: {PANEL}; border-radius: 8px; padding: 14px 16px; height: 148px; overflow: hidden; margin-bottom: 16px;}}
.stem-info .ttl {{color: {TEXT}; font-size: 15px; font-weight: 700; display: flex; gap: 8px; align-items: center;}}
.stem-info .txt {{color: {TEXT}; font-size: 11.5px; line-height: 1.45; margin-top: 6px;}}
.stem-big {{background: {BAR}; border-radius: 6px; padding: 10px; text-align: center; color: white; min-height: 86px;
           display: flex; flex-direction: column; justify-content: center;}}
.stem-big .lbl {{font-size: 13px; line-height: 1.2;}}
.stem-big .val {{font-size: 30px; font-weight: 600; margin-top: 4px;}}

.stem-table {{display: flex; flex-direction: column; gap: 7px;}}
.stem-scroll {{max-height: 470px; overflow-y: auto; display: flex; flex-direction: column; gap: 7px;}}
.stem-row {{display: grid; align-items: center; border-radius: 5px; padding: 0 10px 0 26px;
           min-height: 38px; color: {TEXT}; font-size: 16px;}}
.stem-row.head {{background: {PANEL}; min-height: 40px; font-size: 14px; line-height: 1.25; font-weight: 500;}}
.stem-row .c {{text-align: center;}}
.stem-row .lvl {{font-weight: 500;}}
.stem-table details summary {{list-style: none; cursor: pointer;}}
.stem-table details summary::-webkit-details-marker {{display: none;}}
.stem-chev {{width: 22px; height: 22px; border-radius: 4px; background: {TEXT}; color: white;
            font-size: 11px; display: flex; align-items: center; justify-content: center; justify-self: end;
            transition: background .15s;}}
.stem-table details[open] .stem-chev {{background: {BAR};}}
.stem-table details.pop {{position: relative;}}
.stem-table details.pop[open] {{z-index: 5;}}
.stem-table details.pop .stem-more {{position: absolute; right: 40px; top: 34px; padding: 0; margin: 0;}}
.stem-more {{padding: 8px 26px 12px; font-size: 13px; color: {TEXT}; border-radius: 0 0 5px 5px; margin-top: -4px;}}

.stem-factors {{background: {PANEL}; border: 1px solid {BAR}; border-radius: 6px; padding: 12px 16px;
               width: 300px; margin-left: auto; font-size: 13px;}}
.stem-factors .ttl {{font-size: 15px; font-weight: 500; margin-bottom: 10px;}}
.stem-factors .f {{display: flex; justify-content: space-between; margin: 7px 0; font-size: 12px;}}

.stem-panel {{background: {PANEL}; border: 1px solid {BORDER}; border-radius: 8px; padding: 14px 18px;}}
.stem-dyn {{display: grid; grid-template-columns: 1.9fr 1fr; gap: 20px; align-items: center;}}
.stem-dyn .cards {{display: grid; grid-template-columns: 1fr 1fr; gap: 14px;}}

.stem-section {{background: {PANEL}; border-radius: 6px; padding: 9px 22px; margin-top: 4px;
               display: flex; justify-content: space-between; color: {TEXT}; font-size: 16px;}}
.stem-section b {{font-weight: 600;}}
.stem-note {{text-align: center; font-weight: 600; font-size: 15px; margin-top: 14px; line-height: 1.35;}}
.stem-caption {{color: {TEXT}; font-size: 12.5px; text-align: right; margin-top: 4px;}}
.stem-sub {{color: {TEXT}; font-size: 16px; margin: 2px 0 6px;}}

.stem-heat {{display: grid; gap: 10px 30px; align-items: center;}}
.stem-heat .h {{background: {PANEL}; color: {TEXT}; font-weight: 600; font-size: 15px; padding: 9px 0; text-align: center;}}
.stem-heat .s {{color: {TEXT}; font-size: 16px; font-weight: 500;}}
.stem-heat .cell {{border-radius: 6px; height: 64px; display: flex; flex-direction: column; justify-content: center;
                  text-align: center; font-size: 13.5px; line-height: 1.3;}}
.stem-heat .cell b {{font-size: 16px;}}
.stem-legend {{height: 18px; border-radius: 4px; background: linear-gradient(90deg, {PANEL}, {TEXT}); margin-top: 6px;}}
.stem-legend-lbl {{display: flex; justify-content: space-between; color: {TEXT}; font-size: 14px;}}

.stem-grp {{display: grid; grid-template-columns: 1.5fr 1fr 1.3fr; padding: 0 20px; align-items: center; color: {TEXT};}}
.stem-grp.head {{font-size: 13.5px; padding-top: 6px; padding-bottom: 6px;}}
.stem-grp.row {{background: {PANEL}; border-radius: 5px; min-height: 58px; font-size: 17px; margin-bottom: 26px;}}

.stSelectbox div[data-baseweb="select"] > div, .stSelectbox [role="group"] {{background-color: {FILTER} !important;
    border: none !important; border-radius: 6px !important; min-height: 40px;}}
.stSelectbox div[data-baseweb="select"] * {{color: white !important; fill: white !important;}}
.stSelectbox [role="group"] input {{color: white !important; -webkit-text-fill-color: white; font-size: 15px;}}
.stSelectbox [role="group"] button {{background-color: {PANEL} !important; border-radius: 4px; margin: 6px;
    width: 26px; height: 26px; min-width: 26px;}}
.stSelectbox [role="group"] button svg {{color: {TEXT} !important;}}
.stButton button {{background-color: {TEXT} !important; color: white !important; border: none !important;
    width: 40px; height: 40px; min-height: 40px; border-radius: 6px;}}
.stButton button p {{color: white !important; font-size: 20px;}}
.stButton button:hover {{background-color: #6f80a3 !important;}}
[data-testid="stPlotlyChart"] {{background: {PANEL}; border: 1px solid {BORDER}; border-radius: 8px; padding: 6px;}}
[data-testid="stExpander"] details {{border: 1px solid {BORDER}; border-radius: 8px;}}
</style>
"""


def apply_style():
    st.markdown(CSS, unsafe_allow_html=True)


def header(title, period=PERIOD):
    st.markdown(f'<div class="stem-bar"><span class="stem-chip">{title}</span>'
                f'<span class="stem-chip">{period}</span></div>', unsafe_allow_html=True)


def footer(role, role_icon, extra=''):
    right = f'<span class="stem-chip">{extra}</span>' if extra else ''
    st.markdown(f'<div class="stem-bar" style="margin-top:14px"><span style="display:flex;gap:10px">'
                f'<span class="stem-chip icon">{icon(role_icon, TEXT, 38)}</span>'
                f'<span class="stem-chip">{role}</span></span>{right}</div>', unsafe_allow_html=True)


# Какие страницы видит каждая роль (требования ДЗ 3)
ROLE_PAGES = {
    'director': ['Риск ухода', 'Распределение обязанностей'],
    'department': ['Школы и округа'],
    'analyst': ['Предметы и возраст', 'Нагрузка и риск ухода'],
}


def _keep_params():
    # Роль и школа передаются через адрес страницы, чтобы не терялись при переходах
    params = {k: st.query_params[k] for k in ('role', 'school') if k in st.query_params}
    return ('?' + '&'.join(f'{k}={v}' for k, v in params.items())) if params else ''


def rail(active):
    allowed = ROLE_PAGES.get(st.query_params.get('role'))
    q = _keep_params()
    items = ''.join(f'<a class="{"active" if title == active else ""}" href="{href}{q}" target="_self" title="{title}">'
                    f'{icon(name)}</a>' for name, title, href in RAIL if allowed is None or title in allowed)
    items += f'<a href="/" target="_self" title="Сменить роль">{icon("people")}</a>'
    st.markdown(f'<div class="stem-rail">{items}</div>', unsafe_allow_html=True)


def filters_row(n, widths=None):
    return st.columns((widths or [1] * n) + [0.22], vertical_alignment='center')


def select(label, options, key, fmt=str):
    return st.selectbox(label, options, key=key, label_visibility='collapsed',
                        format_func=lambda x: label if x == 'Все' else f'{label}: {fmt(x)}')


def year_select(years, key, default=None):
    years = sorted(years, reverse=True)
    return st.selectbox('Год', years, key=key, label_visibility='collapsed',
                        index=years.index(default) if default in years else 0,
                        format_func=lambda y: f'Год: {y}')


def reset_button(keys):
    def _reset():
        for k in keys:
            st.session_state.pop(k, None)
    st.button('✕', on_click=_reset, help='Сбросить фильтры')


def card(label, value, icon_name, color=TEXT, icon_color=BAR):
    st.markdown(f'<div class="stem-card"><div>{icon(icon_name, icon_color, 44)}</div>'
                f'<div><div class="lbl">{label}</div><div class="val" style="color:{color}">{value}</div></div></div>',
                unsafe_allow_html=True)


def info_card(title, text):
    st.markdown(f'<div class="stem-info"><div class="ttl">{icon("info", BAR, 20)} {title}</div>'
                f'<div class="txt">{text}</div></div>', unsafe_allow_html=True)


def big_card_html(label, value):
    return f'<div class="stem-big"><div class="lbl">{label}</div><div class="val">{value}</div></div>'


def section(title, note=''):
    st.markdown(f'<div class="stem-section"><b>{title}</b><span>{note}</span></div>', unsafe_allow_html=True)


def note_html(text, color=TEXT):
    return f'<div class="stem-note" style="color:{color}">{text}</div>'


def caption(text):
    st.markdown(f'<div class="stem-caption">{text}</div>', unsafe_allow_html=True)


def pct(v, digits=0):
    return f'{v * 100:.{digits}f}%'.replace('.', ',')


def risk_level(p):
    return 'Высокий' if p > 0.66 else 'Средний' if p >= 0.33 else 'Низкий'


def share_level(share):
    return 'Низкий' if share < .10 else 'Средний' if share <= .20 else 'Высокий'


def table(rows, columns, widths, level_key, colored=(), more=None, scroll=False, open_first=False, popup=False):
    grid = ' '.join(f'{w}fr' for w in widths) + ' 34px'
    head = ''.join(f'<div class="{"c" if cen else ""}">{t}</div>' for _, t, cen in columns)
    out = []
    for i, r in enumerate(rows):
        fg, bg = LEVEL_COLORS.get(r[level_key], (TEXT, PANEL))
        cells = ''.join(
            f'<div class="{"c " if cen else ""}{"lvl" if k in colored else ""}" '
            f'style="{f"color:{fg}" if k in colored else ""}">{r[k]}</div>'
            for k, _, cen in columns)
        row = (f'<div class="stem-row" style="grid-template-columns:{grid};background:{bg}">'
               f'{cells}<div class="stem-chev">{CHEV}</div></div>')
        extra = more(r) if more else ''
        if extra:
            op = ' open' if open_first and i == 0 else ''
            pop = ' class="pop"' if popup else ''
            out.append(f'<details{pop}{op}><summary>{row}</summary><div class="stem-more">{extra}</div></details>')
        else:
            out.append(row)
    rows_html = ''.join(out)
    if scroll:
        rows_html = f'<div class="stem-scroll">{rows_html}</div>'
    st.markdown(f'<div class="stem-table"><div class="stem-row head" style="grid-template-columns:{grid}">'
                f'{head}<div></div></div>{rows_html}</div>', unsafe_allow_html=True)


def factors_html(factors):
    lines = ''.join(
        f'<div class="f"><span>{i}. {html.escape(name)}</span>'
        f'<span style="color:{RED if sign > 0 else GREEN}">{"повышает ↑" if sign > 0 else "понижает ↓"}</span></div>'
        for i, (name, sign) in enumerate(factors, 1))
    return f'<div class="stem-factors"><div class="ttl">ТОП-3 фактора</div>{lines}</div>'


def line_svg(years, school, district, school_label, district_label):
    w, h, l, r, t, b = 560, 190, 54, 20, 12, 50
    vals = [v for v in list(school) + list(district) if not np.isnan(v)]
    top = max(0.1, np.ceil(max(vals) * 10 + 0.5) / 10) if vals else 0.3
    ticks = np.arange(0, top + 1e-9, 0.1)
    x = {y: l + (w - l - r) * (i / max(1, len(years) - 1)) for i, y in enumerate(years)}
    yy = lambda v: t + (h - t - b) * (1 - v / top)
    parts = [f'<line x1="{l}" x2="{w - r}" y1="{yy(v):.1f}" y2="{yy(v):.1f}" stroke="{BORDER}" stroke-width="1"/>'
             f'<text x="{l - 12}" y="{yy(v) + 5:.1f}" text-anchor="end" font-size="14" fill="{TEXT}">{v * 100:.0f}%</text>'
             for v in ticks]
    parts += [f'<text x="{x[y]:.1f}" y="{h - b + 24}" text-anchor="middle" font-size="14" fill="{TEXT}">{y}</text>'
              for y in years]

    def path(vals, **kw):
        pts = [(x[y], yy(v)) for y, v in zip(years, vals) if not np.isnan(v)]
        d = ' '.join(f'{"M" if i == 0 else "L"}{a:.1f},{b_:.1f}' for i, (a, b_) in enumerate(pts))
        attrs = ' '.join(f'{k.replace("_", "-")}="{v}"' for k, v in kw.items())
        dots = ''.join(f'<circle cx="{a:.1f}" cy="{b_:.1f}" r="4.5" fill="{TEXT}"/>' for a, b_ in pts) if kw.get('stroke') == TEXT else ''
        return f'<path d="{d}" fill="none" {attrs}/>{dots}'

    parts.append(path(list(district), stroke='#222', stroke_width=1.3, stroke_dasharray='2 3'))
    parts.append(path(list(school), stroke=TEXT, stroke_width=2.5))
    ly = h - 8
    parts.append(f'<line x1="{l + 20}" x2="{l + 44}" y1="{ly - 5}" y2="{ly - 5}" stroke="{TEXT}" stroke-width="2.5"/>'
                 f'<text x="{l + 50}" y="{ly}" font-size="13" fill="{TEXT}">– {html.escape(school_label)}</text>'
                 f'<line x1="{l + 230}" x2="{l + 254}" y1="{ly - 5}" y2="{ly - 5}" stroke="#222" stroke-dasharray="2 3"/>'
                 f'<text x="{l + 260}" y="{ly}" font-size="13" fill="{TEXT}">– {html.escape(district_label)}</text>')
    return f'<svg viewBox="0 0 {w} {h}" width="100%">{"".join(parts)}</svg>'


def to_list(v):
    if isinstance(v, list):
        return [str(x) for x in v]
    if isinstance(v, str) and v.startswith('['):
        v = re.sub(r'np\.\w+\((.*?)\)(?=, |\])', r'\1', v)
        return [str(x) for x in ast.literal_eval(v)]
    if pd.isna(v):
        return []
    return [str(v)]


FACTORS = [('Высокая нагрузка', 1), ('Небольшой период работы', 1), ('Высшая категория', -1),
           ('Классное руководство', 1), ('Возраст 60+', 1), ('Регулярное ПК', -1), ('Большой стаж в школе', -1)]
DISTRICTS = ['Северо-Восточный округ', 'Южный округ', 'Западный округ', 'Центральный округ']
SUBJECTS = ['математика', 'русский язык', 'физика', 'иностранный язык (английский)', 'информатика', 'история', 'биология']


@st.cache_data
def load_risk(path='data/risk.csv'):
    if os.path.exists(path):
        df = pd.read_csv(path, dtype={'id': str})
        df['parallels'] = df['parallels'].apply(to_list)
        df['subject'] = df['subject'].apply(to_list)
        return df, False
    rng = np.random.default_rng(7)
    rows = []
    schools = {n: DISTRICTS[i % 4] for i, n in enumerate([100, 14, 7, 3, 15, 21, 46, 218, 418, 12, 55, 64])}
    for i in range(900):
        school = rng.choice(list(schools))
        age = int(rng.integers(23, 70))
        subj = rng.choice(SUBJECTS, p=[.2, .2, .1, .18, .1, .12, .1])
        sex = 'Женский' if rng.random() < .8 else 'Мужской'
        pos = 'учитель ' + {'математика': 'математики', 'русский язык': 'русского языка', 'физика': 'физики',
                            'иностранный язык (английский)': 'английского языка', 'информатика': 'информатики',
                            'история': 'истории', 'биология': 'биологии'}[subj]
        base_load = rng.integers(1, 9)
        for year in (2022, 2023, 2024):
            load = int(np.clip(base_load + rng.integers(-1, 2), 1, 10))
            z = -2.6 + 0.38 * load + (0.9 if age >= 60 else 0) + (0.5 if age < 30 else 0) + rng.normal(0, .7)
            p = float(1 / (1 + np.exp(-z)))
            pick = rng.choice(range(1, len(FACTORS)), 3, replace=False)
            if load >= 6:
                pick[0] = 0
            f = [FACTORS[j] for j in pick]
            rows.append({'id': f'id{i:04d}', 'year': year, 'school_num': school, 'district': schools[school],
                         'subject': subj, 'parallels': sorted(rng.choice(range(1, 12), rng.integers(1, 5), replace=False).tolist()),
                         'main_position_clean': pos, 'sex': sex, 'age': age + (year - 2022),
                         'workload_index': load, 'probability': p,
                         'factor_1': f[0][0], 'sign_1': f[0][1], 'factor_2': f[1][0], 'sign_2': f[1][1],
                         'factor_3': f[2][0], 'sign_3': f[2][1]})
    df = pd.DataFrame(rows)
    df['parallels'] = df['parallels'].apply(lambda xs: [str(x) for x in xs])
    df['subject'] = df['subject'].apply(to_list)
    # Только демонстрационный набор: квантильные уровни риска внутри каждого года.
    df['risk_level'] = 'Низкий'
    for yr, idx in df.groupby('year').groups.items():
        ranks = df.loc[idx, 'probability'].rank(method='first', pct=True)
        df.loc[idx, 'risk_level'] = np.select(
            [ranks > 0.8, ranks > 0.5], ['Высокий', 'Средний'], default='Низкий'
        )
    return df, True


def options(df, col):
    if col not in df:
        return ['Все']
    if df[col].apply(lambda v: isinstance(v, list)).any():
        vals = sorted({x for v in df[col] for x in v}, key=lambda x: (int(x), x) if x.isdigit() else (99, x))
    else:
        vals = sorted(df[col].dropna().unique().tolist(), key=lambda x: (str(type(x)), x))
    return ['Все'] + vals


def apply_filter(df, col, value):
    if value == 'Все' or col not in df:
        return df
    if df[col].apply(lambda v: isinstance(v, list)).any():
        return df[df[col].apply(lambda xs: str(value) in xs)]
    return df[df[col] == value]


def plotly_layout(fig, height=360):
    fig.update_layout(height=height, plot_bgcolor=PANEL, paper_bgcolor=PANEL,
                      font=dict(color=TEXT, size=13, family='Montserrat, sans-serif'),
                      margin=dict(l=10, r=10, t=20, b=10), legend=dict(orientation='h', y=-0.18, x=0))
    fig.update_xaxes(gridcolor=BORDER, zeroline=False, showline=False)
    fig.update_yaxes(gridcolor=BORDER, zeroline=False, showline=False)
    return fig
