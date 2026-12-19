from layout import page
from source import URL

colors={'Adelie':'#00796c','Chinstrap':'#ba511d','Gentoo':'#5345b9'}


def render(rows,points,stats):
    total,a,b,g=stats
    gap=int(g['mass']-a['mass'])
    bars=table=buttons=''
    for s in stats:
        k,m=s['group'],s['mass']
        label='Все' if k=='All' else k
        color=colors.get(k,'#253d43')
        table+=f'<tr><td>{label}</td><td>{s["n"]}</td><td>{m:.0f}</td><td>{s["r"]:.3f}</td></tr>'
        buttons+=f'<button data-k="{k}" aria-pressed="{str(k=="All").lower()}"><span style="color:{color}">●</span> {label}</button>'
        if k!='All':
            bars+=f'<p>{label} · <b>{m:.0f} г</b></p><div style="background:#edf1ee"><div style="background:{color};height:18px;width:{m/55}%"></div></div>'
    svg='<svg viewBox="0 0 760 395" role="img" aria-label="Длина ласта в миллиметрах и масса в граммах по видам" fill="#43565c" font-size="16">'
    for y in range(2500,6501,1000):
        pos=350-(y-2500)*.08
        svg+=f'<path d="M65 {pos}H730" stroke="#dbe4e4"/><text x="12" y="{pos+5}">{y}</text>'
    for x in range(170,241,10):
        svg+=f'<text x="{80+9*(x-170)}" y="376" text-anchor="middle">{x}</text>'
    for k,x,y in points:
        svg+=f'<circle class="{k}" cx="{80+9*(x-170)}" cy="{350-(y-2500)*.08:.1f}" r="5" fill="{colors[k]}" opacity=".68"><title>{k} · {x:g} мм · {y:g} г</title></circle>'
    svg+='</svg>'
    page('report','Длиннее ласт — тяжелее пингвин?',f"""
    <aside>Да, в этой выборке. Общая корреляция равна {total['r']:.2f}. У каждого вида по отдельности связь слабее. Самые тяжёлые по медиане — Gentoo.</aside>
    <section><h2>01 / Разница в массе</h2>
    <p>У Gentoo медиана на <strong>{gap} г</strong> выше, чем у обоих других видов. У Adelie и Chinstrap медианы совпадают, хотя размеры выборок различаются более чем вдвое.</p>
    {bars}<small>Медианная масса · общая шкала от 0 до 5 500 г</small></section>
    <section><h2>02 / Что меняется внутри вида</h2>
    <p>Выберите вид, чтобы увидеть его отдельно. Одна точка соответствует одной птице. Некоторые точки перекрываются.</p>
    {buttons}<p id="result" aria-live="polite">Все · n = {len(points)} · r = {total['r']:.3f}</p>
    <small>↑ Масса, г</small>{svg}<div style="text-align:right">Длина ласта, мм →</div>
    <p>Gentoo сосредоточены в правой верхней части графика. Если объединить виды, к связи внутри групп добавляются различия между ними. Сильнее всего внутри вида связь у Gentoo, слабее всего у Adelie.</p>
    <table><thead><tr><th>Вид</th><th>Птиц</th><th>Медиана, г</th><th>r</th></tr></thead><tbody>{table}</tbody></table>
    </section>
    <section><h2>Как считали</h2><p>Из {len(rows)} строк исключили {len(rows)-len(points)} без полной пары измерений. Для всех сравнений оставили одни и те же {len(points)} наблюдения. Медиана делит упорядоченный ряд пополам. Коэффициент Пирсона r измеряет линейную связь от −1 до +1. Значения округлены до трёх знаков в таблице.</p>
    <p>Источник — Palmer Penguins, Gorman и Palmer Station LTER, <a href="https://allisonhorst.github.io/palmerpenguins/">описание набора</a> · <a href="{URL}">копия seaborn-data</a> · <a href="../data/raw/penguins.csv">снимок</a> · <a href="../data/processed/summary.csv">расчёты</a></p>
    <h2>Ограничения</h2><p>Сравнение не учитывает пол и остров. Состав групп различается, а пропуски могут быть неслучайными. Корреляция не доказывает причинность. Для оценки массы отдельной птицы нужна модель с проверкой на новых данных.</p></section>""" + """
    <script>
    const buttons=[...document.querySelectorAll('button')];
    buttons.forEach((b,i)=>b.onclick=()=>{
      buttons.forEach(t=>t.setAttribute('aria-pressed',String(t===b)));
      document.querySelectorAll('circle').forEach(c=>c.style.visibility=b.dataset.k==='All'||c.classList.contains(b.dataset.k)?'visible':'hidden');
      const cells=document.querySelectorAll('tbody tr')[i].cells;
      document.querySelector('#result').textContent=cells[0].textContent+' · n = '+cells[1].textContent+' · r = '+cells[3].textContent;
    });
    </script>""")
