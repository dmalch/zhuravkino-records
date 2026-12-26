# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Name, mention, person

person("isidor_ivanovich_pushtaev",
       mention("r1:Журавкино/57-1-395/1817/birth/m4/child", "isidor_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/24/member10", "isidor_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f18/godfather", "isidor_ivanovich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/1/groom", "isidor_ivanovich_pushtaev"),
       mention("r1:Журавкино/57-6-225/1841/birth/m21/father", "isidor_ivanovich_pushtaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/25/member6", "isidor_ivanovich"),
       fixed=[Birth(Date(1817, 1, 29))])

person("darja_kirillovna_pushtaeva",
       mention("r1:Журавкино/57-6-118/1826/marriage/9/bride", "darja_ivanovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m34/mother", "darja_kirillovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/24/member7", "darja"),
       mention("r1:Журавкино/57-1-404/1835/birth/f14/mother", "darja_kirillovna_pushtaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/25/member9", "darja_kirillovna"),
       name=Name(aliases=["Ивановна"]))

person("matvej_ivanovich_pushtaev",
       mention("r1:Журавкино/57-6-118/1826/marriage/9/groom", "matvej_ivanovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m17/father", "matvej_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m34/father", "matvej_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/24/member6", "matvej_ivanovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f14/father", "matvej_ivanovich_pushtaev"),
       mention("r1:Журавкино/57-1-404/1835/death/m24/deceased", "matvej_ivanovich_pushtaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/25/member3", "matvej_ivanovich"))

person("vassa_matveevna_pushtaeva",
       mention("r1:Журавкино/57-1-404/1835/birth/f14/child", "vassa_matveevna_pushtaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/25/member10", "vassa_matveevna"))

person("irina_vasilevna_pushtaeva",
       mention("r1:Журавкино/57-6-172/1837/marriage/1/bride", "irina_vasilevna"),
       mention("r1:Журавкино/57-6-225/1841/birth/m21/mother", "irina_vasilevna_pushtaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/25/member11", "anna_vasilevna"),
       name=Name(aliases=["Анна"]))
