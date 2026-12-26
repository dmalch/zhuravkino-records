# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Name, Reject, mention, person

person("illarion_timofeevich_kuptsov",
       mention("r1:Журавкино/57-6-45/1803/birth/m14/child", "ilarion_timofeevich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m14/godfather", "ilarion_timofeevich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m1/father", "ilarion_timofeevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f27/godfather", "ilarion_timofeevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f30/father", "ilarion_timofeevich_kuptsov"),
       mention("r1:Журавкино/57-6-148/1832/marriage/3/witness2", "ilarion_timofeevich"),
       mention("r1:Журавкино/57-6-148/1832/death/f9/relative1", "ilarion_timofeevich"),
       mention("r1:Журавкино/57-6-153/1833/marriage/3/witness1", "ilarion_timofeevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m12/father", "ilarion_timofeevich_kuptsov"),
       mention("r1:Журавкино/57-6-153/1833/death/m16/relative1", "ilarion_timofeevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/78/member3", "lavrentij_timofeevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m22/father", "ilarion_timofeevich_kuptsov"),
       mention("r1:Журавкино/57-6-168/1836/birth/m32/godfather", "ilarion_timofeevich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/12/witness2", "ilarion_timofeevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m28/father", "ilarion_matveevich_kuptsov"),
       mention("r1:Журавкино/12-1-1767/1850/household/88/member1", "lavrentij_timofeevich"),
       name=Name(aliases=["Лаврентий", "Илларион", "Матвеевич"]))

person("mavra_kirillovna_kuptsova",
       mention("r1:Журавкино/57-6-52/1805/birth/f12/child", "marfa_kirillovna"),
       mention("r1:Журавкино/57-6-114/1824/birth/f14/godmother", "mavra_kirillovna"),
       mention("r1:Журавкино/57-6-118/1826/birth/f19/godmother", "mavra_kirillovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f30/mother", "mavra_kirillovna_kuptsova"),
       mention("r1:Журавкино/57-6-153/1833/birth/m12/mother", "mavra_kirillovna_kuptsova"),
       mention("r1:Журавкино/12-1-1385/1834/household/78/member4", "marfa"),
       mention("r1:Журавкино/57-1-404/1835/birth/m22/mother", "mavra_kirillovna_kuptsova"),
       mention("r1:Журавкино/57-6-181/1838/birth/m28/mother", "mavra_kirillovna_kuptsova"),
       mention("r1:Журавкино/12-1-1767/1850/household/88/member5", "marfa_kirillovna"),
       name=Name(given="Мавра", aliases=["Марфа", "Киреевна"]))

person("aleksej_ilarionovich_kuptsov",
       mention("r1:Журавкино/57-6-153/1833/birth/m12/child", "aleksej_ilarionovich_kuptsov"),
       mention("r1:Журавкино/57-6-153/1833/death/m16/deceased", "aleksej_ilarionovich"))

person("vassa_ilarionovna_kuptsova",
       mention("r1:Журавкино/57-1-402/1831/birth/f30/child", "vassa_ilarionovna_kuptsova"),
       mention("r1:Журавкино/57-6-148/1832/death/f9/deceased", "vassa_ilarionovna"))

person("fedor_timofeevich_kuptsov",
       mention("r1:Журавкино/12-1-1385/1834/household/78/member6", "fedor_timofeevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m17/father", "fedor_timofeevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f22/father", "fedor_timofeevich_kuptsov"),
       mention("r1:Журавкино/12-1-1767/1850/household/88/member8", "fedor_timofeevich"))

person("foka_ilarionovich_kuptsov",
       mention("r1:Журавкино/57-1-404/1835/birth/m22/child", "foka_ilarionovich_kuptsov"),
       mention("r1:Журавкино/12-1-1767/1850/household/88/member3", "foka_lavrentievich"),
       name=Name(aliases=["Лаврентиевич"]))

person("glikerija_ivanovna_kuptsova",
       mention("r1:Журавкино/12-1-1385/1834/household/78/member7", "glikerija"),
       mention("r1:Журавкино/57-1-404/1835/birth/m17/mother", "glikerija_ivanovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f22/mother", "glikerija_ivanovna_kuptsova"))

person("marina_fedorovna_kuptsova",
       mention("r1:Журавкино/57-6-181/1838/birth/f22/child", "marina_fedorovna_kuptsova"),
       mention("r1:Журавкино/12-1-1767/1850/household/88/member10", "marija_fedorovna"),
       name=Name(aliases=["Мария"]))

person("andrej_ilarionovich",
       mention("r1:Журавкино/57-6-181/1838/birth/m28/child", "andrej_ilarionovich_kuptsov"),
       mention("r1:Журавкино/12-1-1767/1850/household/88/member4", "andrej_lavrentievich"),
       name=Name(aliases=["Лаврентиевич"]),
       reject=[Reject(Birth(Date(1838, 9, 15)))])

person("ilarion_timofeevich_kuptsov",
       mention("r1:Журавкино/57-1-405/1839/marriage/4/witness4", "ilarion_timofeevich_kuptsov"),
       mention("r1:Журавкино/57-1-409/1842/marriage/8/witness3", "ilarion_timofeevich_kuptsov"))
