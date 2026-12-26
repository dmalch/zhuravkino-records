# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Date, Death, Known, Name, mention, person

# ai: Рузаев, Егор и Георгий в разных записях; сын Никифора Кондратьевича (двор 48 ревизии 1795
# ai: года, двор 17 ревизий 1834 и 1850 годов). Его дочь Агафья, крещённая в 1818 году, — невеста
# ai: 1841 года (№ 4). Другого Егора Никифоровича, Чудаева, в ревизии 1834 года уже нет: вероятно,
# ai: он умер до 1816-го.
person("georgij_nikiforovich",
       mention("r1:Журавкино/12-1-229/1795/household/48/member23", "egor_nikiforovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m15/father", "egor_nikiforovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m11/father", "egor_nikiforovich"),
       mention("r1:Журавкино/57-1-395/1817/marriage/2/witness2", "egor_nikiforovich"),
       mention("r1:Журавкино/57-1-395/1817/marriage/10/witness1", "egor_nikiforovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/f12/father", "georgij_nikiforovich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/5/witness2", "georgij_nikiforovich"),
       mention("r1:Журавкино/57-6-105/1822/marriage/13/witness2", "georgij_nikiforovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/f15/godfather", "egor_nikiforovich"),
       mention("r1:Журавкино/57-6-118/1826/marriage/4/witness1", "egor_nikiforovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f40/godfather", "egor_nikiforovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/16/witness1", "egor_nikiforovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/9/witness1", "egor_nikiforovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/12/witness2", "egor_nikiforovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/18/witness1", "egor_nikiforovich"),
       mention("r1:Журавкино/57-6-153/1833/marriage/2/witness1", "egor_nikiforovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/17/member4", "egor_nikiforovich"),
       mention("r1:Журавкино/57-1-404/1835/marriage/5/witness1", "egor_nikiforovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m3/godfather", "egor_nikiforovich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/11/witness1", "egor_nikiforovich_ruzaev"),
       mention("r1:Журавкино/57-6-225/1841/marriage/4/relative2", "egor_nikiforovich_ruzaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/17/member2", "egor_nikiforovich"),
       mention("r1:Журавкино/57-1-426/1851/marriage/13/witness1", "egor_nikiforovich_ruzaev"),
       name=Name(given="Георгий", aliases=["Егор"]))

# ai: Родился около 1811 года: 23 года в ревизии 1834-го. В ревизии 1850-го (двор 86) возраст
# ai: завышен: ошибка при переписывании.
person("maksim_perfilovich_ruzaev",
       mention("r1:Журавкино/57-6-148/1832/marriage/18/groom", "maksim_perfilovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m7/father", "maksim_perfilovich_ruzaev"),
       mention("r1:Журавкино/12-1-1385/1834/household/76/member6", "maksim_perfilovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m29/father", "maksim_perfilovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m27/father", "maksim_perfilovich_ruzaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/86/member4", "maksim_perfilovich"))

# ai: Родилась около 1805 года: 29 лет в ревизии 1834-го. «33» в ревизии 1850-го (двор 86) — описка,
# ai: писец ошибся и с возрастом мужа.
person("marija_artemievna_ruzaeva",
       mention("r1:Журавкино/57-6-148/1832/marriage/18/bride", "marija_artemievna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m7/mother", "marija_artemievna_ruzaeva"),
       mention("r1:Журавкино/12-1-1385/1834/household/76/member7", "marija"),
       mention("r1:Журавкино/57-1-404/1835/birth/m29/mother", "marija_artemievna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m27/mother", "marija_artemievna_ruzaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/86/member6", "marija_artemievna"))

person("fevronija_savelievna_ruzaeva",
       mention("r1:Журавкино/57-6-80/1813/birth/f4/godmother", "fevronija_savelevna"),
       mention("r1:Журавкино/57-1-396/1819/marriage/4/bride", "fevronija_savelevna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f7/mother", "fevronija_savelevna_ruzaeva"),
       mention("r1:Журавкино/57-6-153/1833/birth/m25/mother", "fevronija_savelevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/55/member9", "fevronija"))

person("nikita_iosifovich_ruzaev",
       mention("r1:Журавкино/627-298-32/1796/birth/m9/child", "nikita_iosifovich"),
       mention("r1:Журавкино/57-1-396/1819/marriage/4/groom", "nikita_iosifovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/f12/father", "nikita_iosifovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m16/godfather", "nikita_iosifovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m25/godfather", "nikita_iosifovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m1/father", "nikita_iosifovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/15/witness2", "nikita_iosifovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f15/godfather", "nikita_iosifovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m17/father", "nikita_iosifovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f6/godfather", "nikita_iosifovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m20/godfather", "nikita_iosifovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f7/father", "nikita_iosifovich_ruzaev"),
       mention("r1:Журавкино/57-6-153/1833/birth/f14/godfather", "nikita_iosifovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m25/father", "nikita_iosifovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/55/member8", "nikita_iosifovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m1/godfather", "nikita_iosifovich"),
       mention("r1:Журавкино/57-1-404/1835/marriage/8/witness2", "nikita_iosifovich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/2/witness3", "nikita_iosifovich_ruzaev"),
       mention("r1:Журавкино/57-6-225/1841/marriage/2/relative1", "nikita_iosifovich_ruzaev"),
       mention("r1:Журавкино/57-1-409/1842/marriage/20/relative2", "nikita_iosifovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/62/member1", "nikita_iosifovich"))

person("kallinik_egorovich_ruzaev",
       mention("r1:Журавкино/57-6-65/1808/birth/m11/child", "kallinik_egorovich"),
       mention("r1:Журавкино/57-1-397/1823/marriage/4/groom", "kallinik_egorovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f42/father", "kallinik_egorovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f50/father", "kallinik_egorovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f10/godfather", "kallinik_egorovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f16/godfather", "kallinik_egorovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m19/father", "kallinik_egorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/17/member13", "kallinik_egorovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f17/father", "kallinik_egorovich_ruzaev"),
       mention("r1:Журавкино/57-6-172/1837/death/m16/relative1", "kallinik_egorovich_ruzaev"),
       mention("r1:Журавкино/57-6-181/1838/birth/m12/godfather", "kallinik_egorovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/m1/godfather", "kallinik_egorovich_ruzaev"),
       mention("r1:Журавкино/57-6-225/1841/marriage/2/witness3", "kallinik_egorovich_ruzaev"),
       mention("r1:Журавкино/57-6-225/1841/birth/m5/godfather", "kallinik_egorovich_ruzaev"),
       mention("r1:Журавкино/57-6-225/1841/birth/m11/godfather", "kallinik_egorovich_ruzaev"),
       mention("r1:Журавкино/57-6-225/1841/birth/f28/father", "kallinik_egorovich_ruzaev"),
       mention("r1:Журавкино/57-6-225/1841/birth/m32/godfather", "kallinik_egorovich_ruzaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/17/member13", "kallinik_egorovich"))

person("evdokija_kirillovna_ruzaeva",
       mention("r1:Журавкино/57-1-397/1823/marriage/4/bride", "evdokija_kirillovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f50/mother", "evdokija_kirillovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m19/mother", "evdokija_kirillovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/17/member14", "evdokija"),
       mention("r1:Журавкино/57-6-168/1836/birth/f17/mother", "evdokija_kirillovna_ruzaeva"),
       mention("r1:Журавкино/57-6-225/1841/birth/f28/mother", "evdokija_kirillovna_ruzaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/17/member15", "evdokija_kirillovna"))

person("roman_kallinikovich_ruzaev",
       mention("r1:Журавкино/57-6-153/1833/birth/m19/child", "roman_kallinikovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/17/member15", "roman_kallinikovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m16/deceased", "roman_kallinikovich_ruzaev"))

person("tatjana_antonovna_ruzaeva",
       mention("r1:Журавкино/57-6-172/1837/birth/f1/child", "tatjana_antonovna_ruzaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/17/member8", "tatjana_antonovna"),
       known=[Known(Name(surname="Фанкина", maiden="Рузаева"), Death(Date(1904)))])

person("marija_ilinichna_ruzaeva",
       mention("r1:Журавкино/57-6-76/1811/birth/f12/godmother", "marija_ilinichna"),
       mention("r1:Журавкино/57-6-96/1818/marriage/2/bride", "marija_ilinichna"),
       mention("r1:Журавкино/57-1-402/1831/marriage/5/witness4", "marija_ilinichna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m3/mother", "marija_ilinichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/17/member8", "marija"),
       mention("r1:Журавкино/57-6-172/1837/birth/f1/mother", "marija_ilinichna_ruzaeva"))

person("anton_egorovich_ruzaev",
       mention("r1:Журавкино/57-6-96/1818/marriage/2/groom", "anton_egorovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f43/father", "anton_egorovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m12/father", "anton_egorovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m3/father", "anton_egorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/17/member7", "anton_egorovich"),
       mention("r1:Журавкино/57-6-168/1836/death/m1/relative1", "anton_egorovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f1/father", "anton_egorovich_ruzaev"),
       mention("r1:Журавкино/57-1-405/1839/marriage/3/witness3", "anton_egorovich_ruzaev"),
       mention("r1:Журавкино/57-1-409/1842/marriage/8/witness4", "anton_egorovich_ruzaev"),
       mention("r1:Журавкино/57-1-409/1842/marriage/13/relative2", "anton_egorovich_ruzaev"),
       mention("r1:Журавкино/57-1-423/1849/marriage/8/witness4", "anton_egorovich_ruzaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/17/member3", "anton_egorovich"))

person("kapiton_maksimovich_ruzaev",
       mention("r1:Журавкино/57-6-153/1833/birth/m7/child", "kapiton_maksimovich_ruzaev"),
       mention("r1:Журавкино/12-1-1385/1834/household/76/member8", "kapiton_maksimovich"))

person("ivan_maksimovich_ruzaev",
       mention("r1:Журавкино/57-6-181/1838/birth/m27/child", "ivan_maksimovich_ruzaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/86/member8", "ivan_maksimovich"))

person("ermil_nikitich",
       mention("r1:Журавкино/57-1-397/1823/birth/m1/child", "ermil_nikitich"),
       mention("r1:Журавкино/12-1-1385/1834/household/55/member11", "ermil_nikitich"),
       mention("r1:Журавкино/57-6-225/1841/marriage/2/groom", "ermil_nikitich_ruzaev"),
       mention("r1:Журавкино/57-6-225/1841/birth/f40/father", "ermil_nikitich_ruzaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/62/member2", "ermil_nikitich"))

# ai: Жена Ермила Никитича, венчаны 19.01.1841; в ревизии 1850 года записана с ним.
person("ekaterina_andreevna_ruzaeva_rs62_1850",
       mention("r1:Журавкино/57-6-225/1841/marriage/2/bride", "ekaterina_andreevna"),
       mention("r1:Журавкино/57-6-225/1841/birth/f40/mother", "ekaterina_andreevna_ruzaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/62/member6", "ekaterina_andreevna"))

person("mihail_ivanovich_ruzaev",
       mention("r1:Журавкино/57-7-81/1907/birth/f56/godfather", "mihail_ivanovich_ruzaev"),
       mention("r1:Журавкино/57-7-81/1907/birth/m125/father", "mihail_ivanovich_ruzaev"),
       mention("r1:Журавкино/57-8-87/1909/birth/m75/godfather", "mihail_ivanovich_ruzaev"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/614/person", "mihail_ivanovich_ruzaev"))

person("natalja_kallinikovna_ruzaeva",
       mention("r1:Журавкино/57-6-225/1841/birth/f28/child", "natalja_kallinikovna_ruzaeva"),
       mention("r1:Журавкино/57-6-378/1854/birth/m12/godmother", "natalja_kallinikovna_ruzaeva"),
       mention("r1:Журавкино/57-6-450/1861/birth/f10/godmother", "natalja_kallinikovna_ruzaeva"))

# ai: Отца в разных записях пишут «Егор» и «Георгий»: при её крещении в 1818 году (женская № 12) он
# ai: «Георгий Никифоров», а сама она во всех записях с отчеством «Егоровна».
person("agafja_egorovna_egorova",
       mention("r1:Журавкино/57-6-96/1818/birth/f12/child", "agafja_georgievna"),
       mention("r1:Журавкино/12-1-1385/1834/household/17/member6", "agafja_egorovna"),
       mention("r1:Журавкино/57-6-225/1841/marriage/4/bride", "agafja_egorovna_ruzaeva"),
       mention("r1:Журавкино/57-1-409/1842/birth/f32/mother", "agafja_egorovna_leksjutkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/95/member11", "agafja_egorovna"),
       name=Name(patronymic="Егоровна", aliases=["Георгиевна"]))

person("agafja_egorovna_ruzaeva",
       mention("r1:Журавкино/57-1-406/1840/birth/f21/godmother", "agafja_egorovna_ruzaeva"),
       mention("r1:Журавкино/57-6-225/1841/birth/f28/godmother", "agafja_egorovna_ruzaeva"))

person("domna_antonovna_ruzaeva",
       mention("r1:Журавкино/57-1-405/1839/birth/f43/godmother", "domna_antonovna_ruzaeva"),
       mention("r1:Журавкино/57-6-225/1841/birth/m33/godmother", "domna_antonovna_ruzaeva"))

# ai: Трижды крестила у Кузьмы Ивановича Нокина и Прасковьи Андреевны вместе с Павлом Андреевичем
# ai: Таракановым, в том числе в 1839 (женская № 12) и 1842 (женская № 20) годах.
person("praskovja_nikitichna_ruzaeva",
       mention("r1:Журавкино/57-6-172/1837/birth/m30/godmother", "praskovja_nikitichna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f12/godmother", "praskovja_nikitichna_ruzaeva"),
       mention("r1:Журавкино/57-6-225/1841/birth/f40/godmother", "praskovja_nikitichna_ruzaeva"),
       mention("r1:Журавкино/57-1-409/1842/birth/f20/godmother", "praskovja_nikitichna_ruzaeva"))

person("vasilij_antonovich_ruzaev",
       mention("r1:Журавкино/57-1-426/1851/marriage/13/witness4", "vasilij_antonovich_ruzaev"),
       mention("r1:Журавкино/57-6-498/1866/marriage/18/witness4", "vasilij_antonovich_ruzaev"))

# ai: Дочь Антона Егоровича Рузаева, 10 лет в ревизии 1834 года (двор 17); венчана 26.04.1842 (№
# ai: 13), 18 лет, с Софроном Яковлевичем Кучкановым.
person("domna_antonovna_kuchkanova",
       mention("r1:Журавкино/12-1-1385/1834/household/17/member11", "domna_antonovna"),
       mention("r1:Журавкино/57-1-409/1842/marriage/13/bride", "domna_antonovna_ruzaeva"))

person("darja_ivanovna_ruzaeva",
       mention("r1:Журавкино/57-7-81/1907/birth/m125/mother", "darja_ivanovna_ruzaeva"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/615/person", "darja_ivanovna_ruzaeva"))

person("petr_ivanovich_ruzaev",
       mention("r1:Журавкино/57-4-1244/1915/birth/m59/father", "petr_ivanovich_ruzaev"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/616/person", "petr_ivanovich_ruzaev"))

person("varvara_pavlovna_ruzaeva",
       mention("r1:Журавкино/57-4-1244/1915/birth/m59/mother", "varvara_pavlovna_ruzaeva"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/617/person", "varvara_pavlovna_ruzaeva"))
