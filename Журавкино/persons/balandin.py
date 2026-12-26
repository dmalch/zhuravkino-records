# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Name, Reject, mention, person

person("varfolomej_moiseevich_balandin",
       mention("r1:Журавкино/57-6-131/1829/birth/m32/child", "varfolomej_moiseevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/84/member6", "varfolomej_moiseevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/94/member5", "varfolomej_moiseevich_balandin"))

person("moisej_ivanovich_balandin",
       mention("r1:Журавкино/12-1-229/1795/household/58/member10", "moisej_ivanovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/f17/father", "moisej_grigorevich"),
       mention("r1:Журавкино/57-6-102/1821/death/f4/relative1", "moisej_ivanovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m21/father", "moisej_grigorevich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f27/father", "moisej_ivanovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m32/father", "moisej_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m15/father", "moisej_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/84/member1", "moisej_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m37/father", "moisej_ivanovich"),
       mention("r1:Журавкино/57-6-181/1838/death/m8/relative1", "moisej_ivanovich"),
       mention("r1:Журавкино/57-1-405/1839/marriage/5/witness2", "moisej_ivanovich_balandin"),
       mention("r1:Журавкино/57-1-406/1840/marriage/3/witness1", "moisej_ivanovich_balandin"),
       mention("r1:Журавкино/57-1-406/1840/marriage/8/witness4", "moisej_ivanovich_balandin"),
       mention("r1:Журавкино/57-1-406/1840/marriage/13/witness2", "moisej_ivanovich_balandin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/4/witness2", "moisej_ivanovich_balandin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/10/relative1", "moisej_ivanovich_balandin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/7/witness2", "moisej_ivanovich_balandin"),
       mention("r1:Журавкино/12-1-1767/1850/household/94/member1", "moisej_ivanovich_balandin"),
       reject=[Reject(Name(patronymic="Григорьевич"))])

person("ekaterina_ivanovna_balandina",
       mention("r1:Журавкино/57-6-148/1832/birth/m15/mother", "ekaterina_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/84/member2", "ekaterina"),
       mention("r1:Журавкино/57-6-168/1836/birth/m37/mother", "ekaterina_ivanovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/94/member7", "ekaterina_ivanovna_balandina"))

person("dorofej_moiseevich_balandin",
       mention("r1:Журавкино/57-6-148/1832/birth/m15/child", "dorofej_moiseevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/84/member7", "dorofej_moiseevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/94/member6", "dorofej_moiseevich_balandin"))

# ai: Пять раз крестила у Филиппа Яковлевича Анина, он же Карпухин, и Марии Демидовны, вместе с
# ai: Артемием Давидовичем Анохиным: 1832 (женская № 13), 1835 (женская № 13), 1837 (мужская № 14),
# ai: 1839 (мужская № 25) и 1842 (мужская № 26) годы.
person("anna_jakovlevna_2",
       mention("r1:Журавкино/57-6-124/1827/birth/f30/godmother", "anna_jakovlevna"),
       mention("r1:Журавкино/57-6-134/1830/birth/f22/godmother", "anna_jakovlevna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f13/godmother", "anna_jakovlevna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f13/godmother", "anna_jakovlevna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m12/godmother", "anna_jakovlevna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m14/godmother", "anna_jakovlevna"),
       mention("r1:Журавкино/57-1-405/1839/birth/m23/godmother", "anna_jakovlevna_balandina"),
       mention("r1:Журавкино/57-1-405/1839/birth/m25/godmother", "anna_jakovlevna_balandina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f3/godmother", "anna_jakovlevna_balandina"),
       mention("r1:Журавкино/57-1-409/1842/birth/m26/godmother", "anna_jakovlevna"))

person("irina_fokichna",
       mention("r1:Журавкино/57-6-100/1820/birth/f8/child", "irina_fokichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/9/member7", "irina_fokichna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m39/godmother", "irina_fokichna"),
       mention("r1:Журавкино/57-6-172/1837/birth/f2/godmother", "irina_fokichna"),
       mention("r1:Журавкино/57-6-225/1841/marriage/10/bride", "irina_fokichna_shumarina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f9/mother", "irina_fokichna_balandina"),
       mention("r1:Журавкино/12-1-1767/1850/household/94/member8", "irina_fokichna_balandina"))

# ai: Дочь Никиты Моисеевича; в ревизии 1850 года (двор 94) жена Варфоломея Моисеевича.
person("efrosinija_nikitichna",
       mention("r1:Журавкино/57-1-400/1828/birth/f31/child", "efrosinija_nikitichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/57/member8", "efrosinija_nikitichna"),
       mention("r1:Журавкино/12-1-1767/1850/household/94/member10", "efrosinija_nikitichna_balandina"))

# ai: Родился 24.09.1822. Крестил у Павла Григорьевича Бармина в 1838 (мужская № 24), 1840 (женская
# ai: № 1) и 1842 (женская № 4) годах, впервые в пятнадцать лет; сам венчан в 1841-м.
person("grigorij_moiseevich",
       mention("r1:Журавкино/57-6-105/1822/birth/m21/child", "grigorij_moiseevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/84/member5", "grigorij_moiseevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m24/godfather", "grigorij_moiseevich"),
       mention("r1:Журавкино/57-1-406/1840/birth/f1/godfather", "grigorij_moiseevich_balandin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/10/groom", "grigorij_moiseevich_balandin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f4/godfather", "grigorij_moiseevich_balandin"),
       mention("r1:Журавкино/57-1-409/1842/birth/m8/godfather", "grigorij_moiseevich_balandin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f9/father", "grigorij_moiseevich_balandin"),
       mention("r1:Журавкино/12-1-1767/1850/household/94/member2", "grigorij_moiseevich_balandin"),
       reject=[Reject(Birth(Date(1822, 9, 4)))])

# ai: Родилась 28.07.1826; в 1842 году (женская № 9), пятнадцати лет, крестила у брата Григория
# ai: Моисеевича Баландина.
person("praskovja_moiseevna",
       mention("r1:Журавкино/57-6-118/1826/birth/f27/child", "praskovja_moiseevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/84/member3", "praskovja_moiseevna"),
       mention("r1:Журавкино/57-1-409/1842/birth/f9/godmother", "praskovja_moiseevna_balandina"))

person("stepan_potapovich_balandin",
       mention("r1:Журавкино/57-7-81/1907/birth/m116/father", "stepan_potapovich_balandin"),
       mention("r1:Журавкино/57-8-87/1909/birth/m41/father", "stepan_potapovich_balandin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/157/person", "stepan_potapovich_balandin"))

person("timofej_potapovich_balandin",
       mention("r1:Журавкино/57-7-81/1907/birth/f96/father", "timofej_potapovich_balandin"),
       mention("r1:Журавкино/57-4-1244/1915/birth/m48/father", "timofej_potapovich_balandin"))

person("varvara_ivanovna_balandina",
       mention("r1:Журавкино/57-7-81/1907/birth/m116/mother", "varvara_ivanovna_balandina"),
       mention("r1:Журавкино/57-8-87/1909/birth/m41/mother", "varvara_ivanovna_balandina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/158/person", "varvara_ivanovna_balandina"))

person("vassa_ignatievna_balandina",
       mention("r1:Журавкино/57-7-81/1903/birth/f50/godmother", "vassa_ignatievna_balandina"),
       mention("r1:Журавкино/57-7-81/1907/birth/f96/mother", "vassa_ignatievna_balandina"),
       mention("r1:Журавкино/57-4-1244/1915/birth/m48/mother", "vassa_ignatievna_balandina"))
