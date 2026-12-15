from libs import *
import style as s

st.set_page_config(page_title='Школы и округа', page_icon='🏫', layout='wide')
s.apply_style()


@st.cache_data
def load_data(path='data/schools.csv'):
    if os.path.exists(path):
        return pd.read_csv(path), False
    risk, _ = s.load_risk()
    df = risk[['id', 'year', 'school_num', 'district', 'subject']].rename(columns={'subject': 'subject_clean'})
    rng = np.random.default_rng(3)
    df['target'] = rng.choice([0, 1, 2], len(df), p=[.86, .09, .05]).astype(float)
    df.loc[df['year'] == df['year'].max(), 'target'] = np.nan
    return df, True


df, is_demo = load_data()
years = sorted(df['year'].unique())

s.header('Школы и округа')
f = s.filters_row(4)
with f[0]:
    district = s.select('Округ', s.options(df, 'district'), 's_district')
d = s.apply_filter(df, 'district', district)
with f[1]:
    school_f = s.select('Школа', s.options(d, 'school_num'), 's_school', fmt=lambda x: f'№{x}')
with f[2]:
    year = s.year_select(years, 's_year', default=df.dropna(subset=['target'])['year'].max())
with f[3]:
    subj = s.select('Предмет', s.options(df, 'subject_clean'), 's_subj')
with f[4]:
    s.reset_button(['s_district', 's_school', 's_year', 's_subj'])

base = s.apply_filter(df, 'subject_clean', subj)


def target_share(x, values):
    # доля учителей школы за год, у которых target входит в values (строки с пустым target не считаются)
    x = x.dropna(subset=['target']).drop_duplicates(['id', 'year', 'school_num'])
    return x.groupby(['school_num', 'year'])['target'].apply(lambda t: t.isin(values).mean())


# Прогноз модели: доля учителей с высоким риском ухода (верхние 20% по оценке риска)
risk, risk_demo = s.load_risk()
if subj != 'Все':
    risk = risk[risk['subject'].apply(lambda xs: subj in xs)]
high = risk.groupby(['school_num', 'year'])['risk_level'].apply(lambda t: (t == 'Высокий').mean())
n_teachers = risk.groupby(['school_num', 'year']).size()

left = target_share(base, [1])        # ушли из системы
moved = target_share(base, [2])       # перешли в другую школу
leave = target_share(base, [1, 2])    # всего ушли из школы
dist_of = df.drop_duplicates('school_num').set_index('school_num')['district']
schools = s.apply_filter(df, 'district', district)['school_num'].unique()
if school_f != 'Все':
    schools = [school_f]
table = pd.DataFrame({'school_num': schools})
table['district'] = table['school_num'].map(dist_of)
table['left'] = [left.get((sc, year), np.nan) for sc in table['school_num']]
table['moved'] = [moved.get((sc, year), np.nan) for sc in table['school_num']]
table['leave'] = [leave.get((sc, year), np.nan) for sc in table['school_num']]
table['high'] = [high.get((sc, year), np.nan) for sc in table['school_num']]
table['n'] = [n_teachers.get((sc, year), 0) for sc in table['school_num']]
table['district'] = table['district'].fillna('Нет данных')
# Школы меньше 10 учителей в конце списка: доля там скачет от одного человека
table['small'] = table['n'] < 10
table = table.sort_values(['small', 'high', 'leave'], ascending=[True, False, False], na_position='last')

known = sorted({y for _, y in leave.index})


def dyn(sc):
    dist = dist_of[sc]
    same = [x for x in dist_of.index if dist_of[x] == dist]
    sch = [leave.get((sc, y), np.nan) for y in known]
    avg = [np.nanmean([leave.get((x, y), np.nan) for x in same]) for y in known]
    y_card = year if year in known else known[-1]
    v_s, v_d = leave.get((sc, y_card), np.nan), avg[known.index(y_card)]
    diff = (v_s - v_d) * 100
    if np.isnan(diff):
        msg = s.note_html('нет данных')
    elif abs(diff) < 0.5:
        msg = s.note_html('На уровне среднего<br>по округу')
    elif diff > 0:
        msg = s.note_html(f'↑ Выше среднего по<br>округу на {diff:.0f} п. п.', s.RED)
    else:
        msg = s.note_html(f'↓ Ниже среднего по<br>округу на {abs(diff):.0f} п. п.', s.GREEN)
    svg = s.line_svg(known, sch, avg, f'школа №{sc}', f'среднее: {dist}')
    cards = s.big_card_html(f'Школа №{sc}', s.pct(v_s) if not np.isnan(v_s) else '—') + \
        s.big_card_html(f'Среднее<br>по округу', s.pct(v_d) if not np.isnan(v_d) else '—')
    return (f'<div class="stem-section" style="margin:6px 0 10px"><b>Динамика доли ушедших</b>'
            f'<span>Школа №{sc} и среднее по округу, % учителей</span></div>'
            f'<div class="stem-panel"><div class="stem-dyn"><div>{svg}</div>'
            f'<div><div class="cards">{cards}</div>{msg}</div></div></div>')


rail, main = st.columns([1, 13])
with rail:
    s.rail('Школы и округа')
with main:
    if table.empty:
        st.warning('По выбранным фильтрам нет школ.')
    else:
        rows = []
        for _, r in table.head(60).iterrows():
            # цвет строки — по доле учителей с высоким риском ухода (прогноз): <10% / 10–20% / >20%
            lvl = s.share_level(r['high']) if not np.isnan(r['high']) else ''
            mark = '⚠️ ' if lvl == 'Высокий' else '✓ ' if lvl == 'Низкий' else ''
            fmt = lambda v: s.pct(v) if not np.isnan(v) else '—'
            rows.append({'sch': f"Школа №{r['school_num']}", 'dist': r['district'], 'lvl': lvl, 'num': r['school_num'],
                         'high': mark + fmt(r['high']) if not np.isnan(r['high']) else '—',
                         'left': fmt(r['left']), 'moved': fmt(r['moved']), 'leave': fmt(r['leave'])})
        s.table(rows, [('sch', 'Школа', False), ('dist', 'Округ', False), ('high', 'Высокий риск (прогноз)', False),
                       ('left', 'Ушли из системы', False), ('moved', 'Перешли в другую школу', False),
                       ('leave', 'Уходы всего', False)],
                [1.4, 1.5, 1.6, 1.3, 1.6, 1.2], 'lvl', more=lambda r: dyn(r['num']), scroll=True, open_first=True)
        notes = []
        if table['small'].any():
            notes.append('школы, где меньше 10 учителей, — в конце списка')
        if year not in known:
            notes.append(f'уходы за {year} год появятся, когда будут данные за следующий год')
        if is_demo:
            notes.append('демо-данные: файл data/schools.csv ещё не создан')
        s.caption('; '.join(notes))

s.footer('Руководитель департамента', 'tie')
