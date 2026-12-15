from libs import *
import style as s

st.set_page_config(page_title='Нагрузка и риск ухода', page_icon='📊', layout='wide')
s.apply_style()

df, is_demo = s.load_risk()

s.header('Нагрузка и риск ухода')
f = s.filters_row(4)
with f[0]:
    district = s.select('Округ', s.options(df, 'district'), 'c_district')
with f[1]:
    subj = s.select('Предмет', s.options(df, 'subject'), 'c_subj')
with f[2]:
    par = s.select('Параллель', s.options(df, 'parallels'), 'c_par')
with f[3]:
    year = s.year_select(df['year'].unique(), 'c_year')
with f[4]:
    s.reset_button(['c_district', 'c_subj', 'c_par', 'c_year'])

d = df[df['year'] == year]
for col, val in [('district', district), ('subject', subj), ('parallels', par)]:
    d = s.apply_filter(d, col, val)

rail, main = st.columns([1, 13])
with rail:
    s.rail('Нагрузка и риск ухода')
with main:
    left, right = st.columns([1, 1.1], gap='large')
    with left:
        s.section('Индекс нагрузки и вероятность ухода')
        st.markdown('<div class="stem-sub">Каждая точка – один учитель</div>', unsafe_allow_html=True)
        x, y = d['workload_index'].astype(float), d['probability']
        rng = np.random.default_rng(0)
        fig = go.Figure()
        fig.add_scattergl(x=x + rng.uniform(-.25, .25, len(x)), y=y, mode='markers', name='учитель',
                          marker=dict(color=s.TEXT, size=5, opacity=.35))
        if len(d) > 2 and x.nunique() > 1:
            k, b = np.polyfit(x, y, 1)
            xs = np.array([x.min(), x.max()])
            fig.add_scatter(x=xs, y=k * xs + b, mode='lines', name='линия тренда',
                            line=dict(color='#222', dash='dot', width=2))
        fig.update_yaxes(tickformat='.0%', range=[0, 1.02], title='Вероятность ухода, %')
        fig.update_xaxes(title='Индекс нагрузки, баллы', showgrid=False)
        st.plotly_chart(s.plotly_layout(fig, 400), width='stretch')
    with right:
        s.section('Высокий риск по группам нагрузки')
        groups = [('Низкая (0-3)', 0, 3), ('Средняя (4-6)', 4, 6), (f"Высокая (7-{max(10, int(x.max()) if len(x) else 10)})", 7, 999)]
        html_rows = ['<div class="stem-grp head"><span>Группа нагрузки</span><span>Учителей</span>'
                     '<span>Доля высокого риска</span></div>']
        for name, lo, hi in groups:
            g = d[(d['workload_index'] >= lo) & (d['workload_index'] <= hi)]
            share = s.pct((g['risk_level'] == 'Высокий').mean()) if len(g) >= 5 else 'мало данных'
            html_rows.append(f'<div class="stem-grp row"><span>{name}</span><span>{len(g)}</span><span>{share}</span></div>')
        st.markdown(''.join(html_rows) + '<div class="stem-sub" style="margin-top:-10px">Группы меньше 5 человек не учитываются.</div>',
                    unsafe_allow_html=True)
        r = np.corrcoef(x, y)[0, 1] if len(d) > 2 and x.nunique() > 1 else np.nan
        r_txt = f'r = {r:.2f}'.replace('.', ',') if not np.isnan(r) else '—'
        st.markdown(f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:50px;margin-top:14px">'
                    f'{s.big_card_html("Коэффициент корреляции", r_txt)}'
                    f'{s.big_card_html("Учителей в выборке", f"{len(d):,}".replace(",", " "))}</div>',
                    unsafe_allow_html=True)
    if is_demo:
        s.caption('демо-данные: вероятность ухода — заглушка, пока нет data/risk.csv')

s.footer('Аналитик', 'grid')
