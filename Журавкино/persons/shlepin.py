# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Burial, CauseOfDeath, Date, Death, Known, Name, Reject, mention, person

person("iona_semenovich_shlepin",
       mention("r1:Журавкино/57-6-225/1841/birth/m18/child", "iona_semenovich_shlepin"),
       mention("r1:Журавкино/57-6-225/1841/death/m20/deceased", "iona_semenovich_shlepin"))

# ai: Шлепин, отец Варлаама, жениха 1840 года (№ 3). Его тёзка, тоже Фока Иванович Шлепин, — сын
# ai: Ивана Иакимовича (двор 9 ревизии 1834 года).
person("foka_ivanovich",
       mention("r1:Журавкино/12-1-229/1795/household/33/member16", "foka_ivanovich"),
       mention("r1:Журавкино/57-6-40а/1802/marriage/3/groom", "foka_ivanovich"),
       mention("r1:Журавкино/57-6-76/1810/birth/m1/father", "foka_ivanovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m13/father", "foka_ivanovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/f14/father", "foka_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/86/member2", "foka_ivanovich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/3/relative1", "foka_ivanovich_shlepin"),
       mention("r1:Журавкино/12-1-1767/1850/household/96/member2", "foka_ivanovich"))

person("juliana_ionovna_shlepina",
       mention("r1:Журавкино/57-1-406/1840/marriage/3/bride", "juliana_ivanovna"),
       mention("r1:Журавкино/57-6-245/1843/birth/m17/mother", "juliana_ionovna_shlepina"),
       mention("r1:Журавкино/12-1-1767/1850/household/96/member17", "juliana_ivanovna"),
       name=Name(aliases=["Ивановна"]))

person("foka_ivanovich_2",
       mention("r1:Журавкино/627-298-30/1794/marriage/2/groom", "foka_ivanovich"),
       mention("r1:Журавкино/12-1-229/1795/household/11/member11", "foka_ivanovich"),
       mention("r1:Журавкино/57-6-96/1818/death/m1/relative1", "foka_ivanovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/f3/father", "foka_ivanovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/f8/father", "foka_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/9/member2", "foka_ivanovich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/8/witness1", "foka_ivanovich_shlepin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/1/witness1", "foka_ivanovich_shlepin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/10/witness1", "foka_ivanovich_shlepin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/10/relative2", "foka_ivanovich_shumarin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/17/relative2", "foka_ivanovich_shlepin"),
       mention("r1:Журавкино/12-1-1767/1850/household/9/member1", "foka_ivanovich"),
       name=Name(surname="Шлепин", aliases=["Шумарин"]))

person("varvara_ivanovna_shlepina",
       mention("r1:Журавкино/57-6-118/1826/marriage/7/bride", "varvara_ivanovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f5/mother", "varvara_ivanovna_shlepina"),
       mention("r1:Журавкино/57-6-153/1833/death/f21/deceased", "varvara_ivanovna"))

person("semen_ivanovich_shlepin",
       mention("r1:Журавкино/57-6-52/1805/birth/m2/child", "semen_ivanovich"),
       mention("r1:Журавкино/57-6-102/1821/marriage/2/groom", "semen_ivanovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m3/father", "semen_ivanovich"),
       mention("r1:Журавкино/57-6-124/1827/death/m11/relative1", "semen_ivanovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m17/father", "semen_ivanovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m14/father", "semen_ivanovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m11/father", "semen_ivanovich_shlepin"),
       mention("r1:Журавкино/12-1-1385/1834/household/86/member12", "semen_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m9/father", "semen_ivanovich_shlepin"),
       mention("r1:Журавкино/57-6-181/1838/birth/f36/father", "semen_ivanovich_shlepin"),
       mention("r1:Журавкино/57-1-406/1840/marriage/3/witness3", "semen_ivanovich_shlepin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/1/witness3", "semen_ivanovich_shlepin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/12/relative1", "semen_shlepin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/17/witness3", "semen_ivanovich_shlepin"),
       mention("r1:Журавкино/?-?-?/1848/marriage/11/relative1", "semen_ivanovich_tishkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/97/member2", "semen_ivanovich"),
       mention("r1:Журавкино/57-6-367/1853/marriage/10/relative1", "semen_ivanovich_shlepin"),
       mention("r1:Журавкино/57-6-378/1854/marriage/8/witness2", "semen_ivanovich_shlepin"),
       name=Name(surname="Шлепин", aliases=["Тишкин"]))

person("fedor_semenovich_shlepin",
       mention("r1:Журавкино/57-6-153/1833/birth/m11/child", "fedor_semenovich_shlepin"),
       mention("r1:Журавкино/12-1-1385/1834/household/86/member17", "fedor_semenovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/97/member10", "fedor_semenovich"),
       mention("r1:Журавкино/57-6-367/1853/marriage/10/groom", "fedor_semenovich_shlepin"),
       mention("r1:Журавкино/57-6-407/1857/birth/m38/godfather", "fedor_semenovich_shlepin"),
       fixed=[Birth(Date(1833, 5, 12))])

# ai: Родилась около 1799 года: 35 лет в ревизии 1834-го, венчана в 1821-м. «36» лет в ревизии
# ai: 1850-го (двор 97) — описка.
person("irina_ignatievna_shlepina",
       mention("r1:Журавкино/57-6-90/1816/birth/f7/godmother", "irina_ignatievna"),
       mention("r1:Журавкино/57-6-102/1821/marriage/2/bride", "irina_ignatievna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m11/mother", "irina_ignatievna_shlepina"),
       mention("r1:Журавкино/12-1-1385/1834/household/86/member13", "irina"),
       mention("r1:Журавкино/57-6-168/1836/birth/m9/mother", "irina_ignatievna_shlepina"),
       mention("r1:Журавкино/57-6-181/1838/birth/f36/mother", "irina_ignatievna_shlepina"),
       mention("r1:Журавкино/12-1-1767/1850/household/97/member4", "irina_ignatievna"))

# ai: Родился 25.12.1810, крещён в январе 1811 года; ревизия 1850 года ставит 25.01.1811.
person("semen_fokich_shlepin",
       mention("r1:Журавкино/57-6-76/1810/birth/m1/child", "semen_fokich"),
       mention("r1:Журавкино/57-6-118/1826/marriage/7/groom", "semen_fokich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f5/father", "semen_fokich_shlepin"),
       mention("r1:Журавкино/12-1-1385/1834/household/86/member5", "semen_fokich"),
       mention("r1:Журавкино/57-1-404/1835/death/f13/relative1", "semen_fokich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f22/father", "semen_fokich_shlepin"),
       mention("r1:Журавкино/57-6-181/1838/birth/m4/father", "semen_fokich_shlepin"),
       mention("r1:Журавкино/57-6-181/1838/death/m11/relative1", "semen_fokich_shlepin"),
       mention("r1:Журавкино/57-1-405/1839/birth/f27/father", "semen_fokich_shlepin"),
       mention("r1:Журавкино/57-6-225/1841/birth/m18/father", "semen_fokich_shlepin"),
       mention("r1:Журавкино/57-6-225/1841/death/m20/relative1", "semen_fokich_shlepin"),
       mention("r1:Журавкино/12-1-1767/1850/household/96/member3", "semen_fokich"),
       reject=[Reject(Birth(Date(1811, 1, 25)))])

person("irina_semenovna_shlepina",
       mention("r1:Журавкино/57-6-153/1833/birth/f5/child", "irina_semenovna_shlepina"),
       mention("r1:Журавкино/12-1-1385/1834/household/86/member7", "irina_semenovna"),
       mention("r1:Журавкино/57-1-404/1835/death/f13/deceased", "irina_semenovna"))

person("polikarp_semenovich_shlepin",
       mention("r1:Журавкино/57-6-168/1836/birth/m9/child", "polikarp_semenovich_shlepin"),
       mention("r1:Журавкино/12-1-1767/1850/household/97/member11", "polikarp_semenovich"))

person("justina_semenovna_shlepina",
       mention("r1:Журавкино/57-6-168/1836/birth/f22/child", "justina_semenovna_shlepina"),
       mention("r1:Журавкино/12-1-1767/1850/household/96/member12", "justina_semenovna"))

person("evdokija_sergeevna_shlepina",
       mention("r1:Журавкино/12-1-1385/1834/household/86/member6", "evdokija"),
       mention("r1:Журавкино/57-6-168/1836/birth/f22/mother", "evdokija_sergeevna_shlepina"),
       mention("r1:Журавкино/57-6-181/1838/birth/m4/mother", "evdokija_sergeevna_shlepina"),
       mention("r1:Журавкино/57-1-405/1839/birth/f27/mother", "evdokija_sergeevna_shlepina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m18/mother", "evdokija_sergeevna_shlepina"),
       mention("r1:Журавкино/12-1-1767/1850/household/96/member10", "evdokija_sergeevna"))

person("terentij_fokich_shlepin",
       mention("r1:Журавкино/57-1-395/1817/birth/m13/child", "terentij_fokich"),
       mention("r1:Журавкино/12-1-1385/1834/household/86/member9", "terentij_fokich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/5/groom", "terentij_fokich_shlepin"),
       mention("r1:Журавкино/57-6-181/1838/birth/f19/godfather", "terentij_fokich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f15/father", "terentij_fokich_shlepin"),
       mention("r1:Журавкино/57-1-405/1839/death/f15/relative1", "terentij_fokich_shlepin"),
       mention("r1:Журавкино/57-1-406/1840/birth/f24/godfather", "terentij_fokich_shlepin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f4/father", "terentij_fokich_shlepin"),
       mention("r1:Журавкино/57-6-225/1841/birth/m20/godfather", "terentij_fokich_shlepin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/12/witness4", "terentij_fokich_shlepin"),
       mention("r1:Журавкино/57-6-245/1843/birth/m26/father", "terentij_fokich_shlepin"),
       mention("r1:Журавкино/57-6-245/1843/birth/m14~май/godfather", "terentij_fokich_shlepin"),
       mention("r1:Журавкино/57-6-245/1843/birth/f14/godfather", "terentij_fokich_shlepin"),
       mention("r1:Журавкино/12-1-1767/1850/household/96/member5", "terentij_fokich"),
       mention("r1:Журавкино/57-6-367/1853/birth/m4/father", "terentij_fokich_shlepin"),
       mention("r1:Журавкино/57-6-422/1858/birth/m15/father", "terentij_fokich"),
       mention("r1:Журавкино/57-6-441/1860/marriage/6/witness1", "terentij_fokich_shlepin"))

person("manuil_varlaamovich_shlepin",
       mention("r1:Журавкино/57-6-245/1843/birth/m17/child", "manuil_varlaamovich_shlepin"),
       mention("r1:Журавкино/12-1-1767/1850/household/96/member8", "manuil_varlaamovich"),
       reject=[Reject(Birth(Date(1843, 7, 11)))],
       known=[Known(Name(surname="Шлёпин"), Death(Date(1911, 1, 20), place="Журавкино"), Burial(Date(1911, 1, 21), place="Журавкино"), CauseOfDeath("естественная"))])

person("kliment_semenovich_shlepin",
       mention("r1:Журавкино/57-6-181/1838/birth/m4/child", "kliment_semenovich_shlepin"),
       mention("r1:Журавкино/57-6-181/1838/death/m11/deceased", "kliment_semenovich_shlepin"))

# ai: Дочь Терентия Фокича, родилась в мае и умерла в октябре 1839 года.
person("glikerija_terentevna_shlepina",
       mention("r1:Журавкино/57-1-405/1839/birth/f15/child", "glikerija_terentevna_shlepina"),
       mention("r1:Журавкино/57-1-405/1839/death/f15/deceased", "glikerija_terentevna"))

# ai: Дочь Терентия Фокича, родилась 13.02.1841 (женская № 4). В ревизии 1850 года (двор 96)
# ai: «Авдотья», 7 лет: возраст занижен, в 1843 году родился её брат Адриан.
person("evdokija_terentevna_shlepina",
       mention("r1:Журавкино/57-6-225/1841/birth/f4/child", "evdokija_terentevna_shlepina"),
       mention("r1:Журавкино/12-1-1767/1850/household/96/member16", "evdokija_terentevna"))

# ai: Дочь Семёна Шлепина, родилась в 1839 году; в ревизии 1850-го (двор 96) записана в его семье.
person("marija_semenovna",
       mention("r1:Журавкино/57-1-405/1839/birth/f27/child", "marina_semenovna_shlepina"),
       mention("r1:Журавкино/12-1-1767/1850/household/96/member13", "marija_semenovna"),
       name=Name(given="Мария", aliases=["Марина"]))

person("varvara_dmitrievna",
       mention("r1:Журавкино/57-6-168/1836/marriage/5/bride", "varvara_dmitrievna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f15/mother", "varvara_dmitrievna_shlepina"),
       mention("r1:Журавкино/57-6-225/1841/birth/f4/mother", "varvara_dmitrievna_shlepina"),
       mention("r1:Журавкино/57-6-245/1843/birth/m26/mother", "varvara_dmitrievna_shlepina"),
       mention("r1:Журавкино/12-1-1767/1850/household/96/member15", "varvara_dmitrievna"),
       mention("r1:Журавкино/57-6-367/1853/birth/m4/mother", "varvara_dmitrievna_shlepina"),
       mention("r1:Журавкино/57-6-422/1858/birth/m15/mother", "varvara_dmitrievna"))

# ai: Фамилия по отцу — Шлепин; «Тишкин» в венчании 1848 года (№ 11).
person("nikita_semenovich_tishkin",
       mention("r1:Журавкино/12-1-1385/1834/household/86/member14", "nikita_semenovich"),
       mention("r1:Журавкино/57-1-409/1842/marriage/12/groom", "nikita_semenovich_shlepin"),
       mention("r1:Журавкино/?-?-?/1848/marriage/11/groom", "nikita_semenovich_tishkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/97/member3", "nikita_semenovich"),
       mention("r1:Журавкино/57-6-397/1856/marriage/20/witness3", "nikita_semenovich_shlepin"),
       name=Name(aliases=["Тишкин"]))

person("varlaam_fokich",
       mention("r1:Журавкино/12-1-1385/1834/household/86/member10", "varlaam_fokich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/3/groom", "varlaam_fokich_shlepin"),
       mention("r1:Журавкино/57-6-245/1843/birth/m17/father", "varlaam_fokich_shlepin"),
       mention("r1:Журавкино/57-6-304/1847/birth/m18/godfather", "varlaam_fokich_shlepin"),
       mention("r1:Журавкино/?-?-?/1848/birth/f35/godfather", "varlaam_fokich_shlepin"),
       mention("r1:Журавкино/12-1-1767/1850/household/96/member7", "varlaam_fokich"),
       mention("r1:Журавкино/57-1-426/1851/birth/f6/godfather", "varlaam_fokich_shlepin"),
       mention("r1:Журавкино/57-1-425а/1852/birth/m37/godfather", "varlaam_fokich_shlepin"),
       mention("r1:Журавкино/57-1-425а/1856/birth/m22/godfather", "varlaam_fokich"))

person("ekaterina_grigorevna_shlepina",
       mention("r1:Журавкино/57-7-81/1907/birth/f17/godmother", "ekaterina_grigorevna_sandina"),
       mention("r1:Журавкино/57-8-87/1909/birth/f59/godmother", "ekaterina_grigorevna_shlepina"),
       mention("r1:Журавкино/57-8-87/1911/birth/m66/godmother", "ekaterina_grigorevna_shlepina"),
       mention("r1:Журавкино/57-8-87/1914/birth/m12/godmother", "ekaterina_grigorevna_shlepina"),
       mention("r1:Журавкино/57-4-1244/1915/birth/m28/mother", "ekaterina_grigorevna_shlepina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1225/person", "ekaterina_grigorevna_shlepina"),
       name=Name(surname="Шлепина"),
       known=[Known(Name(maiden="Сандина")), Known(Birth(Date(1874, 1, range='between', end_year=1891, end_month=12)))])

# ai: Сын Терентия Фокича и Варвары Дмитриевны, родился в 1843 году; в ревизии 1850-го он «Андрей».
person("adrian_terentevich_shlepin",
       mention("r1:Журавкино/57-6-245/1843/birth/m26/child", "adrian_terentevich_shlepin"),
       mention("r1:Журавкино/12-1-1767/1850/household/96/member6", "andrej_terentevich"))

person("mavra_fokichna",
       mention("r1:Журавкино/57-1-409/1842/marriage/17/bride", "mavra_fokichna_shlepina"),
       mention("r1:Журавкино/12-1-1767/1850/household/89/member11", "mavra_fokichna"),
       mention("r1:Журавкино/57-6-422/1858/birth/m15/godmother", "mavra_fokichna_chudaeva"))

person("mavra_fokichna_shlepina",
       mention("r1:Журавкино/57-1-405/1839/birth/f15/godmother", "mavra_fokichna_shlepina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m2/godmother", "mavra_fokichna_shlepina"),
       mention("r1:Журавкино/57-6-225/1841/birth/f4/godmother", "mavra_fokichna_shlepina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m18/godmother", "mavra_fokichna_shlepina"))

person("praskovja_antonovna_shlepina",
       mention("r1:Журавкино/57-7-81/1903/birth/f54/godmother", "praskovja_antonovna_shlepina"),
       mention("r1:Журавкино/57-8-87/1909/birth/m55/godmother", "praskovja_antonovna_shlepina"))

person("egor_nikitich_shlepin",
       mention("r1:Журавкино/627-298-56/1880/marriage/20/witness3", "egor_nikitich_shlepin"),
       mention("r1:Журавкино/57-7-81/1905/marriage/5/witness2", "egor_nikitich_shlepin"))

person("timofej_jakovlevich_shlepin",
       mention("r1:Журавкино/57-4-1244/1915/birth/m28/father", "timofej_jakovlevich_shlepin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1224/person", "timofej_jakovlevich_shlepin"))

person("marija_petrovna_suraeva",
       mention("r1:Журавкино/57-7-81/1906/marriage/38/bride", "marija_petrovna_shlepina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/760/person", "marija_petrovna_suraeva"))
