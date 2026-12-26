# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Name, mention, person

person("ivan_georgievich_chudaev",
       mention("r1:Журавкино/57-6-36/1801/birth/m4/child", "ivan_egorovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m3/father", "ivan_egorovich"),
       mention("r1:Журавкино/57-6-96/1818/death/m4/relative1", "ivan_georgievich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m5/godfather", "ivan_egorovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/9/witness2", "ivan_egorovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m46/godfather", "ivan_egorovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f46/godfather", "ivan_egorovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m7/godfather", "ivan_egorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/91/member10", "ivan_egorovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m29/godfather", "ivan_egorovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m25/godfather", "ivan_egorovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m2/godfather", "ivan_egorovich_chudaev"),
       mention("r1:Журавкино/57-6-181/1838/birth/m27/godfather", "ivan_egorovich"),
       mention("r1:Журавкино/57-1-405/1839/marriage/7/witness2", "ivan_egorovich_chudaev"),
       mention("r1:Журавкино/57-1-405/1839/birth/m11/godfather", "ivan_egorovich_chudaev"),
       mention("r1:Журавкино/57-1-406/1840/birth/f3/godfather", "ivan_egorovich_chudaev"),
       mention("r1:Журавкино/57-1-406/1840/marriage/5/witness2", "ivan_egorovich_chudaev"),
       mention("r1:Журавкино/57-1-406/1840/marriage/9/witness4", "ivan_egorovich_chudaev"),
       mention("r1:Журавкино/57-6-225/1841/marriage/1/witness2", "ivan_egorovich_chudaev"),
       mention("r1:Журавкино/57-6-225/1841/birth/m7/godfather", "ivan_egorovich_chudaev"),
       mention("r1:Журавкино/57-6-225/1841/birth/m17/godfather", "ivan_egorovich_chudaev"),
       mention("r1:Журавкино/57-1-409/1842/birth/m14/godfather", "ivan_egorovich_chudaev"),
       mention("r1:Журавкино/57-1-409/1842/marriage/17/witness2", "ivan_egorovich_chudaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/105/member11", "ivan_egorovich_chudajkin"),
       name=Name(patronymic="Георгиевич", surname="Чудайкин", aliases=["Чудаев", "Егорович"]))

person("martin_alekseevich",
       mention("r1:Журавкино/57-6-131/1829/birth/m16/child", "martin_alekseevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/91/member18", "martin_alekseevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/105/member13", "martin_alekseevich_chudajkin"))

person("rodion_alekseevich",
       mention("r1:Журавкино/57-6-148/1832/birth/m9/child", "rodion_alekseevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/91/member19", "rodion_alekseevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/105/member15", "rodion_alekseevich_chudajkin"),
       fixed=[Birth(Date(1832, 4, 1))])

person("trifon_egorovich",
       mention("r1:Журавкино/12-1-1385/1834/household/91/member8", "trifon_egorovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/105/member3", "trifon_egorovich_chudajkin"))

person("jakov_filippovich_chudajkin",
       mention("r1:Журавкино/57-7-81/1904/birth/m81/father", "jakov_filippovich_chudajkin"),
       mention("r1:Журавкино/57-7-81/1907/birth/m42/father", "jakov_filippovich_chudajkin"),
       mention("r1:Журавкино/57-8-87/1909/marriage/31/witness4", "jakov_chudajkin"),
       mention("r1:Журавкино/57-4-1244/1915/birth/f64/father", "jakov_filippovich_chudajkin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1038/person", "jakov_filippovich_chudajkin"))

person("praskovja_gavriilovna_chudajkina",
       mention("r1:Журавкино/57-7-81/1904/birth/m81/mother", "praskovja_gavriilovna_chudajkina"),
       mention("r1:Журавкино/57-7-81/1904/birth/m98/godmother", "praskovja_gavriilovna_chudajkina"),
       mention("r1:Журавкино/57-7-81/1905/birth/f37/godmother", "praskovja_gavriilovna_chudajkina"),
       mention("r1:Журавкино/57-7-81/1907/birth/m42/mother", "praskovja_gavriilovna_chudajkina"),
       mention("r1:Журавкино/57-4-1244/1915/birth/f64/mother", "praskovja_gavriilovna_chudajkina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1039/person", "praskovja_gavriilovna_chudajkina"))

person("vera_fedorovna_chudajkina",
       mention("r1:Журавкино/57-8-87/1909/birth/f21/godmother", "vera_fedorovna_chudajkina"),
       mention("r1:Журавкино/57-8-87/1909/birth/f38/godmother", "vera_fedorovna_chudajkina"),
       mention("r1:Журавкино/57-8-87/1914/birth/m34/godmother", "vera_fedorovna_chudajkina"))

person("kuzma_ivanovich_chudajkin",
       mention("r1:Журавкино/57-8-87/1909/birth/f83/godfather", "kuzma_ivanovich_chudajkin"),
       mention("r1:Журавкино/57-8-87/1914/birth/m80/godfather", "kuzma_ivanovich_chudajkin"))

person("timofej_ivanovich_chudajkin",
       mention("r1:Журавкино/57-7-81/1906/marriage/38/witness3", "timofej_ivanovich_chudajkin"),
       mention("r1:Журавкино/57-8-87/1909/birth/f33/godfather", "timofej_ivanovich_chudajkin"))

person("timofej_vasilevich_chudajkin",
       mention("r1:Журавкино/57-7-81/1903/birth/f104/godfather", "timofej_vasilevich_chudajkin"),
       mention("r1:Журавкино/57-4-1244/1915/marriage/21/witness1", "timofej_vasilevich_chudajkin"))

person("marfa_pavlovna_chudajkina",
       mention("r1:Журавкино/57-8-87/1909/birth/m17/mother", "marfa_pavlovna_chudajkina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1100/person", "marfa_pavlovna_chudajkina"))

person("matvej_matveevich_chudajkin",
       mention("r1:Журавкино/57-8-87/1909/birth/m17/father", "matvej_matveevich_chudajkin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1099/person", "matvej_matveevich_chudajkin"))

person("evdokija_georgievna_bukina",
       mention("r1:Журавкино/57-7-81/1903/marriage/14/bride", "evdokija_georgievna_chudajkina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/156/person", "evdokija_egorovna_bukina"),
       name=Name(aliases=["Егоровна"]))

person("anastasija_georgievna_chavkina",
       mention("r1:Журавкино/57-7-81/1907/marriage/17/bride", "anastasija_georgievna_chudajkina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1025/person", "anastasija_egorovna_chavkina"),
       name=Name(aliases=["Егоровна"]))
