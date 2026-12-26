# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Baptism, Birth, Date, Name, mention, person

person("_1850_10_01_pavel_sozonovich_rs_9_3_family_member",
       mention("r1:Журавкино/12-1-1767/1850/household/9/member3", "pavel_sozonovich"),
       name=Name(given="Потап", patronymic="Созонтович", surname="Шумарин"),
       fixed=[Birth(Date(1844, 12, 16), place="Журавкино"), Baptism(Date(1844, 12, 17), place="Журавкино")])

# ai: Шумарин; в ревизиях без фамилии: в метрические книги села фамилии дворов входят около 1839
# ai: года.
person("pavel_terentievich",
       mention("r1:Журавкино/57-1-391/1809/birth/m1/godfather", "pavel_terentevich"),
       mention("r1:Журавкино/57-6-76/1811/marriage/1/groom", "pavel_terentevich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m1/father", "pavel_terentevich"),
       mention("r1:Журавкино/57-1-396/1819/death/m14/relative1", "pavel_terentevich"),
       mention("r1:Журавкино/57-6-100/1820/birth/f5/father", "pavel_terentevich"),
       mention("r1:Журавкино/57-6-100/1820/death/f7/relative1", "pavel_terentevich"),
       mention("r1:Журавкино/57-6-100/1820/death/m9/relative1", "pavel_terentevich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m10/godfather", "pavel_terentevich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f7/father", "pavel_terentevich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m5/godfather", "pavel_terentevich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m10/godfather", "pavel_terentevich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m2/godfather", "pavel_terentevich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m9/father", "pavel_terentevich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m17/godfather", "pavel_terentevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f24/father", "pavel_terentevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m25/godfather", "pavel_terentevich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m10/godfather", "pavel_terentevich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/9/witness2", "pavel_terentevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m20/father", "pavel_terentevich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f24/father", "pavel_terentevich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/14/witness1", "pavel_terentevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m1/godfather", "pavel_terentevich"),
       mention("r1:Журавкино/57-6-153/1833/death/f19/relative1", "pavel_terentevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/19/member2", "pavel_terentevich"),
       mention("r1:Журавкино/57-1-405/1839/marriage/10/witness1", "pavel_terentevich_shumarin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/8/relative1", "pavel_terentevich_shumarin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/7/witness1", "pavel_terentevich_shumarin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/11/witness1", "pavel_terentevich_shumarin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/12/witness1", "pavel_terentevich_shumarin"),
       mention("r1:Журавкино/57-6-245/1843/marriage/13/witness2", "pavel_terentevich_shumarin"),
       mention("r1:Журавкино/12-1-1767/1850/household/19/member1", "pavel_terentevich"))

person("marija_semenovna_shumarina",
       mention("r1:Журавкино/57-6-148/1832/birth/f5/child", "marija_semenovna_shumarina"),
       mention("r1:Журавкино/12-1-1385/1834/household/19/member16", "marija_semenovna"),
       mention("r1:Журавкино/57-1-404/1835/death/f5/deceased", "marija_semenovna"))

person("semen_ivanovich_shumarin",
       mention("r1:Журавкино/57-6-118/1826/birth/m3/godfather", "semen_ivanovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m17/godfather", "semen_ivanovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m41/father", "semen_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m4/godfather", "semen_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f5/father", "semen_ivanovich_shumarin"),
       mention("r1:Журавкино/12-1-1385/1834/household/19/member13", "semen_ivanovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m4/father", "semen_ivanovich_gorshkov"),
       mention("r1:Журавкино/57-1-404/1835/death/f5/relative1", "semen_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m2/relative1", "semen_ivanovich_gorshkov"),
       mention("r1:Журавкино/57-6-168/1836/birth/m9/godfather", "semen_ivanovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f2/godfather", "semen_ivanovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m26/father", "semen_ivanovich_gorshkov"),
       mention("r1:Журавкино/57-6-181/1838/birth/f36/godfather", "semen_ivanovich_gorshkov"),
       mention("r1:Журавкино/57-1-405/1839/birth/f29/godfather", "semen_ivanovich_shumarin"),
       mention("r1:Журавкино/57-1-409/1842/birth/m10/father", "semen_ivanovich_garshkov"),
       mention("r1:Журавкино/57-1-409/1842/birth/f13/godfather", "semen_ivanovich_garshkov"),
       mention("r1:Журавкино/12-1-1767/1850/household/20/member2", "semen_ivanovich"),
       mention("r1:Журавкино/57-6-367/1853/marriage/10/witness1", "semen_ivanovich_gorshkov"),
       name=Name(surname="Шумарин", aliases=["Горшков", "Гаршков"]))

person("darja_pavlovna",
       mention("r1:Журавкино/57-6-102/1821/birth/f7/child", "darja_pavlovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/19/member8", "darja_pavlovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m26/godmother", "darja_pavlovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f13/godmother", "darja_pavlovna_shumarina"),
       mention("r1:Журавкино/57-1-406/1840/birth/f22/godmother", "darja_pavlovna_shumarina"),
       mention("r1:Журавкино/57-1-409/1842/birth/m10/godmother", "darja_pavlovna_shumarina"))

# ai: Родилась 24.06.1827; в 1842 году (женская № 10), четырнадцати лет, крестила у Егора Павловича
# ai: Шумарина, по отчеству — брата.
person("fevronija_pavlovna",
       mention("r1:Журавкино/57-6-124/1827/birth/f24/child", "fevronija_pavlovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/19/member9", "fevronija_pavlovna"),
       mention("r1:Журавкино/57-1-409/1842/birth/f10/godmother", "fevronija_pavlovna_shumarina"))

person("irina_fokichna_shumarina",
       mention("r1:Журавкино/57-1-405/1839/birth/f6/godmother", "irina_fokichna_shumarina"),
       mention("r1:Журавкино/57-1-405/1839/birth/f29/godmother", "irina_fokichna_shumarina"),
       mention("r1:Журавкино/57-1-405/1839/birth/m16/godmother", "irina_fokichna_shumarina"),
       mention("r1:Журавкино/57-1-406/1840/birth/m15/godmother", "irina_fokichna_shumarina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m11/godmother", "irina_fokichna_shumarina"))

# ai: Дочь Игната, 12 лет в ревизии 1834 года (двор 87); венчана в апреле 1841 года, 19 лет, в
# ai: ревизии 1850-го (двор 19) записана в доме мужа.
person("marija_ignatievna_astapova",
       mention("r1:Журавкино/12-1-1385/1834/household/87/member5", "marija_ignatievna"),
       mention("r1:Журавкино/57-6-225/1841/marriage/8/bride", "marija_ignatievna_astapova"),
       mention("r1:Журавкино/57-1-409/1842/birth/f10/mother", "marija_ignatievna_shumarina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f28/godmother", "marija_ignatievna_shumarina"),
       mention("r1:Журавкино/12-1-1767/1850/household/19/member8", "marija_ignatievna"))

# ai: Сын Павла Терентьевича, родился 16.04.1823 (мужская № 9), жених 1841 года (№ 8). Дважды
# ai: крестил у Никона Андреевича Апарина вместе с Евдокией Ивановной Чижаевой: в 1840 году (женская
# ai: № 12) он «Шумарин», в 1842-м (женская № 34) «Тишкин».
person("egor_pavlovich_shumarin",
       mention("r1:Журавкино/57-1-397/1823/birth/m9/child", "georgij_pavlovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/19/member5", "egor_pavlovich"),
       mention("r1:Журавкино/57-1-406/1840/birth/f12/godfather", "egor_pavlovich_shumarin"),
       mention("r1:Журавкино/57-6-225/1841/birth/m4/godfather", "egor_pavlovich_shumarin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f9/godfather", "egor_pavlovich_shumarin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/8/groom", "egor_pavlovich_shumarin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f10/father", "egor_pavlovich_shumarin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f34/godfather", "egor_pavlovich_tishkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/19/member2", "egor_pavlovich"),
       name=Name(aliases=["Егор", "Тишкин"]),
       fixed=[Birth(Date(1823, 4, 16))])
