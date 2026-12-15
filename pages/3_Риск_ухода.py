from libs import *
import style as s

st.set_page_config(page_title='Риск ухода', page_icon='🎓', layout='wide')
s.apply_style()

df, is_demo = s.load_risk()
school = st.query_params.get('school', df['school_num'].value_counts().idxmax())
school = type(df['school_num'].iloc[0])(school)
d = df[(df['school_num'] == school) & (df['year'] == df['year'].max())].copy()
d['level'] = d['risk_level']  # уровни по квантилям прогноза: верхние 20% — высокий

s.header('Риск ухода')
f = s.filters_row(4)
with f[0]:
    par = s.select('Параллель', s.options(d, 'parallels'), 'r_par')
with f[1]:
    subj = s.select('Предмет', s.options(d, 'subject'), 'r_subj')
with f[2]:
    lvl = s.select('Уровень риска', ['Все', 'Высокий', 'Средний', 'Низкий'], 'r_lvl')
with f[3]:
    pos = s.select('Основная должность', s.options(d, 'main_position_clean'), 'r_pos')
with f[4]:
    s.reset_button(['r_par', 'r_subj', 'r_lvl', 'r_pos'])

for col, val in [('parallels', par), ('subject', subj), ('level', lvl), ('main_position_clean', pos)]:
    d = s.apply_filter(d, col, val)

rail, main = st.columns([1, 13])
with rail:
    s.rail('Риск ухода')
with main:
    if d.empty:
        st.warning('По выбранным фильтрам нет учителей.')
    else:
        d = d.sort_values('probability', ascending=False)
        mark = {'Высокий': '⚠️ Высокий', 'Средний': 'Средний', 'Низкий': '✓ Низкий'}
        rows = [{'id': r['id'], 'subj': ', '.join(r['subject'])[:60].capitalize(), 'p': s.pct(r['probability']),
                 'lvl': r['level'], 'lvl_txt': mark[r['level']],
                 'factors': [(r[f'factor_{i}'], r[f'sign_{i}']) for i in (1, 2, 3)]} for _, r in d.iterrows()]
        s.table(rows, [('id', 'Учитель', False), ('subj', 'Предмет', False), ('p', 'Вероятность', False),
                       ('lvl_txt', 'Уровень', False)],
                [1.6, 1.8, 1.6, 1.8], 'lvl', more=lambda r: s.factors_html(r['factors']), scroll=True, popup=True)
    s.caption('демо-данные: вероятность и факторы — заглушка, пока нет data/risk.csv' if is_demo
              else f'учителей: {len(d)}; уровень риска: высокий — 20% учителей с наибольшей оценкой, '
                   f'средний — следующие 30%')

s.footer('Директор', 'cap')
