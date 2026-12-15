import os
import pandas as pd
import streamlit as st
import style as s

st.set_page_config(page_title='СППР: риск ухода учителей', page_icon='🎓', layout='wide')

# Роли из требований (ДЗ 3): кто какие страницы видит.
# Для каждой страницы: (заголовок, адрес, возможные файлы — берём первый существующий).
ROLES = {
    'director': {
        'name': 'Директор школы',
        'icon': 'cap',
        'about': 'Видит только свою школу: риск ухода учителей и распределение обязанностей.',
        'pages': [
            ('Риск ухода', 'Риск_ухода', ['pages/3_Риск_ухода.py', 'future/3_Риск_ухода.py']),
            ('Распределение обязанностей', 'Нагрузка', ['pages/1_Нагрузка.py']),
        ],
    },
    'department': {
        'name': 'Руководитель департамента',
        'icon': 'tie',
        'about': 'Видит все школы и округа: доля учителей с высоким риском и её динамика.',
        'pages': [
            ('Школы и округа', 'Школы', ['pages/2_Школы.py']),
        ],
    },
    'analyst': {
        'name': 'Аналитик департамента',
        'icon': 'grid',
        'about': 'Видит сводные данные: риск по предметам и возрастам, связь нагрузки с риском.',
        'pages': [
            ('Предметы и возраст', 'Предметы_и_возраст',
             ['pages/4_Предметы_и_возраст.py', 'future/4_Предметы_и_возраст.py']),
            ('Нагрузка и риск ухода', 'Нагрузка_и_риск',
             ['pages/5_Нагрузка_и_риск.py', 'future/5_Нагрузка_и_риск.py']),
        ],
    },
}


def first_existing(paths):
    for p in paths:
        if os.path.exists(p):
            return p
    return None


@st.cache_data
def school_list():
    # Номера школ берём из тех же данных, что и страницы прототипа.
    # Берём школы из прогнозов за последний год: по ним директор увидит риск ухода.
    for path in ['data/risk.csv', 'data/workload.csv']:
        if os.path.exists(path):
            df = pd.read_csv(path, usecols=['school_num', 'year'])
            values = df.loc[df['year'] == df['year'].max(), 'school_num'].dropna().unique()
            return sorted(int(v) for v in values)
    return []


def home():
    s.apply_style()
    if not os.path.exists('data/risk.csv') or not os.path.exists('data/workload.csv') or not os.path.exists('data/schools.csv'):
        st.warning('ДЕМОНСТРАЦИОННЫЙ РЕЖИМ: отсутствуют файлы выгрузок модели. Данные и значения риска на страницах могут быть синтетическими, не используйте их как результаты исследования.')
    # Кнопки «Войти» шире стандартной квадратной кнопки сброса фильтров
    st.markdown('<style>[class*="st-key-enter_"] button {width: 100% !important; height: 44px !important;}'
                '[class*="st-key-enter_"] button p {font-size: 18px !important;}</style>', unsafe_allow_html=True)
    s.header('Система поддержки решений: риск ухода учителей')
    st.markdown('**Выберите роль.** От роли зависит, какие страницы и какие данные вы увидите.')

    cols = st.columns(3)
    for col, (key, role) in zip(cols, ROLES.items()):
        with col, st.container(border=True):
            st.markdown(s.icon(role['icon'], s.TEXT, 44), unsafe_allow_html=True)
            st.markdown(f"### {role['name']}")
            st.write(role['about'])
            school = None
            if key == 'director':
                schools = school_list()
                if schools:
                    school = st.selectbox('Номер школы', schools, key='home_school')
                else:
                    st.caption('Список школ появится после выгрузки данных.')
            if st.button('Войти', key=f'enter_{key}', use_container_width=True):
                st.query_params.clear()
                st.query_params['role'] = key
                if school is not None:
                    st.query_params['school'] = str(school)
                st.session_state['go_to_role'] = True
                st.rerun()


def role_pages(key, first_default=False):
    # Страницы роли как объекты st.Page (только те, файлы которых уже есть).
    pages = []
    for title, url, paths in ROLES[key]['pages']:
        path = first_existing(paths)
        if path is not None:
            pages.append(st.Page(path, title=title, url_path=url,
                                 default=first_default and not pages))
    return pages


role = st.query_params.get('role')
params = {k: st.query_params[k] for k in ('role', 'school') if k in st.query_params}

# Регистрируем все страницы, чтобы прямые ссылки открывались без ошибки «Page not found»,
# а доступ по роли проверяем ниже сами.
allowed = role_pages(role, first_default=True) if role in ROLES else []
allowed_titles = {p.title for p in allowed}
others = []
for key in ROLES:
    for p in role_pages(key):
        if p.title not in allowed_titles and p.title not in {o.title for o in others}:
            others.append(p)
home_page = st.Page(home, title='Выбор роли', url_path='home', default=not allowed)
nav = st.navigation([home_page] + allowed + others, position='hidden')

if nav.title not in allowed_titles and nav.title != home_page.title:
    # Чужая страница: без роли — на выбор роли, с ролью — на первую страницу своей роли
    if allowed:
        st.switch_page(allowed[0], query_params=params)
    else:
        st.switch_page(home_page)

# Сразу после выбора роли переходим на её первую страницу.
if st.session_state.pop('go_to_role', False) and allowed and nav.title != allowed[0].title:
    st.switch_page(allowed[0], query_params=params)

nav.run()
