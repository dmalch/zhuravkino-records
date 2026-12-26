# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Name, Reject, mention, person

# ai: Жена Каллиника Алексеевича Дырина, венчаны в 1840 году (№ 13).
person("elena_savelevna_dyrina",
       mention("r1:Журавкино/57-1-406/1840/marriage/13/bride", "elena_savelevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/37/member5", "elena_savelevna_dyrina"))

person("marija_fedorovna_dyrina",
       mention("r1:Журавкино/57-1-406/1840/birth/f13/child", "marija_fedorovna_dyrina"),
       mention("r1:Журавкино/12-1-1767/1850/household/72/member16", "marija_fedorovna"))

person("maksim_fedorovich_dyrin",
       mention("r1:Журавкино/12-1-229/1795/household/20/member7", "maksim_fedorovich"),
       mention("r1:Журавкино/1049-10-90/1799/birth/m1/godfather", "maksim_fedorovich"),
       mention("r1:Журавкино/57-6-36/1801/marriage/5/groom", "maksim_fedorovich"),
       mention("r1:Журавкино/57-6-40а/1802/birth/m6/father", "maksim_fedorovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/f7/father", "maksim_fedorovich"),
       mention("r1:Журавкино/57-6-63а/1807/death/f3/relative1", "maksim_fedorovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m3/father", "maksim_fedorovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m12/godfather", "maksim_fedorovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m1/godfather", "maksim_fedorovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m5/godfather", "maksim_fedorovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/f8/father", "maksim_fedorovich"),
       mention("r1:Журавкино/57-1-395/1817/marriage/7/witness2", "maksim_fedorovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m1/godfather", "maksim_fedorovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m4/father", "maksim_fedorovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m11/father", "maksim_fedorovich"),
       mention("r1:Журавкино/57-1-397/1823/marriage/3/witness2", "maksim_fedorovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m29/father", "maksim_fedorovich"),
       mention("r1:Журавкино/57-6-134/1830/death/f9/relative1", "maksim_fedorovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f37/godfather", "maksim_fedorovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/11/witness2", "maksim_fedorovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/15/witness1", "maksim_fedorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/34/member2", "maksim_fedorovich"),
       mention("r1:Журавкино/57-1-404/1835/marriage/2/witness1", "maksim_fedorovich"),
       mention("r1:Анаево/57-1-404/1835/marriage/13/relative1", "maksim_fedorovich_dyrin"),
       mention("r1:Журавкино/57-6-181/1838/marriage/8/witness1", "maksim_fedorovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/37/member1", "maksim_fedorovich_dyrin"))

person("lavrentij_maksimovich_dyrin",
       mention("r1:Журавкино/57-6-102/1821/birth/m11/child", "lavrentij_maksimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/34/member16", "lavrentij_maksimovich"),
       mention("r1:Журавкино/57-1-405/1839/death/m11/deceased", "lavrentij_maksimovich_dyrin"),
       mention("r1:Журавкино/12-1-1767/1850/household/37/member10", "lavrentij_maksimovich_dyrin"))

person("ekaterina_ivanovna_dyrina",
       mention("r1:Журавкино/57-6-153/1833/birth/m32/mother", "ekaterina_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/34/member6", "ekaterina"),
       mention("r1:Журавкино/57-1-404/1835/birth/m28/mother", "ekaterina_ivanovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f10/mother", "ekaterina_ivanovna_dyrina"),
       mention("r1:Журавкино/12-1-1767/1850/household/37/member4", "ekaterina_ivanovna_dyrina"))

# ai: Родилась и умерла в 1839 году.
person("evdokija_alekseevna_3",
       mention("r1:Журавкино/57-1-405/1839/birth/f10/child", "evdokija_alekseevna_dyrina"),
       mention("r1:Журавкино/57-1-405/1839/death/f10/deceased", "evdokija_alekseevna"))

person("aleksej_maksimovich_dyrin",
       mention("r1:Журавкино/57-6-40а/1802/birth/m6/child", "aleksej_maksimovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m25/father", "aleksej_maksimovich"),
       mention("r1:Журавкино/57-6-100/1820/death/m1/relative1", "aleksej_maksimovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/f3/father", "aleksej_maksimovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f2/father", "aleksej_maksimovich"),
       mention("r1:Журавкино/57-6-131/1829/marriage/1/witness2", "aleksej_maksimovich"),
       mention("r1:Журавкино/57-6-134/1830/marriage/5/witness2", "aleksej_maksimovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m32/father", "aleksej_maksimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/34/member5", "aleksej_maksimovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m28/father", "aleksej_maksimovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m13/relative1", "aleksej_maksimovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f10/father", "aleksej_maksimovich_dyrin"),
       mention("r1:Журавкино/57-1-405/1839/death/f10/relative1", "aleksej_maksimovich_dyrin"),
       mention("r1:Журавкино/57-1-406/1840/marriage/3/witness2", "aleksej_maksimovich_dyrin"),
       mention("r1:Журавкино/57-1-406/1840/marriage/13/relative1", "aleksej_maksimovich_dyrin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/4/witness1", "aleksej_maksimovich_dyrin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/9/witness2", "aleksej_maksimovich_dyrin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/11/witness2", "aleksej_maksimovich_dyrin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/20/witness2", "aleksej_maksimovich_dyrin"),
       mention("r1:Журавкино/57-1-413/1845/marriage/17/witness1", "aleksej_maksimovich_dyrin"),
       mention("r1:Журавкино/12-1-1767/1850/household/37/member2", "aleksej_maksimovich_dyrin"))

person("nikifor_maksimovich_dyrin",
       mention("r1:Журавкино/57-1-396/1819/birth/m4/child", "nikifor_maksimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/34/member15", "nikifor_maksimovich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/11/groom", "nikifor_maksimovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m29/father", "nikifor_maksimovich_dyrin"),
       mention("r1:Журавкино/57-6-181/1838/death/m18/relative1", "nikifor_maksimovich_dyrin"),
       mention("r1:Журавкино/57-1-405/1839/birth/f36/father", "nikifor_maksimovich_dyrin"),
       mention("r1:Журавкино/57-6-225/1841/birth/m40/father", "nikifor_maksimovich_dyrin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/11/witness3", "nikifor_maksimovich_dyrin"),
       mention("r1:Журавкино/?-?-?/1848/birth/f28/godfather", "nikifor_maksimovich_dyrin"),
       mention("r1:Журавкино/12-1-1767/1850/household/37/member8", "nikifor_maksimovich_dyrin"),
       mention("r1:Журавкино/57-6-367/1853/birth/m23/godfather", "nikifor_maksimovich_dyrin"))

person("vera_nikiforovna_dyrina",
       mention("r1:Журавкино/57-1-405/1839/birth/f36/child", "vera_nikiforovna_dyrina"),
       mention("r1:Журавкино/12-1-1767/1850/household/37/member13", "vera_nikiforovna_dyrina"))

person("agafja_perfilovna_dyrina",
       mention("r1:Журавкино/57-6-134/1830/birth/f16/godmother", "agafja_perfilovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m7/godmother", "agafja_perfilovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f21/godmother", "agafja_perfilovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m29/godmother", "agafja_perfilovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m7/godmother", "agafja_perfilovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f8/godmother", "agafja_perfilovna"),
       mention("r1:Журавкино/57-6-168/1836/marriage/11/bride", "agafja_perfilovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m8/godmother", "agafja_perfilovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m29/mother", "agafja_perfilovna_dyrina"),
       mention("r1:Журавкино/57-6-181/1838/birth/m27/godmother", "agafja_perfilovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f38/godmother", "agafja_perfilovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f36/mother", "agafja_perfilovna_dyrina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m40/mother", "agafja_perfilovna_dyrina"),
       mention("r1:Журавкино/12-1-1767/1850/household/37/member12", "agafja_prokopievna_dyrina"),
       name=Name(aliases=["Прокопиевна"]))

person("darja_maksimovna_dyrina",
       mention("r1:Журавкино/57-6-90/1816/birth/f8/child", "darja_maksimovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m32/godmother", "darja_maksimovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/34/member4", "darja_maksimovna"),
       mention("r1:Анаево/57-1-404/1835/marriage/13/bride", "darja_maksimovna_dyrina"))

person("naum_nikiforovich_dyrin",
       mention("r1:Журавкино/57-6-172/1837/birth/m29/child", "naum_nikiforovich_dyrin"),
       mention("r1:Журавкино/57-6-181/1838/death/m18/deceased", "naum_nikiforovich_dyrin"))

person("longin_agafonovich",
       mention("r1:Журавкино/57-1-391/1810/birth/m19/child", "longin_agafonovich"),
       mention("r1:Журавкино/57-6-134/1830/marriage/2/groom", "longin_agafonovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m20/father", "longin_agafonovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/63/member9", "longin_agafonovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m5/godfather", "longin_agafonovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f10/godfather", "longin_agafonovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f13/father", "longin_agafonovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f2/godfather", "longin_agafonovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m36/father", "longin_agafonovich"),
       mention("r1:Журавкино/57-6-225/1841/birth/m30/father", "longin_agafonovich"),
       mention("r1:Журавкино/57-1-409/1842/death/m10/relative1", "longin_agafonovich_dyrin"),
       mention("r1:Журавкино/57-6-245/1843/marriage/13/witness4", "longin_agafonovich_dyrin"),
       mention("r1:Журавкино/12-1-1767/1850/household/72/member1", "longin_agafonovich"))

person("fedor_agafonovich_dyrin",
       mention("r1:Журавкино/57-6-80/1813/birth/m15/child", "fedor_agafonovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/11/groom", "fedor_agafonovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f8/father", "fedor_agafonovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/63/member12", "fedor_agafonovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m40/father", "fedor_agafonovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m7/godfather", "fedor_agafonovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m20/relative1", "fedor_agafonovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m23/father", "fedor_agafonovich_dyrin"),
       mention("r1:Журавкино/57-6-181/1838/birth/m33/godfather", "fedor_agafonovich"),
       mention("r1:Журавкино/57-1-405/1839/death/m12/relative1", "fedor_agafonovich_dyrin"),
       mention("r1:Журавкино/57-1-406/1840/birth/f13/father", "fedor_agafonovich_dyrin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/9/witness4", "fedor_agafonovich_dyrin"),
       mention("r1:Журавкино/57-1-409/1842/birth/m19/godfather", "fedor_agafonovich_dyrin"),
       mention("r1:Журавкино/12-1-1767/1850/household/72/member5", "fedor_agafonovich"),
       reject=[Reject(Birth(Date(1813, 5, 16)))])

person("daniil_alekseevich",
       mention("r1:Журавкино/57-6-153/1833/birth/m32/child", "daniil_alekseevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/34/member9", "daniil_alekseevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/37/member7", "daniil_alekseevich_dyrin"))

person("evdokija_konstantinovna",
       mention("r1:Журавкино/57-6-148/1832/marriage/11/bride", "evdokija_konstantinovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f8/mother", "evdokija_konstantinovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/63/member13", "evdokija"),
       mention("r1:Журавкино/57-6-168/1836/birth/m40/mother", "evdokija_konstantinovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m23/mother", "evdokija_konstantinovna_dyrina"),
       mention("r1:Журавкино/57-1-406/1840/birth/f13/mother", "evdokija_konstantinovna_dyrina"),
       mention("r1:Журавкино/12-1-1767/1850/household/72/member13", "evdokija_konstantinovna"))

# ai: Дырин, жених 1840 года (№ 13), жена Елена Савельевна.
person("kallinik_alekseevich",
       mention("r1:Журавкино/12-1-1385/1834/household/34/member7", "kallinik_alekseevich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/13/groom", "kallinik_alekseevich_dyrin"),
       mention("r1:Журавкино/57-1-413/1845/birth/m20/godfather", "kallinik_alekseevich_dyrin"),
       mention("r1:Журавкино/12-1-1767/1850/household/37/member3", "kallinik_alekseevich_dyrin"))

person("makar_alekseevich",
       mention("r1:Журавкино/12-1-1385/1834/household/34/member8", "makar_alekseevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/37/member6", "makar_alekseevich_dyrin"))

person("mavra_emeljanovna",
       mention("r1:Журавкино/12-1-1385/1834/household/74/member5", "mavra_emeljanovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/37/member11", "mavra_emeljanovna_dyrina"))

person("avraam_fedorovich_dyrin",
       mention("r1:Журавкино/57-6-181/1838/birth/m23/child", "avraam_fedorovich_dyrin"),
       mention("r1:Журавкино/57-1-405/1839/death/m12/deceased", "avraam_fedorovich_dyrin"))

person("darja_ilarionovna_2",
       mention("r1:Журавкино/57-1-405/1839/birth/f11/child", "darja_ilarionovna_dyrina"),
       mention("r1:Журавкино/57-1-405/1839/death/f4/deceased", "darja_ilarionovna"))

person("ilarion_agafonovich_dyrin",
       mention("r1:Журавкино/57-1-405/1839/birth/f11/father", "ilarion_agafonovich_dyrin"),
       mention("r1:Журавкино/57-1-405/1839/death/f4/relative1", "ilarion_agafonovich_dyrin"),
       mention("r1:Журавкино/57-6-225/1841/birth/m4/father", "ilarion_agafonovich_dyrin"))

person("marfa_vasilevna_dyrina",
       mention("r1:Журавкино/57-1-405/1839/birth/f11/mother", "marfa_vasilevna_dyrina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m4/mother", "mavra_vasilevna_dyrina"))

# ai: Родился 17.09.1841, умер 25.06.1842. В записи о смерти «полгода», хотя прошло девять месяцев.
person("foka_longinovich_dyrin",
       mention("r1:Журавкино/57-6-225/1841/birth/m30/child", "foka_longinovich"),
       mention("r1:Журавкино/57-1-409/1842/death/m10/deceased", "foka_longinovich_dyrin"))
