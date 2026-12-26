# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("ivan_ivanovich",
       mention("r1:Журавкино/627-298-32/1796/birth/m15/child", "ivan_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/60/member3", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-225/1841/marriage/9/relative1", "ivan_ivanovich_chizhaev"),
       mention("r1:Журавкино/57-1-409/1842/marriage/9/relative2", "ivan_ivanovich_chizhaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/68/member3", "ivan_ivanovich"))

# ai: Сын Ивана Ивановича Чижаева, родился около 1823 года: записан с отцом в ревизиях 1834 (двор
# ai: 60) и 1850 (двор 68) годов, венчан в 1841-м (№ 9), 18 лет.
person("gerasim_ivanovich",
       mention("r1:Журавкино/12-1-1385/1834/household/60/member5", "gerasim_ivanovich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/11/witness4", "gerasim_ivanovich_chuzhaev"),
       mention("r1:Журавкино/57-6-225/1841/marriage/9/groom", "gerasim_ivanovich_chizhaev"),
       mention("r1:Журавкино/57-1-409/1842/birth/f11/father", "gerasim_ivanovich_chizhaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/68/member2", "gerasim_ivanovich"),
       name=Name(aliases=["Чужаев"]))

person("evdokija_ivanovna_7",
       mention("r1:Журавкино/57-6-168/1836/birth/m17/godmother", "evdokija_ivanovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f21/godmother", "evdokija_ivanovna"),
       mention("r1:Журавкино/57-1-406/1840/birth/f12/godmother", "evdokija_ivanovna_chizhaeva"),
       mention("r1:Журавкино/57-1-409/1842/birth/f34/godmother", "evdokija_ivanovna_chizhaeva"))

person("evdokija_ivanovna_chizhaeva",
       mention("r1:Журавкино/57-1-409/1842/marriage/9/bride", "evdokija_ivanovna_chizhaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/18/member15", "evdokija_ivanovna"))
