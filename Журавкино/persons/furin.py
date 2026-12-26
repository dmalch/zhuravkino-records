# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("mark_egorovich_furin",
       mention("r1:Журавкино/57-1-406/1840/birth/m7/father", "mark_egorovich_furin"),
       mention("r1:Журавкино/57-1-406/1840/death/m18/relative1", "mark_egorovich_furin"),
       mention("r1:Журавкино/57-1-409/1842/birth/m4/father", "markej_egorovich_furin"),
       mention("r1:Журавкино/57-1-409/1842/death/m16/relative1", "mark_egorovich"))

person("semen_markovich_furin",
       mention("r1:Журавкино/57-1-406/1840/birth/m7/child", "semen_markovich_furin"),
       mention("r1:Журавкино/57-1-406/1840/death/m18/deceased", "semen_markovich_furin"))

# ai: Родился 30.01.1842, умер 29.08.1842, «полгода». Отец в записи о рождении «Маркей», в записи о
# ai: смерти «Марка»: это один человек.
person("vukol_markovich_furin",
       mention("r1:Журавкино/57-1-409/1842/birth/m4/child", "vukol_markovich_furin"),
       mention("r1:Журавкино/57-1-409/1842/death/m16/deceased", "vukol_markovich"))
