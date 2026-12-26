# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Name, Reject, mention, person

person("kuzma_gordeevich_denjapin",
       mention("r1:Журавкино/57-1-395/1817/birth/m14/child", "kuzma_gordeevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/26/member7", "kuzma_korneevich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/2/groom", "kuzma_gordeevich_denjapin"),
       mention("r1:Журавкино/57-6-181/1838/birth/m13/father", "kuzma_gordeevich_denjapin"),
       mention("r1:Журавкино/57-1-406/1840/birth/m4/father", "kuzma_korneevich_denjapin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f8/father", "kuzma_gordeevich_denjapin"),
       mention("r1:Журавкино/12-1-1767/1850/household/29/member8", "kuzma_gordeevich"),
       name=Name(aliases=["Корнеевич"]))

person("sergej_gordeevich",
       mention("r1:Журавкино/57-6-76/1811/birth/m12/child", "sergej_gordeevich"),
       mention("r1:Журавкино/57-6-134/1830/marriage/3/groom", "sergej_gordeevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m44/father", "sergej_korneevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/26/member5", "sergej_korneevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m26/father", "sergej_ignatievich_denjapin"),
       mention("r1:Журавкино/12-1-1767/1850/household/29/member7", "sergej_gordeevich"),
       name=Name(aliases=["Корнеевич", "Игнатиевич"]),
       reject=[Reject(Birth(Date(1811, 10, 10)))])

person("lev_ignatievich_denjapin",
       mention("r1:Журавкино/57-6-105/1822/marriage/4/groom", "lev_ignatievich"),
       mention("r1:Журавкино/57-6-105/1822/birth/f17/father", "lev_ignatievich"),
       mention("r1:Журавкино/57-6-114/1824/birth/f4/father", "lev_ignatievich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m22/father", "lev_ignatievich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f23/father", "lev_ignatievich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m13/father", "lev_ignatievich_denjapin"),
       mention("r1:Журавкино/12-1-1385/1834/household/26/member8", "lev_ignatievich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m10/father", "lev_ignatievich"),
       mention("r1:Журавкино/57-1-404/1835/death/m21/relative1", "lev_ignatievich_denjapin"),
       mention("r1:Журавкино/57-6-181/1838/birth/f17/father", "lev_ignatievich_denjapin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f8/father", "lev_ignatievich_denjapin"),
       mention("r1:Журавкино/57-6-225/1841/death/f23/relative1", "lev_ignatievich_denjapin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/16/witness3", "lev_ignatievich_denjapin"),
       mention("r1:Журавкино/12-1-1767/1850/household/29/member1", "lev_ignatievich"))

person("mihail_lvovich_denjapin",
       mention("r1:Журавкино/57-6-148/1832/birth/m13/child", "mihail_lvovich_denjapin"),
       mention("r1:Журавкино/12-1-1385/1834/household/26/member11", "mihail_lvovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/29/member4", "mihail_lvovich"))

person("praskovja_semenovna_denjapina",
       mention("r1:Журавкино/57-6-105/1822/marriage/4/bride", "praskovja_semenovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m13/mother", "praskovja_semenovna_denjapina"),
       mention("r1:Журавкино/12-1-1385/1834/household/26/member9", "praskovja"),
       mention("r1:Журавкино/57-1-404/1835/birth/m10/mother", "praskovja_semenovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f17/mother", "praskovja_semenovna_denjapina"),
       mention("r1:Журавкино/57-6-225/1841/birth/f8/mother", "praskovja_semenovna_denjapina"),
       mention("r1:Журавкино/12-1-1767/1850/household/29/member10", "praskovja_semenovna"))

# ai: Сын Андрея Игнатьевича Деняпина и Мелании Ивановны. В записи 1859 года (мужская № 11) он
# ai: «Черемизов», по двору деда со стороны матери.
person("anton_andreevich_denjapin",
       mention("r1:Журавкино/57-1-434/1859/birth/m11/child", "anton_andreevich_cheremizov"),
       name=Name(surname="Деняпин", aliases=["Черемизов"]))

# ai: Сын Игнатия Фёдоровича; вторая жена Мелания Ивановна. В 1837 году (женская № 8) отчество
# ai: написано «Гордеевич»: описка, Гордей — его брат. В 1859-м (мужская № 11) он «Черемизов», по
# ai: двору тестя.
person("andrej_ignatievich_denjapin",
       mention("r1:Журавкино/12-1-1385/1834/household/26/member14", "andrej_ignatievich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m16/father", "andrej_ignatievich_denjapin"),
       mention("r1:Журавкино/57-1-404/1835/death/m25/relative1", "andrej_ignatievich_denjapin"),
       mention("r1:Журавкино/57-6-172/1837/birth/f8/father", "andrej_gordeevich_denjapin"),
       mention("r1:Журавкино/57-6-181/1838/death/f13/relative1", "andrej_ignatievich_denjapin"),
       mention("r1:Журавкино/57-1-405/1839/birth/f13/father", "andrej_ignatievich_denjapin"),
       mention("r1:Журавкино/57-1-405/1839/birth/f31/godfather", "andrej_ignatievich_denjapin"),
       mention("r1:Журавкино/57-1-405/1839/death/f5/relative1", "andrej_ignatievich_denjapin"),
       mention("r1:Журавкино/57-1-406/1840/birth/f22/father", "andrej_ignatievich_denjapin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f7/godfather", "andrej_ignatievich_denjapin"),
       mention("r1:Журавкино/57-6-225/1841/death/f8/relative1", "andrej_ignatievich_denjapin"),
       mention("r1:Журавкино/12-1-1767/1850/household/29/member5", "andrej_ignatievich"),
       mention("r1:Журавкино/57-1-425а/1852/birth/f10/father", "andrej_ignatievich_denjapin"),
       mention("r1:Журавкино/57-6-378/1854/birth/m13/father", "andrej_ignatievich_denjapin"),
       mention("r1:Журавкино/57-1-425а/1856/birth/m34/father", "andrej_ignatievich"),
       mention("r1:Журавкино/57-1-434/1859/birth/m11/father", "andrej_ignatievich_cheremizov"),
       name=Name(aliases=["Гордеевич", "Черемизов"]))

person("fotij_andreevich_denjapin",
       mention("r1:Журавкино/57-1-404/1835/birth/m16/child", "fotij_andreevich_denjapin"),
       mention("r1:Журавкино/57-1-404/1835/death/m25/deceased", "fotij_andreevich_denjapin"))

person("prokopij_lvovich_denjapin",
       mention("r1:Журавкино/57-1-404/1835/birth/m10/child", "prokopij_lvovich"),
       mention("r1:Журавкино/57-1-404/1835/death/m21/deceased", "prokopij_lvovich_denjapin"))

person("marija_rodionovna_denjapina",
       mention("r1:Журавкино/12-1-1385/1834/household/26/member15", "marija"),
       mention("r1:Журавкино/57-1-404/1835/birth/m16/mother", "marija_rodionovna_denjapina"),
       mention("r1:Журавкино/57-6-172/1837/birth/f8/mother", "marija_rodionovna_denjapina"),
       mention("r1:Журавкино/57-1-405/1839/birth/f13/mother", "marija_rodionovna_denjapina"),
       mention("r1:Журавкино/57-1-406/1840/birth/f22/mother", "marija_rodionovna_denjapina"),
       mention("r1:Журавкино/12-1-1767/1850/household/29/member14", "marija_rodionovna"))

person("darja_evdokimovna_denjapina",
       mention("r1:Журавкино/57-1-395/1817/birth/f4/child", "darja_evdokimovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m13/godmother", "darja_evdokimovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/23/member4", "darja_evdokimovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m31/godmother", "darja_evdokimovna"),
       mention("r1:Журавкино/57-6-172/1837/marriage/2/bride", "darja_evdokimovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m13/mother", "darja_evdokimovna_denjapina"),
       mention("r1:Журавкино/57-1-406/1840/birth/m4/mother", "evdokija_evdokimovna_denjapina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f8/mother", "darja_evdokimovna_denjapina"),
       mention("r1:Журавкино/57-1-409/1842/birth/m15/godmother", "evdokija_evdokimovna_denjapina"),
       mention("r1:Журавкино/12-1-1767/1850/household/29/member16", "darja_evdokimovna"),
       name=Name(aliases=["Евдокия"]))

person("tit_kuzmich_denjapin",
       mention("r1:Журавкино/57-6-181/1838/birth/m13/child", "tit_kuzmich_denjapin"),
       mention("r1:Журавкино/12-1-1767/1850/household/29/member9", "tit_kuzmich"))

person("akilina_andreevna_denjapina",
       mention("r1:Журавкино/57-6-172/1837/birth/f8/child", "akilina_andreevna_denjapina"),
       mention("r1:Журавкино/57-6-181/1838/death/f13/deceased", "akilina_andreevna_denjapina"))

# ai: Дочь Льва Игнатьевича Деняпина, родилась 7.02.1824. С 1835 по 1842 год четырежды записана
# ai: восприемницей; в 1838-м (мужская № 26) ей четырнадцать лет. В 1843 году (№ 9) вышла за Якова
# ai: Дмитриевича Кемаева.
person("agafja_lvovna",
       mention("r1:Журавкино/57-6-114/1824/birth/f4/child", "agafja_lvovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/26/member12", "agafja_lvovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m16/godmother", "agafja_lvovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/f8/godmother", "agafja_lvovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m26/godmother", "agafja_lvovna"),
       mention("r1:Журавкино/57-1-409/1842/birth/f8/godmother", "agafja_lvovna_denjapina"))

person("ekaterina_pavlovna",
       mention("r1:Журавкино/57-6-134/1830/marriage/3/bride", "ekaterina_pavlovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m44/mother", "ekaterina_pavlovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/26/member6", "ekaterina"),
       mention("r1:Журавкино/57-6-181/1838/birth/m26/mother", "ekaterina_pavlovna_denjapina"),
       mention("r1:Журавкино/12-1-1767/1850/household/29/member15", "ekaterina_pavlovna"))

# ai: Дочь Ивана Антоновича Черемизова, родилась 1.01.1821. В 1843 году (№ 13) вышла за Емельяна
# ai: Игнатьевича Остапова, которого в том же году отдали в рекруты; солдаткой родила Ксению (1846)
# ai: и Мефодия (1849). Потом жена Андрея Игнатьевича Деняпина. Двор первого мужа носил две фамилии,
# ai: поэтому она и Остапова, и Игнашкина.
person("melanija_ivanovna_denjapina",
       mention("r1:Журавкино/57-6-102/1821/birth/f1/child", "melanija_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/69/member4", "melanija_ivanovna"),
       mention("r1:Журавкино/57-6-225/1841/birth/m16/godmother", "melanija_ivanovna_cherimizova"),
       mention("r1:Журавкино/57-6-245/1843/marriage/13/bride", "melanija_ivanovna_cheremizova"),
       mention("r1:Журавкино/57-1-416/1846/birth/f2/mother", "melanija_ivanovna_ignashkina"),
       mention("r1:Журавкино/57-1-423/1849/birth/m15/mother", "melanija_ivanovna_ostapova"),
       mention("r1:Журавкино/57-1-425а/1852/birth/f10/mother", "melanija_ivanovna_denjapina"),
       mention("r1:Журавкино/57-6-378/1854/birth/m13/mother", "melanija_ivanovna_denjapina"),
       mention("r1:Журавкино/57-1-425а/1856/birth/m34/mother", "melanija_ivanovna"),
       mention("r1:Журавкино/57-1-434/1859/birth/m11/mother", "melanija_ivanovna_cheremizova"),
       name=Name(surname="Деняпина", maiden="Черемизова", aliases=["Остапова", "Игнашкина", "Черимизова"]))

# ai: Родилась 25.04.1839 (женская № 13), умерла 30.07.1839 (женская № 5). В записи о смерти она
# ai: названа «Марьей», именем матери, и ей дан месяц вместо трёх; других детей этих лет у Андрея
# ai: Игнатьевича в живых не было.
person("mavra_andreevna_denjapina",
       mention("r1:Журавкино/57-1-405/1839/birth/f13/child", "mavra_andreevna_denjapina"),
       mention("r1:Журавкино/57-1-405/1839/death/f5/deceased", "marija_andreevna"))

person("anastasija_andreevna_denjapina",
       mention("r1:Журавкино/57-1-406/1840/birth/f22/child", "anastasija_andreevna_denjapina"),
       mention("r1:Журавкино/57-6-225/1841/death/f8/deceased", "anastasija_andreevna"))

# ai: Дочь Кузьмы Гордеевича Деняпина, родилась 16.02.1842 (женская № 8). В ревизии 1850 года (двор
# ai: 29) — «Авдотья Кузьмина», 8 лет.
person("evdokija_kuzminichna_denjapina",
       mention("r1:Журавкино/57-1-409/1842/birth/f8/child", "evdokija_kuzminichna_denjapina"),
       mention("r1:Журавкино/12-1-1767/1850/household/29/member17", "evdokija_kuzminichna"))

# ai: Дочь Льва Игнатьевича Деняпина: родилась 2.06.1838, умерла 25.10.1841, «3 года». Её старшая
# ai: сестра, тоже Акилина, родилась 1.06.1829.
person("akilina_lvovna_denjapina_1838",
       mention("r1:Журавкино/57-6-181/1838/birth/f17/child", "akilina_lvovna_denjapina"),
       mention("r1:Журавкино/57-6-225/1841/death/f23/deceased", "akilina_lvovna"))
