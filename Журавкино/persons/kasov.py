# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("juliana_kuzminichna_kasova",
       mention("r1:Журавкино/57-1-391/1810/marriage/11/bride", "juliana_kirillovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f24/mother", "juliana_kuzminichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/64/member2", "juliana"),
       mention("r1:Журавкино/57-6-172/1837/birth/m27/mother", "juliana_kuzminichna_kasova"),
       mention("r1:Журавкино/12-1-1767/1850/household/73/member5", "juliana_kuzminichna"),
       name=Name(aliases=["Кирилловна"]))

person("petr_iudich_kasov",
       mention("r1:Журавкино/57-6-172/1837/birth/m27/child", "petr_iudich_kasov"),
       mention("r1:Журавкино/12-1-1767/1850/household/73/member4", "petr_iudich"))

# ai: Фамилию пишут «Касов» и «Косов».
person("iuda_ivanovich_kasov",
       mention("r1:Журавкино/12-1-229/1795/household/26/member20", "iuda_ivanovich"),
       mention("r1:Журавкино/57-1-391/1810/marriage/11/groom", "iuda_ivanovich"),
       mention("r1:Журавкино/57-1-393/1814/birth/f7/father", "iuda_ivanovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/f12/father", "iuda_ivanovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m8/godfather", "iuda_ivanovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f1/father", "iuda_ivanovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m7/father", "iuda_ivanovich"),
       mention("r1:Журавкино/57-6-102/1821/marriage/5/witness2", "iuda_ivanovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m8/father", "iuda_ivanovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m28/godfather", "iuda_ivanovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f23/father", "iuda_ivanovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m29/godfather", "iuda_ivanovich"),
       mention("r1:Журавкино/57-6-124/1827/death/f7/relative1", "iuda_ivanovich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/4/witness1", "iuda_ivanovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f33/father", "iuda_ivanovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f18/godfather", "iuda_ivanovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m45/father", "iuda_ivanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m4/godfather", "iuda_ivanovich"),
       mention("r1:Журавкино/57-1-402/1831/marriage/6/witness2", "iuda_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/death/m2/relative1", "iuda_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/17/witness1", "iuda_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f24/father", "iuda_ivanovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f3/godfather", "iuda_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/64/member1", "iuda_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m11/godfather", "iuda_ivanovich"),
       mention("r1:Журавкино/57-6-172/1837/death/f14/relative1", "iuda_ivanovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m27/father", "iuda_ivanovich_kasov"),
       mention("r1:Журавкино/57-1-406/1840/marriage/11/relative1", "iuda_ivanovich_kosov"),
       mention("r1:Журавкино/57-1-406/1840/marriage/12/witness1", "iuda_ivanovich_kosov"),
       mention("r1:Журавкино/57-1-409/1842/marriage/11/relative2", "iuda_ivanovich_kasov"),
       mention("r1:Журавкино/12-1-1767/1850/household/73/member1", "iuda_ivanovich"),
       name=Name(surname="Касов", aliases=["Косов"]))
