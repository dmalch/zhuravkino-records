# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("juliana_gerasimovna_nokina",
       mention("r1:Журавкино/57-6-124/1827/marriage/6/bride", "juliana_gerasimovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f20/mother", "juliana_gerasimovna_nokina"),
       mention("r1:Журавкино/12-1-1385/1834/household/16/member7", "juliana"),
       mention("r1:Журавкино/57-6-168/1836/birth/f15/mother", "juliana_gerasimovna_nokina"),
       mention("r1:Журавкино/57-1-405/1839/birth/f23/mother", "juliana_gerasimovna_nokina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m23/mother", "juliana_gerasimovna_nokina"),
       mention("r1:Журавкино/57-1-409/1842/death/f4/deceased", "juliana_gerasimovna_nokina"))

person("praskovja_sergeevna_nokina",
       mention("r1:Журавкино/57-6-153/1833/birth/f20/child", "praskovja_sergeevna_nokina"),
       mention("r1:Журавкино/12-1-1385/1834/household/16/member8", "praskovja_sergeevna"))

person("nikolaj_kuzmich_nokin",
       mention("r1:Журавкино/57-6-172/1837/birth/m30/child", "nikolaj_kuzmich_nokin"),
       mention("r1:Журавкино/57-6-181/1838/death/m9/deceased", "nikolaj_kuzmich_nokin"))

person("erast_ivanovich",
       mention("r1:Журавкино/57-6-100/1820/birth/m16/child", "erast_ivanovich"),
       mention("r1:Журавкино/57-1-405/1839/marriage/3/groom", "erast_ivanovich_nokin"),
       mention("r1:Журавкино/57-1-405/1839/birth/f43/father", "erast_ivanovich_nokin"),
       mention("r1:Журавкино/57-1-406/1840/death/f7/relative1", "erast_ivanovich_nokin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/7/witness3", "erast_ivanovich_nokin"),
       mention("r1:Журавкино/57-6-225/1841/birth/m33/father", "erast_ivanovich_nokin"),
       mention("r1:Журавкино/57-1-409/1842/death/m6/relative1", "erast_ivanovich_nokin"),
       mention("r1:Журавкино/57-1-423/1849/marriage/8/witness3", "erast_ivanovich_nokin"))

person("olga_matveevna_nokina",
       mention("r1:Журавкино/57-1-405/1839/marriage/3/bride", "olga_matveevna_chudaeva"),
       mention("r1:Журавкино/57-1-405/1839/birth/f43/mother", "olga_matveevna_nokina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m33/mother", "olga_matveevna_nokina"))

# ai: Дочь Ераста Ивановича Нокина, первый ребёнок после венчания 22.01.1839: родилась 7.11.1839
# ai: (женская № 43), умерла 18.08.1840 (женская № 7), «полгода».
person("stepanida_erastovna_nokina",
       mention("r1:Журавкино/57-1-405/1839/birth/f43/child", "stepanida_erastovna_nokina"),
       mention("r1:Журавкино/57-1-406/1840/death/f7/deceased", "stepanida_erastovna"))

person("hariton_erastovich_nokin",
       mention("r1:Журавкино/57-6-225/1841/birth/m33/child", "hariton_erastovich_nokin"),
       mention("r1:Журавкино/57-1-409/1842/death/m6/deceased", "hariton_erastovich_nokin"))

person("ivan_sergeevich_nokin_1841",
       mention("r1:Журавкино/57-6-225/1841/birth/m23/child", "ivan_sergeevich_nokin"),
       mention("r1:Журавкино/57-1-409/1842/death/m21/deceased", "ivan_sergeevich_nokin"))

# ai: Родилась в 1842 году, в ревизии 1850-го (двор 16) «Афимья Кузьмина», 8 лет. Двор пишут и
# ai: Нокиными, и Атаевыми.
person("efimija_kuzminichna_nokina",
       mention("r1:Журавкино/57-1-409/1842/birth/f20/child", "efimija_kuzminichna_nokina"),
       mention("r1:Журавкино/12-1-1767/1850/household/16/member12", "efimija_kuzminichna_ataeva"),
       name=Name(aliases=["Атаева"]))

# ai: Родилась 14.06.1839 (женская № 23), умерла 9.04.1842 (женская № 8), «3 года».
person("agrippina_sergeevna_nokina",
       mention("r1:Журавкино/57-1-405/1839/birth/f23/child", "agrippina_sergeevna_nokina"),
       mention("r1:Журавкино/57-1-409/1842/death/f8/deceased", "agrippina_sergeevna"))

# ai: Родилась 17.03.1839; в ревизии 1850 года (двор 16) ей 11 лет. Двор пишут и Нокиными, и
# ai: Атаевыми.
person("darja_kuzminichna_1839",
       mention("r1:Журавкино/57-1-405/1839/birth/f12/child", "darja_kuzminichna_nokina"),
       mention("r1:Журавкино/12-1-1767/1850/household/16/member11", "darja_kuzminichna_ataeva"),
       name=Name(aliases=["Атаева"]))
