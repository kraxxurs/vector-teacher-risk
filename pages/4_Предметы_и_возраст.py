from libs import *
import style as s

st.set_page_config(page_title='Предметы и возраст', page_icon='📊', layout='wide')
s.apply_style()

df, is_demo = s.load_risk()
AGES = [('До 35', 0, 35), ('35-50', 35, 50), ('50-60', 50, 60), ('60+', 60, 200)]

s.header('Предметы и возраст')
f = s.filters_row(4)
with f[0]:
    district = s.select('Округ', s.options(df, 'district'), 'a_district')
with f[1]:
    year = s.year_select(df['year'].unique(), 'a_year')
with f[2]:
    par = s.select('Параллель', s.options(df, 'parallels'), 'a_par')
with f[3]:
    sex = s.select('Пол', s.options(df, 'sex'), 'a_sex')
with f[4]:
    s.reset_button(['a_district', 'a_year', 'a_par', 'a_sex'])

d = df[df['year'] == year]
for col, val in [('district', district), ('parallels', par), ('sex', sex)]:
    d = s.apply_filter(d, col, val)
d = d.assign(high=d['risk_level'] == 'Высокий',
             age_group=pd.cut(d['age'], [a for _, a, _ in AGES] + [200], right=False, labels=[n for n, _, _ in AGES]))


def mix(share, vmax=.6):
    k = min(max(share / vmax, 0), 1)
    a, b = np.array([0xf0, 0xf5, 0xff]), np.array([0x86, 0x96, 0xb7])
    rgb = (a + (b - a) * k).astype(int)
    return '#%02x%02x%02x' % tuple(rgb), ('white' if k > .55 else s.TEXT)


rail, main = st.columns([1, 13])
with rail:
    s.rail('Предметы и возраст')
with main:
    subjects = d['subject'].explode().value_counts().head(5).index.tolist()
    cols = '1.3fr ' + ' '.join(['1fr'] * len(AGES))
    cells = ['<div class="h" style="text-align:left;padding-left:30px">Предмет</div>'] + \
            [f'<div class="h">{n}</div>' for n, _, _ in AGES]
    for subj in subjects:
        cells.append(f'<div class="s" style="padding-left:30px">{subj.capitalize()}</div>')
        for n, _, _ in AGES:
            g = d[d['subject'].apply(lambda xs: subj in xs) & (d['age_group'] == n)]
            if len(g) < 5:
                cells.append(f'<div class="cell" style="background:{s.PANEL};color:{s.TEXT}">мало данных<br>{len(g)} уч.</div>')
            else:
                bg, fg = mix(g['high'].mean())
                cells.append(f'<div class="cell" style="background:{bg};color:{fg}"><b>{s.pct(g["high"].mean())}</b>{len(g)} уч.</div>')
    st.markdown(f'<div class="stem-heat" style="grid-template-columns:{cols}">{"".join(cells)}</div>'
                f'<div style="margin-left:9%"><div class="stem-legend"></div>'
                f'<div class="stem-legend-lbl"><span>0%</span><span>30%</span><span>60%</span></div></div>',
                unsafe_allow_html=True)
    s.caption(('демо-данные: высокий риск — заглушка, пока нет data/risk.csv; ' if is_demo else '')
              + 'в ячейке доля учителей с высоким риском ухода; группы меньше 5 учителей не показываются')

s.footer('Аналитик', 'grid')
