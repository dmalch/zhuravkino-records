# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Name, mention, person

# ai: Лексюткин, он же Тишкин; отец Платона, Анны и двух Григориев (в ревизии 1834 года, двор 85, им
# ai: 21 год и 10 лет). В записи о смерти 1827 года отчество написано «Александрович», во всех
# ai: прочих «Алексеевич».
person("petr_alekseevich",
       mention("r1:Журавкино/12-1-229/1795/household/3/member24", "petr_alekseevich"),
       mention("r1:Журавкино/57-1-391/1810/marriage/2/groom", "petr_alekseevich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m18/father", "petr_alekseevich"),
       mention("r1:Журавкино/57-6-80/1813/birth/f7/father", "petr_alekseevich"),
       mention("r1:Журавкино/57-1-394/1815/birth/f3/father", "petr_alekseevich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m16/father", "petr_alekseevich"),
       mention("r1:Журавкино/57-1-395/1817/death/m4/relative1", "petr_alekseevich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m17/father", "petr_alekseevich"),
       mention("r1:Журавкино/57-6-105/1822/birth/f6/father", "petr_alekseevich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m22/father", "petr_alekseevich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f40/father", "petr_alekseevich"),
       mention("r1:Журавкино/57-6-124/1827/death/f12/relative1", "petr_aleksandrovich"),
       mention("r1:Журавкино/57-6-153/1833/death/m23/relative1", "petr_alekseevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/85/member1", "petr_alekseevich"),
       mention("r1:Журавкино/57-6-225/1841/marriage/4/relative1", "petr_alekseevich_leksjutkin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/4/relative1", "petr_alekseevich_leksjutkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/95/member1", "petr_alekseevich"),
       name=Name(aliases=["Александрович"]))

# ai: Лексюткин; «Тишкин» только в венчании 1838 года.
person("platon_petrovich",
       mention("r1:Журавкино/57-1-395/1817/birth/m17/child", "platon_petrovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/85/member10", "platon_petrovich"),
       mention("r1:Журавкино/57-6-181/1838/marriage/4/groom", "platon_petrovich_tishkin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/4/groom", "platon_petrovich_leksjutkin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f12/godfather", "platon_petrovich_leksjutkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/95/member4", "platon_petrovich"),
       name=Name(surname="Лексюткин", aliases=["Тишкин"]),
       fixed=[Birth(Date(1817, 11, 9))])

# ai: Младший из двух Григориев, сыновей Петра Алексеевича: 10 лет в ревизии 1834 года (двор 85), 26
# ai: в ревизии 1850-го (двор 95). Венчан в 1841 году (№ 4), 19 лет, первым браком, с Агафьей
# ai: Егоровной Рузаевой. Старший брат к 1834 году был уже женат, в 1843-м отдан в рекруты.
person("grigorij_petrovich_leksjutkin",
       mention("r1:Журавкино/12-1-1385/1834/household/85/member11", "grigorij_petrovich"),
       mention("r1:Журавкино/57-6-225/1841/marriage/4/groom", "grigorij_petrovich_leksjutkin"),
       mention("r1:Журавкино/57-1-409/1842/birth/m15/godfather", "grigorij_petrovich_leksjutkin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f16/godfather", "grigorij_petrovich_leksjutkin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f32/father", "grigorij_petrovich_leksjutkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/95/member6", "grigorij_petrovich"))
