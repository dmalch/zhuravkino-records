# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("ksenija_ionovna_rychkova",
       mention("r1:Журавкино/57-1-405/1839/birth/f28/godmother", "ksenija_ionovna_rychkova"),
       mention("r1:Журавкино/57-1-405/1839/birth/f37/godmother", "ksenija_ionovna_rychkova"),
       mention("r1:Журавкино/57-6-225/1841/birth/f27/godmother", "ksenija_ionovna_rychkova"))

# ai: Жена Дмитрия Антоновича Рычкова. Отчество «Александровна» стоит только в записи 1836 года
# ai: (мужская № 20); в 1839 (мужская № 26), 1841 (женская № 33) и 1842 годах (мужская № 18) она
# ai: «Андреевна».
person("irina_aleksandrovna_rychkova",
       mention("r1:Журавкино/12-1-1378/1834/household/2д/member8", "irina"),
       mention("r1:Журавкино/57-6-168/1836/birth/m20/mother", "irina_aleksandrovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/m26/mother", "irina_andreevna_rychkova"),
       mention("r1:Журавкино/57-6-225/1841/birth/f33/godmother", "irina_andreevna_rychkova"),
       mention("r1:Журавкино/57-1-409/1842/birth/m18/mother", "irina_andreevna"),
       name=Name(aliases=["Андреевна"]))

# ai: Подкидыш в семье Ионы Тимофеевича: в ревизиях 1811, 1816 и 1834 годов он «Дмитрий Павлов»,
# ai: отчество там по крёстному отцу. В метрических книгах он Дмитрий Антонов. Человек один: в обоих
# ai: рядах записей первая жена Дарья, вторая Ирина, а сын Данила родился в 1829 году.
person("dmitrij_antonovich_rychkov",
       mention("r1:Журавкино/12-1-435;part-2/1811/household/4/member2", "dmitrij_pavlovich"),
       mention("r1:Журавкино/57-6-79а/1812/marriage/7/groom", "dmitrij_antonovich"),
       mention("r1:Журавкино/12-1-688/1816/household/4а/member2", "dmitrij_pavlovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m11/father", "dmitrij_antonovich"),
       mention("r1:Журавкино/57-6-100/1820/death/m14/relative1", "dmitrij_antonovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m4/godfather", "dmitrij_antonovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m52/father", "dmitrij_antonovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/2д/member2", "dmitrij_pavlovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m20/father", "dmitrij_antonovich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/7/witness2", "dmitrij_antonovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/m26/father", "dmitrij_antonovich_rychkov"),
       mention("r1:Журавкино/57-1-405/1839/marriage/6/witness4", "dmitrij_antonovich"),
       mention("r1:Журавкино/57-1-409/1842/birth/m18/father", "dmitrij_antonovich"),
       name=Name(aliases=["Павлович"]))

# ai: Первая жена Дмитрия Антоновича Рычкова.
person("darja_adrianovna",
       mention("r1:Журавкино/57-6-79а/1812/marriage/7/bride", "darja_adrianovna"),
       mention("r1:Журавкино/12-1-688/1816/household/4а/member7", "darja"),
       mention("r1:Журавкино/57-1-396/1819/death/f12/deceased", "darja_adrianovna"))

# ai: Родился 10.12.1829; в ревизии 1834 года (двор 2д) «Данила», 5 лет.
person("daniil_dmitrievich_rychkov",
       mention("r1:Журавкино/57-6-131/1829/birth/m52/child", "daniil_dmitrievich"),
       mention("r1:Журавкино/12-1-1378/1834/household/2д/member3", "daniil_dmitrievich"),
       name=Name(given="Даниил", surname="Рычков"))
