# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Residence, mention, person

# ai: Жена Тараса Ивановича Кечаева: венчание 1835 года и рождение ребёнка в 1839-м.
person("praskovja_petrovna_kechaeva",
       mention("r1:Журавкино/57-1-404/1835/marriage/7/bride", "praskovja_petrovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f6/mother", "praskovja_petrovna_kechaeva"),
       mention("r1:Журавкино/57-1-406/1840/birth/m15/mother", "praskovja_petrovna_kechaeva"),
       fixed=[Residence("Журавкино")])

person("taras_ivanovich_kechaev",
       mention("r1:Журавкино/57-1-404/1835/marriage/7/groom", "taras_ivanovich_kechaev"),
       mention("r1:Журавкино/57-1-405/1839/birth/f6/father", "taras_ivanovich_kechaev"),
       mention("r1:Журавкино/57-1-406/1840/birth/m15/father", "taras_ivanovich_kechaev"),
       mention("r1:Журавкино/57-6-225/1841/marriage/9/witness4", "taras_ivanovich_kechaev"),
       mention("r1:Журавкино/57-1-409/1842/birth/f5/godfather", "taras_ivanovich_kechaev"))

person("ivan_grigorevich_kechaev",
       mention("r1:Журавкино/57-6-80/1813/birth/m16/child", "ivan_grigorevich"),
       mention("r1:Журавкино/57-6-153/1833/marriage/3/groom", "ivan_grigorevich_kechaev"),
       mention("r1:Журавкино/57-6-153/1833/birth/m30/father", "ivan_grigorevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/77/member4", "ivan_grigorevich"),
       mention("r1:Журавкино/57-1-404/1835/death/m18/relative1", "ivan_grigorevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m10/father", "ivan_grigorevich_kechaev"),
       mention("r1:Журавкино/57-6-181/1838/birth/m34/father", "ivan_grigorevich_kechaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/87/member1", "ivan_grigorevich"))

person("marfa_ivanovna_kechaeva",
       mention("r1:Журавкино/57-6-153/1833/marriage/3/bride", "marfa_ivanovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m30/mother", "marfa_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/77/member5", "marfa"),
       mention("r1:Журавкино/57-6-168/1836/birth/m10/mother", "vassa_ivanovna_kechaeva"),
       mention("r1:Журавкино/57-6-181/1838/birth/m34/mother", "matrona_ivanovna_kechaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/87/member10", "marfa_ivanovna"),
       name=Name(aliases=["Васса", "Матрона"]))

person("sozon_konstantinovich_kechaev",
       mention("r1:Журавкино/57-6-80/1813/birth/m13/child", "semen_konstantinovich"),
       mention("r1:Журавкино/57-1-402/1831/marriage/6/groom", "sozon_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m4/father", "sozon_konstantinovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f21/godfather", "sozon_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/death/m13/relative1", "sozon_konstantinovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/9/member9", "samson_konstantinovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f3/godfather", "sozon_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m40/godfather", "sozon_ivanovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f2/father", "sozon_ivanovich_kechaev"),
       mention("r1:Журавкино/57-6-172/1837/birth/m11/godfather", "sozon_konstantinovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m23/relative1", "sozon_ivanovich_kechaev"),
       mention("r1:Журавкино/57-6-181/1838/birth/m23/godfather", "sozon_konstantinovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f29/father", "sozon_konstantinovich_kichaev"),
       mention("r1:Журавкино/57-1-405/1839/birth/f42/godfather", "sozon_konstantinovich_kechaev"),
       mention("r1:Журавкино/57-1-405/1839/marriage/9/witness2", "sozon_konstantinovich_kechaev"),
       mention("r1:Журавкино/57-1-406/1840/birth/f13/godfather", "sozon_ivanovich_kechaev"),
       mention("r1:Журавкино/57-1-406/1840/marriage/11/witness3", "sozon_konstantinovich_kechaev"),
       mention("r1:Журавкино/57-6-225/1841/marriage/8/witness4", "sozon_konstantinovich_kechaev"),
       mention("r1:Журавкино/57-1-409/1842/birth/f13/father", "sozon_konstantinovich_kechaev"),
       mention("r1:Журавкино/57-1-409/1842/birth/f28/godfather", "sozon_konstantinovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/9/member2", "sozon_konstantinovich"),
       name=Name(given="Созон", surname="Кечаев", aliases=["Созонт", "Иванович", "Семен", "Самсон", "Кичаев"]))

# ai: Жена Созона Константиновича Кечаева. В 1839 году (женская № 29) фамилия мужа написана
# ai: «Кичаев».
person("marfa_feoktistovna_kechaeva",
       mention("r1:Журавкино/57-6-65/1808/birth/f10/child", "marfa_feoktistovna"),
       mention("r1:Журавкино/57-1-402/1831/marriage/6/bride", "mavra_feoktistovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m4/mother", "marfa_feoktistovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/9/member10", "marfa"),
       mention("r1:Журавкино/57-1-404/1835/birth/m32/godmother", "marfa_feoktistovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/f2/mother", "marfa_feoktistovna_kechaeva"),
       mention("r1:Журавкино/57-6-172/1837/birth/m17/godmother", "marfa_feoktistovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f29/mother", "marfa_feoktistovna_kichaeva"),
       mention("r1:Журавкино/57-1-406/1840/birth/f10/godmother", "marfa_feoktistovna_kechaeva"),
       mention("r1:Журавкино/57-1-409/1842/birth/f13/mother", "marfa_feoktistovna_kechaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/9/member10", "marfa_feoktistovna"),
       name=Name(surname="Кечаева", aliases=["Мавра", "Кичаева"]))

person("mavra_sozonovna_kechaeva",
       mention("r1:Журавкино/57-6-172/1837/birth/f2/child", "mavra_sozonovna_kechaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/9/member6", "marija_sozonovna"),
       name=Name(aliases=["Мария"]))
