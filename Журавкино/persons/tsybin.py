# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Baptism, Birth, Date, Name, Reject, mention, person

person("ivan_semenovich_tsybin",
       mention("r1:Журавкино/12-1-229/1795/household/27/member5", "ivan_semenovich"),
       mention("r1:Журавкино/1049-10-90/1800/birth/m3/father", "ivan_semenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/42/member1", "ivan_semenovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/47/member1", "ivan_semenovich_tsybin"))

person("ivan_semenovich",
       mention("r1:Авдалово/627-255-3/1764/birth/m3/child", "ivan_semenovich"),
       mention("r1:Журавкино/12-1-229/1795/household/27/member4", "ivan_semenovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m14/father", "ivan_semenovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m10/father", "ivan_semenovich"),
       mention("r1:Журавкино/57-6-153/1833/death/m1/deceased", "ivan_semenovich_tsybin"),
       mention("r1:Журавкино/12-1-1385/1834/household/41/member1", "ivan_semenovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/46/member24", "ivan_semenovich_tsybin"))

person("ivan_ivanovich_tsybin",
       mention("r1:Журавкино/1049-10-90/1800/birth/m3/child", "ivan_ivanovich"),
       mention("r1:Журавкино/57-1-393/1814/marriage/1/groom", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/f11/father", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/f16/father", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/f12/father", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m24/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f37/father", "ivan_ivanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m3/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f33/father", "ivan_ivanovich_tsybin"),
       mention("r1:Журавкино/57-6-153/1833/birth/f24/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/42/member2", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m2/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m27/father", "ivan_ivanovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f33/godfather", "ivan_ivanovich"),
       mention("r1:Журавкино/57-1-405/1839/marriage/5/relative2", "ivan_ivanovich_tsybin"),
       mention("r1:Журавкино/57-1-405/1839/birth/f35/godfather", "ivan_ivanovich_tsybin"),
       mention("r1:Журавкино/57-1-405/1839/birth/m28/godfather", "ivan_ivanovich_tsybin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/9/witness1", "ivan_ivanovich_tsybin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/8/witness1", "ivan_ivanovich_tsybin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/17/witness1", "ivan_ivanovich_tsybin"),
       mention("r1:Журавкино/12-1-1767/1850/household/47/member2", "ivan_ivanovich_tsybin"))

person("natalija_ivanovna_tsybina",
       mention("r1:Журавкино/57-1-402/1831/birth/f33/child", "natalja_ivanovna_tsybina"),
       mention("r1:Журавкино/12-1-1385/1834/household/42/member9", "anastasija_ivanovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/47/member7", "natalja_ivanovna_tsybina"),
       name=Name(aliases=["Анастасия"]))

person("marfa_denisovna_tsybina",
       mention("r1:Журавкино/57-1-393/1814/marriage/1/bride", "marfa_denisovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f33/mother", "marfa_denisovna_tsybina"),
       mention("r1:Журавкино/12-1-1385/1834/household/42/member3", "marfa"),
       mention("r1:Журавкино/57-6-168/1836/birth/m27/mother", "marfa_denisovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/47/member3", "marfa_denisovna_tsybina"))

person("demid_evdokimovich_tsybin",
       mention("r1:Журавкино/12-1-1767/1850/household/46/member8", "demid_evdokimovich_tsybin"),
       fixed=[Baptism(Date(1846, 8, 23), place="Журавкино")])

person("savelij_ivanovich_tsybin",
       mention("r1:Журавкино/12-1-229/1795/household/27/member7", "savelij_ivanovich"),
       mention("r1:Журавкино/57-6-76/1811/marriage/5/groom", "savelij_ivanovich"),
       mention("r1:Журавкино/57-6-90/1816/death/f2/relative1", "savelij_ivanovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/f9/father", "savelij_ivanovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m2/father", "savelij_ivanovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m15/father", "savelij_ivanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f23/father", "savelij_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/41/member3", "savelij_ivanovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f6/father", "savelij_ivanovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m10/father", "savelij_ivanovich_tsybin"),
       mention("r1:Журавкино/57-6-181/1838/death/m14/relative1", "savelij_ivanovich_tsybin"),
       mention("r1:Журавкино/57-1-405/1839/birth/f35/father", "savelij_ivanovich_tsybin"),
       mention("r1:Журавкино/57-1-406/1840/marriage/5/witness1", "savelij_ivanovich_tsybin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/7/witness1", "savelij_ivanovich_tsybin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/20/witness1", "savelij_ivanovich_tsybin"),
       mention("r1:Журавкино/12-1-1767/1850/household/46/member1", "savelij_ivanovich_tsybin"))

# ai: Родился в 1819 году, венчан в 1838-м. Четырежды крестил у Ефима Ефимовича и Агафьи Капитоновны
# ai: Чапаевых: 1838 (мужская № 16), 1839 (женская № 30), 1842 (женская № 17) и 1843 (мужская № 30)
# ai: годы.
person("ksenofont_savelievich_tsybin",
       mention("r1:Журавкино/57-1-396/1819/birth/m2/child", "ksenofont_savelevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/41/member5", "ksenofont_savelevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m16/godfather", "ksenofont_savelevich"),
       mention("r1:Журавкино/57-6-181/1838/marriage/7/groom", "ksenofont_savelevich_tsybin"),
       mention("r1:Журавкино/57-1-405/1839/birth/f30/godfather", "ksenofont_savelevich_tsybin"),
       mention("r1:Журавкино/57-1-406/1840/birth/f17/father", "ksenofont_savelevich_tsybin"),
       mention("r1:Журавкино/57-6-225/1841/death/f1/relative1", "ksenofont_savelevich_tsybin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f1/father", "ksenofont_savelevich_tsybin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f17/godfather", "ksenofont_savelevich_tsybin"),
       mention("r1:Журавкино/57-1-416/1846/birth/f42/godfather", "ksenofont_savelevich_tsybin"),
       mention("r1:Журавкино/12-1-1767/1850/household/46/member4", "ksenofont_savelevich_tsybin"),
       reject=[Reject(Birth(Date(1820, 1, 15)))])

person("fedor_ivanovich_tsybin",
       mention("r1:Журавкино/57-6-96/1818/birth/m10/child", "fedor_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/41/member11", "fedor_ivanovich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/10/groom", "fedor_ivanovich_tsybin"),
       mention("r1:Журавкино/57-6-172/1837/death/m9/deceased", "fedor_ivanovich_tsybin"),
       mention("r1:Журавкино/12-1-1767/1850/household/46/member10", "fedor_ivanovich_tsybin"))

person("ekaterina_ivanovna_tsybina",
       mention("r1:Журавкино/12-1-1385/1834/household/41/member4", "ekaterina"),
       mention("r1:Журавкино/57-1-404/1835/birth/f6/mother", "ekaterina_ivanovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m10/mother", "ekaterina_ivanovna_tsybina"),
       mention("r1:Журавкино/57-1-405/1839/birth/f35/mother", "ekaterina_ivanovna_tsybina"),
       mention("r1:Журавкино/12-1-1767/1850/household/46/member3", "ekaterina_ivanovna_tsybina"))

person("evdokim_ivanovich_tsybin",
       mention("r1:Журавкино/57-6-80/1813/birth/m14/child", "evdokim_ivanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m45/godfather", "evdokim_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/41/member9", "evdokim_ivanovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f17/father", "evdokim_ivanovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m20/godfather", "evdokim_ivanovich"),
       mention("r1:Журавкино/57-6-181/1838/death/f12/relative1", "evdokim_ivanovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m29/father", "evdokim_ivanovich_tsybin"),
       mention("r1:Журавкино/12-1-1767/1850/household/46/member6", "evdokim_ivanovich_tsybin"))

person("irina_alekseevna_tsybina",
       mention("r1:Журавкино/12-1-1385/1834/household/41/member10", "irina"),
       mention("r1:Журавкино/57-1-404/1835/birth/f17/mother", "irina_alekseevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m29/mother", "irina_alekseevna_tsybina"),
       mention("r1:Журавкино/12-1-1767/1850/household/46/member25", "irina_alekseevna_tsybina"))

person("petr_evdokimovich_tsybin",
       mention("r1:Журавкино/57-6-181/1838/birth/m29/child", "petr_evdokimovich_tsybin"),
       mention("r1:Журавкино/12-1-1767/1850/household/46/member7", "petr_evdokimovich_tsybin"))

person("gavriil_savelievich_tsybin",
       mention("r1:Журавкино/57-6-181/1838/birth/m10/child", "gavriil_savelevich_tsybin"),
       mention("r1:Журавкино/57-6-181/1838/death/m14/deceased", "gavriil_savelevich_tsybin"))

person("platon_savelievich",
       mention("r1:Журавкино/57-6-102/1821/birth/m15/child", "platon_savelevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/41/member6", "platon_savelevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/46/member5", "platon_savelevich_tsybin"),
       fixed=[Birth(Date(1821, 11, 11))])

person("marfa_savelievna",
       mention("r1:Журавкино/57-1-402/1831/birth/f23/child", "marfa_savelevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/41/member8", "marfa_savelevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/46/member11", "marfa_savelevna_tsybina"))

person("iuda_ivanovich_tsybin",
       mention("r1:Журавкино/57-6-168/1836/birth/m27/child", "iuda_ivanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/47/member5", "iuda_ivanovich_tsybin"))

person("evdokija_ivanovna_2",
       mention("r1:Журавкино/57-6-96/1818/birth/f11/child", "evdokija_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/42/member5", "evdokija_ivanovna"),
       mention("r1:Журавкино/57-1-405/1839/marriage/5/bride", "evdokija_ivanovna_tsybina"))

person("grigorij_ivanovich_tsybin",
       mention("r1:Журавкино/12-1-1385/1834/household/42/member4", "grigorij_ivanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/47/member4", "grigorij_ivanovich_tsybin"))

person("justina_ivanovna_2",
       mention("r1:Журавкино/12-1-1385/1834/household/42/member8", "justina_ivanovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/47/member6", "justina_ivanovna_tsybina"))

person("matrona_semenovna_tsybina",
       mention("r1:Журавкино/12-1-1385/1834/household/41/member2", "matrona"),
       mention("r1:Журавкино/12-1-1767/1850/household/46/member2", "matrona_semenovna_tsybina"))

person("anna_efremovna",
       mention("r1:Журавкино/57-6-181/1838/marriage/7/bride", "anna_efremovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f35/godmother", "anna_efremovna_tsybina"),
       mention("r1:Журавкино/57-1-406/1840/birth/f17/mother", "anna_efremovna_tsybina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f1/mother", "anna_efremovna_tsybina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f29/godmother", "anna_efremovna_tsybina"),
       mention("r1:Журавкино/12-1-1767/1850/household/46/member16", "anna_efremovna_tsybina"))

# ai: Жена Платона Савельевича, 26 лет в ревизии 1850 года (двор 46). Евдокия Никитична, мать в 1845
# ai: (женская № 23) и 1848 (женская № 15) годах, — жена Ивана Косолапова.
person("evdokija_nikitichna_tsybina",
       mention("r1:Журавкино/57-1-409/1842/birth/f16/godmother", "evdokija_nikitichna_tsybina"),
       mention("r1:Журавкино/12-1-1767/1850/household/46/member21", "evdokija_nikitichna_tsybina"))

# ai: Дважды крестила у Ксенофонта Савельевича Цыбина и Анны Ефремовны вместе с Петром Ефимовичем
# ai: Чапаевым: Марфу в 1840 году (женская № 17) и Татьяну в 1842-м (женская № 1).
person("anastasija_ivanovna_tsybina",
       mention("r1:Журавкино/57-1-406/1840/birth/f17/godmother", "anastasija_ivanovna_tsybina"),
       mention("r1:Журавкино/57-6-225/1841/birth/f12/godmother", "anastasija_ivanovna_tsybina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f1/godmother", "anastasija_ivanovna_tsybina"))

# ai: Дочь Ксенофонта Савельевича: родилась 1.09.1840 (женская № 17), умерла 15.02.1841 (женская №
# ai: 1), «полгода». Марфа Ксенофонтовна в ревизии 1850 года (двор 46) — младшая сестра, названная
# ai: тем же именем.
person("marfa_ksenofontovna_tsybina_1840",
       mention("r1:Журавкино/57-1-406/1840/birth/f17/child", "marfa_ksenofontovna_tsybina"),
       mention("r1:Журавкино/57-6-225/1841/death/f1/deceased", "marfa_ksenofontovna"))
