from datetime import date

import streamlit as st


st.set_page_config(
    page_title="西暦・和暦変換",
    page_icon="📅",
    layout="centered",
)


ERAS = {
    "令和": date(2019, 5, 1),
    "平成": date(1989, 1, 8),
    "昭和": date(1926, 12, 25),
    "大正": date(1912, 7, 30),
    "明治": date(1868, 1, 25),
}

ERA_ENDS = {
    "明治": date(1912, 7, 29),
    "大正": date(1926, 12, 24),
    "昭和": date(1989, 1, 7),
    "平成": date(2019, 4, 30),
    "令和": None,
}


def to_japanese_calendar(value: date) -> tuple[str, str]:
    """Return a Japanese era date and a short transition note."""
    for era, start in ERAS.items():
        if value >= start:
            era_year = value.year - start.year + 1
            year_label = "元" if era_year == 1 else str(era_year)
            result = f"{era}{year_label}年{value.month}月{value.day}日"
            return result, f"{value:%Y年%m月%d日} は {era} です。"
    raise ValueError("明治より前の日付には対応していません。")


def to_gregorian(era: str, era_year: int, month: int, day: int) -> date:
    """Convert a Japanese era date, rejecting dates outside the era."""
    start = ERAS[era]
    year = start.year + era_year - 1
    try:
        result = date(year, month, day)
    except ValueError as exc:
        raise ValueError("存在しない日付です。月と日を確認してください。") from exc

    end = ERA_ENDS[era]
    if result < start or (end is not None and result > end):
        end_text = end.strftime("%Y年%m月%d日") if end else "現在"
        raise ValueError(
            f"{era}は {start:%Y年%m月%d日} から {end_text} までです。"
        )
    return result


st.markdown(
    """
    <style>
    .block-container { padding-top: 3.5rem; max-width: 760px; }
    .hero { text-align: center; margin-bottom: 2rem; }
    .hero h1 { font-size: 2.35rem; margin-bottom: .35rem; }
    .hero p { color: #64748b; font-size: 1.05rem; }
    .result-card {
        padding: 1.35rem 1.5rem; border-radius: 14px;
        background: linear-gradient(135deg, #fff7ed, #fffbeb);
        border: 1px solid #fed7aa; margin-top: 1rem;
    }
    .result-label { color: #9a3412; font-size: .85rem; font-weight: 700; }
    .result-value { color: #431407; font-size: 1.75rem; font-weight: 800; }
    </style>
    <div class="hero">
      <h1>📅 西暦・和暦変換</h1>
      <p>日付を選ぶだけで、西暦と和暦をかんたんに相互変換</p>
    </div>
    """,
    unsafe_allow_html=True,
)

western_tab, japanese_tab = st.tabs(["西暦 → 和暦", "和暦 → 西暦"])

with western_tab:
    st.subheader("西暦の日付を入力")
    western_date = st.date_input(
        "日付",
        value=date.today(),
        min_value=ERAS["明治"],
        format="YYYY/MM/DD",
    )
    try:
        converted, note = to_japanese_calendar(western_date)
        st.markdown(
            f'<div class="result-card"><div class="result-label">和暦</div>'
            f'<div class="result-value">{converted}</div></div>',
            unsafe_allow_html=True,
        )
        st.caption(note)
    except ValueError as exc:
        st.error(str(exc))

with japanese_tab:
    st.subheader("和暦の日付を入力")
    col1, col2 = st.columns([1.4, 1])
    with col1:
        selected_era = st.selectbox("元号", list(ERAS.keys()))
    with col2:
        selected_year = st.number_input("年（元年は1）", min_value=1, value=1, step=1)

    col3, col4 = st.columns(2)
    with col3:
        selected_month = st.number_input("月", min_value=1, max_value=12, value=5, step=1)
    with col4:
        selected_day = st.number_input("日", min_value=1, max_value=31, value=1, step=1)

    try:
        converted_date = to_gregorian(
            selected_era,
            int(selected_year),
            int(selected_month),
            int(selected_day),
        )
        year_label = "元" if selected_year == 1 else str(selected_year)
        st.markdown(
            f'<div class="result-card"><div class="result-label">西暦</div>'
            f'<div class="result-value">{converted_date:%Y年%m月%d日}</div></div>',
            unsafe_allow_html=True,
        )
        st.caption(f"{selected_era}{year_label}年{selected_month}月{selected_day}日")
    except ValueError as exc:
        st.error(str(exc))

with st.expander("対応している元号と期間"):
    st.markdown(
        """
        - 明治：1868年1月25日〜1912年7月29日
        - 大正：1912年7月30日〜1926年12月24日
        - 昭和：1926年12月25日〜1989年1月7日
        - 平成：1989年1月8日〜2019年4月30日
        - 令和：2019年5月1日〜
        """
    )

