# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Отец двойни, Луки и Прасковьи, родившейся 11.10.1842 (мужская № 26 и женская № 30).
person("filipp_jakovlevich_anin",
       mention("r1:Журавкино/57-1-409/1842/birth/m26/father", "filipp_jakovlevich_anin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f30/father", "filipp_jakovlevich_anin"),
       mention("r1:Журавкино/57-1-409/1842/death/m19/relative1", "filipp_jakovlevich"))

# ai: Мать двойни, Луки и Прасковьи, родившейся 11.10.1842 (мужская № 26 и женская № 30).
person("marija_demidovna_anina",
       mention("r1:Журавкино/57-1-409/1842/birth/m26/mother", "marija_demidovna_anina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f30/mother", "marija_demidovna_anina"))

# ai: Один из двойни: родился 11.10.1842 (мужская № 26), умер 30.10.1842 (мужская № 19), «4 недели»,
# ai: хотя прожил девятнадцать дней.
person("luka_filippovich_anin",
       mention("r1:Журавкино/57-1-409/1842/birth/m26/child", "luka_filippovich_anin"),
       mention("r1:Журавкино/57-1-409/1842/death/m19/deceased", "luka_filippovich"))
