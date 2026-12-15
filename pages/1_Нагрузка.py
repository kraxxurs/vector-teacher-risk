from libs import *
import style as s

st.set_page_config(page_title='Распределение обязанностей', page_icon='🎓', layout='wide')
s.apply_style()

COLS = {
    'school': 'school_num',
    'position': 'main_position_clean',
    'subjects': 'subjects',
    'parallels': 'parallels',
    'n_subjects': 'subject_count',
    'n_parallels': 'parallel_count',
    'class_manager': 'is_class_teacher',
    'preprof': 'preprof_classes',
    'index': 'workload_index',
    'experience': 'experience_age_pedagogic',
}
c = COLS


@st.cache_data
def load_data(path='data/workload.csv'):
    if os.path.exists(path):
        df, demo = pd.read_csv(path), False
    else:
        rng = np.random.default_rng(0)
        n = 600
        df = pd.DataFrame({'id': [f'id{i:04d}' for i in range(n)], 'year': rng.choice([2022, 2023, 2024], n),
                           'school_num': rng.choice([100, 14, 7], n)})
        df['subjects'] = [sorted(rng.choice(s.SUBJECTS, rng.integers(1, 4), replace=False).tolist()) for _ in range(n)]
        df['parallels'] = [sorted(rng.choice(range(1, 12), rng.integers(1, 6), replace=False).tolist()) for _ in range(n)]
        df['is_class_teacher'] = rng.integers(0, 2, n)
        df['main_position_clean'] = ['учитель ' + {'математика': 'математики', 'русский язык': 'русского языка',
                                                   'физика': 'физики', 'иностранный язык (английский)': 'английского языка',
                                                   'информатика': 'информатики', 'история': 'истории',
                                                   'биология': 'биологии'}[x[0]] for x in df['subjects']]
        df['preprof_classes'] = rng.choice(['Нет', 'Нет', 'Нет', 'IT', 'инж.', 'мед.'], n)
        df['experience_age_pedagogic'] = rng.integers(0, 40, n)
        demo = True
    for k in ['subjects', 'parallels']:
        df[c[k]] = df[c[k]].apply(s.to_list)
    if c['n_subjects'] not in df:
        df[c['n_subjects']] = df[c['subjects']].apply(len)
    if c['n_parallels'] not in df:
        df[c['n_parallels']] = df[c['parallels']].apply(len)
    if c['index'] not in df:
        df[c['index']] = df[c['n_subjects']] + df[c['n_parallels']] + 2 * df[c['class_manager']]
    return df, demo


df, is_demo = load_data()
d = df[df['year'] == df['year'].max()]
school = None
if c['school'] in d:
    school = st.query_params.get('school', d[c['school']].value_counts().idxmax())
    school = type(d[c['school']].iloc[0])(school)
    d = d[d[c['school']] == school]
d = d.copy()
d['cm'] = d[c['class_manager']].map({1: 'Да', 0: 'Нет'})
d['pp'] = d[c['preprof']].fillna('Нет') if c['preprof'] in d else 'нет данных'

s.header('Распределение обязанностей')
f = s.filters_row(4, [1, 1, 1.35, 1.35])
with f[0]:
    par = s.select('Параллель', s.options(d, c['parallels']), 'w_par')
with f[1]:
    subj = s.select('Предмет', s.options(d, c['subjects']), 'w_subj')
with f[2]:
    pos = s.select('Основная должность', s.options(d, c['position']), 'w_pos')
with f[3]:
    cm = s.select('Классное руководство', ['Все', 'Да', 'Нет'], 'w_cm')
with f[4]:
    s.reset_button(['w_par', 'w_subj', 'w_pos', 'w_cm'])

for col, val in [(c['parallels'], par), (c['subjects'], subj), (c['position'], pos), ('cm', cm)]:
    d = s.apply_filter(d, col, val)

rail, main = st.columns([1, 13])
with rail:
    s.rail('Распределение обязанностей')
with main:
    if d.empty:
        st.warning('По выбранным фильтрам нет учителей.')
    else:
        med = d[c['index']].median()
        p25, p75 = d[c['index']].quantile([.25, .75])
        n_high = int((d[c['index']] > p75).sum())

        k1, k2, k3, k4 = st.columns(4)
        with k1:
            s.card('Всего учителей<br>в выборке', f'{len(d):,}'.replace(',', ' '), 'people')
        with k2:
            s.card('Медианный индекс<br>обязанностей', f'{med:g}'.replace('.', ','), 'bars')
        with k3:
            s.card('Учителей выше<br>75-го перцентиля', f'{n_high} ({n_high / len(d):.0%})', 'warn', s.RED, s.RED)
        with k4:
            s.info_card('Индекс обязанностей',
                        'Число уникальных пар «предмет + параллель» + 2 балла за классное руководство. '
                        'Формула предварительная.')

        t = d.sort_values(c['index'], ascending=False).assign(
            lvl=lambda x: np.select([x[c['index']] > p75, x[c['index']] <= p25], ['Высокий', 'Низкий'], 'Средний'))
        rows = [{'id': r['id'], 'n_s': r[c['n_subjects']], 'n_p': r[c['n_parallels']], 'cm': r['cm'],
                 'pp': r['pp'] if r['pp'] in ('Нет', 'нет данных') else f"Да ({r['pp']})",
                 'idx': f"{r[c['index']]:g}".replace('.', ','), 'lvl': r['lvl'],
                 'subj': ', '.join(r[c['subjects']]), 'par': ', '.join(r[c['parallels']])}
                for _, r in t.head(300).iterrows()]
        s.table(rows,
                [('id', 'Учитель', False), ('n_s', 'Предметов<br>(кол-во)', True), ('n_p', 'Параллелей<br>(кол-во)', True),
                 ('cm', 'Классное<br>руководство', True),
                 ('idx', 'Индекс<br>обязанностей', True), ('lvl', 'Уровень', True)],
                [2.2, 1.3, 1.3, 1.5, 1.5, 1.4], 'lvl', colored=('lvl',),
                more=lambda r: f"<b>Предметы:</b> {r['subj']}<br><b>Параллели:</b> {r['par']}", scroll=True)
        s.caption(('демо-данные: файл data/workload.csv ещё не создан; ' if is_demo else '')
                  + f'учителей: {len(t)}' + (', показаны 300 с самым высоким индексом' if len(t) > 300 else ''))

        with st.expander('Графики нагрузки'):
            top = t.assign(группа=lambda x: np.where(x[c['index']] > p75, 'выше 75-го перцентиля', 'остальные'))
            fig1 = px.bar(top, x='id', y=c['index'], color='группа',
                          color_discrete_map={'выше 75-го перцентиля': s.RED, 'остальные': s.BAR},
                          labels={'id': 'Учитель', c['index']: 'Индекс нагрузки', 'группа': ''})
            fig1.add_hline(y=med, line_dash='dash', line_color=s.TEXT)
            fig1.add_annotation(xref='paper', x=1, y=med, text=f'медиана {med:g}', showarrow=False,
                                xanchor='right', yanchor='bottom', font=dict(color=s.TEXT))
            fig1.update_xaxes(showticklabels=False)
            st.plotly_chart(s.plotly_layout(fig1, 320), width='stretch')
            if c['experience'] in d:
                fig2 = px.strip(d, x=c['experience'], y=c['n_subjects'], orientation='h',
                                color_discrete_sequence=[s.TEXT],
                                labels={c['experience']: 'Педагогический стаж, лет', c['n_subjects']: 'Число предметов'})
                st.plotly_chart(s.plotly_layout(fig2, 280), width='stretch')

s.footer('Директор', 'cap' if school is not None else '')
