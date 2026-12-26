# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Name, Reject, mention, person

person("tatjana_perfilovna_rs38_1850",
       mention("r1:Журавкино/57-1-406/1840/birth/f2/child", "tatjana_perfilovna_barmina"),
       mention("r1:Журавкино/12-1-1767/1850/household/38/member9", "tatjana_perfilovna"))

person("grigorij_grigorevich_barmin",
       mention("r1:Журавкино/57-1-393/1814/birth/m3/child", "grigorij_grigorevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m45/father", "grigorij_grigorevich_barmin"),
       mention("r1:Журавкино/57-6-148/1832/marriage/13/groom", "grigorij_grigorevich_barmin"),
       mention("r1:Журавкино/57-6-153/1833/birth/f17/father", "grigorij_grigorevich_barmin"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member18", "grigorij_grigorevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f11/father", "grigorij_grigorevich_barmin"),
       mention("r1:Журавкино/57-6-172/1837/birth/m20/father", "grigorij_grigorevich_barmin"),
       mention("r1:Журавкино/57-6-172/1837/death/m29/relative1", "grigorij_grigorevich_barmin"),
       mention("r1:Журавкино/57-6-181/1838/death/m19/relative1", "grigorij_grigorevich_barmin"),
       mention("r1:Журавкино/57-1-406/1840/birth/f26/father", "grigorij_grigorevich_barmin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/10/witness3", "grigorij_grigorevich_barmin"),
       mention("r1:Журавкино/57-1-409/1842/birth/m16/godfather", "grigorij_grigorevich_barmin"),
       mention("r1:Журавкино/57-1-409/1842/birth/m27/godfather", "grigorij_grigorevich_barmin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f31/godfather", "grigorij_grigorevich_barmin"),
       mention("r1:Журавкино/12-1-1767/1850/household/38/member5", "grigorij_grigorevich"))

# ai: Жена Григория Григорьевича Бармина. В записи об их венчании (1832, № 13) писец назвал невесту
# ai: «Евдокиею», но Григорий там «холостой», а во всех записях 1833–1850 годов и в обеих ревизиях
# ai: жена у него Ирина. Её сын Зиновий, родившийся 28.10.1831 до брака, записан пасынком Григория.
person("irina_ivanovna_barmina",
       mention("r1:Журавкино/57-1-402/1831/birth/m45/mother", "irina_ivanovna_barmina"),
       mention("r1:Журавкино/57-6-148/1832/marriage/13/bride", "evdokija_ivanovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f17/mother", "irina_ivanovna_barmina"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member19", "irina"),
       mention("r1:Журавкино/57-1-404/1835/birth/f11/mother", "irina_ivanovna_barmina"),
       mention("r1:Журавкино/57-6-172/1837/birth/m20/mother", "irina_ivanovna_barmina"),
       mention("r1:Журавкино/57-1-405/1839/birth/f11/godmother", "irina_ivanovna_barmina"),
       mention("r1:Журавкино/57-1-406/1840/birth/f26/mother", "irina_ivanovna_barmina"),
       mention("r1:Журавкино/12-1-1767/1850/household/38/member12", "irina_ivanovna"),
       name=Name(aliases=["Евдокия"]))

person("savelij_onisimovich_barmin",
       mention("r1:Журавкино/57-6-102/1821/marriage/4/groom", "savelij_onisimovich"),
       mention("r1:Журавкино/57-6-114/1824/death/m3/relative1", "savva_onisimovich"),
       mention("r1:Журавкино/57-6-118/1826/marriage/8/witness2", "savva_onisimovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m39/father", "savva_onisimovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m42/godfather", "savva_onisimovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f33/father", "savva_onisimovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f36/godfather", "savva_onisimovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m4/godfather", "savva_onisimovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f6/godfather", "savva_onisimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member6", "savvatij_mihajlovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m2/godfather", "savva_onisimovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f16/godfather", "savva_onisimovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f25/father", "savva_onisimovich_barmin"),
       mention("r1:Журавкино/57-1-404/1835/birth/f26/godfather", "savva_onisimovich"),
       mention("r1:Журавкино/57-6-168/1836/death/f2/relative1", "savva_onisimovich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/4/witness2", "savva_onisimovich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/11/witness1", "savva_onisimovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m15/godfather", "savva_onisimovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m19/father", "savva_onisimovich_barmin"),
       mention("r1:Журавкино/57-6-172/1837/birth/f15а/godfather", "savva_onisimovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f5/godfather", "savva_onisimovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/m5/father", "savva_onisimovich_barmin"),
       mention("r1:Журавкино/57-1-405/1839/birth/m24/godfather", "savva_onisimovich_barmin"),
       mention("r1:Журавкино/57-1-406/1840/birth/m2/godfather", "savva_onisimovich_barmin"),
       mention("r1:Журавкино/57-1-406/1840/birth/m3/godfather", "savva_onisimovich_barmin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f18/godfather", "savva_onisimovich"),
       mention("r1:Журавкино/57-1-409/1842/marriage/1/witness1", "savva_onisimovich_barmin"),
       mention("r1:Журавкино/57-1-409/1842/birth/m7/godfather", "savva_onisimovich_barmin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/19/witness3", "savva_onisimovich_barmin"),
       mention("r1:Журавкино/12-1-1767/1850/household/39/member2", "savelij_mihajlovich_barmin"),
       name=Name(given="Савелий", aliases=["Савва", "Михайлович", "Савватий"]))

person("akilina_grigorevna_barmina",
       mention("r1:Журавкино/57-1-389а/1804/birth/f5/child", "akilina_grigorevna"),
       mention("r1:Журавкино/57-6-102/1821/birth/f5/godmother", "akilina_grigorevna"),
       mention("r1:Журавкино/57-1-397/1823/marriage/2/bride", "akilina_grigorevna"),
       mention("r1:Журавкино/57-1-397/1823/birth/f10/godmother", "akilina_grigorevna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m34/mother", "akilina_grigorevna_barmina"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member24", "akilina"),
       mention("r1:Журавкино/57-1-404/1835/birth/m20/mother", "akilina_grigorevna_barmina"),
       mention("r1:Журавкино/57-1-406/1840/birth/f2/mother", "akilina_grigorevna_barmina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m12/godmother", "akilina_grigorevna_barmina"),
       mention("r1:Журавкино/12-1-1767/1850/household/38/member8", "akilina_grigorevna"))

person("perfil_ivanovich_barmin",
       mention("r1:Журавкино/57-6-52/1805/birth/m1/child", "porfirij_ivanovich"),
       mention("r1:Журавкино/57-1-397/1823/marriage/2/groom", "perfil_ivanovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m27/father", "perfil_ivanovich"),
       mention("r1:Журавкино/57-6-114/1824/death/m10/relative1", "perfil_ivanovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f38/father", "perfil_ivanovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f25/father", "perfil_ivanovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f27/godfather", "porfirij_ivanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m34/father", "perfil_ivanovich_barmin"),
       mention("r1:Журавкино/57-1-402/1831/birth/m48/godfather", "perfil_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f17/godfather", "perfil_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/17/witness2", "perfil_ivanovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m34/godfather", "perfil_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member23", "porfirij_ivanovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m20/father", "perfil_ivanovich_barmin"),
       mention("r1:Журавкино/57-1-404/1835/birth/m32/godfather", "perfil_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/4/witness1", "perfil_ivanovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m2/godfather", "perfil_ivanovich_barmin"),
       mention("r1:Журавкино/57-6-172/1837/birth/m17/godfather", "perfil_ivanovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f41/godfather", "perfil_ivanovich_barmin"),
       mention("r1:Журавкино/57-1-406/1840/birth/f2/father", "perfil_ivanovich_barmin"),
       mention("r1:Журавкино/57-1-406/1840/birth/f10/godfather", "perfil_ivanovich_barmin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f12/godfather", "perfil_ivanovich_barmin"),
       mention("r1:Журавкино/12-1-1767/1850/household/38/member1", "perfil_ivanovich"),
       name=Name(given="Перфил", aliases=["Порфирий"]),
       reject=[Reject(Birth(Date(1805, 2, 12)))])

person("zahar_perfilovich_barmin",
       mention("r1:Журавкино/57-1-402/1831/birth/m34/child", "zahar_perfilovich_barmin"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member26", "zahar_porfirevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/38/member2", "zahar_perfilovich"),
       name=Name(aliases=["Порфирьевич"]),
       reject=[Reject(Birth(Date(1831, 8, 12)))])

person("anna_timofeevna_barmina",
       mention("r1:Журавкино/57-6-63а/1807/birth/f4/child", "anna_timofeevna"),
       mention("r1:Журавкино/57-6-118/1826/marriage/1/bride", "anna_timofeevna"),
       mention("r1:Журавкино/57-1-404/1835/death/f24/deceased", "anna_timofeevna_barmina"))

person("fekla_ivanovna_barmina",
       mention("r1:Журавкино/57-6-90/1816/birth/f10/godmother", "fekla_ivanovna"),
       mention("r1:Журавкино/57-6-102/1821/marriage/4/bride", "fekla_ivanovna"),
       mention("r1:Журавкино/57-6-105/1822/marriage/13/witness4", "fekla_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member7", "fekla"),
       mention("r1:Журавкино/57-1-404/1835/birth/f1/godmother", "fekla_ivanovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f25/mother", "fekla_ivanovna_barmina"),
       mention("r1:Журавкино/57-6-172/1837/birth/m19/mother", "fekla_ivanovna_barmina"),
       mention("r1:Журавкино/57-1-405/1839/birth/m5/mother", "fekla_ivanovna_barmina"),
       mention("r1:Журавкино/57-1-406/1840/birth/m19/godmother", "fekla_ivanovna_barmina"))

# ai: Родился в 1839 году: в метрической книге отец «Савва», в ревизии 1850 года — «Савелий».
person("trifon_savelevich_barmin",
       mention("r1:Журавкино/57-1-405/1839/birth/m5/child", "trifon_savvich_barmin"),
       mention("r1:Журавкино/12-1-1767/1850/household/39/member4", "trifon_savelevich_barmin"),
       name=Name(patronymic="Савельевич", aliases=["Саввич"]))

person("zinovij_evdokimovich_barmin",
       mention("r1:Журавкино/57-1-402/1831/birth/m45/child", "zinovij_grigorevich_barmin"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member20", "zinovij_evdokimovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/38/member14", "zinovij_evdokimovich"),
       name=Name(patronymic="Евдокимович", aliases=["Григорьевич"]))

person("iosif_perfilovich_barmin",
       mention("r1:Журавкино/57-1-404/1835/birth/m20/child", "iosif_perfilovich_barmin"),
       mention("r1:Журавкино/12-1-1767/1850/household/38/member3", "iosif_perfilovich"))

person("onisim_ivanovich_barmin",
       mention("r1:Журавкино/12-1-229/1795/household/17/member13", "mihail_ivanovich"),
       mention("r1:Журавкино/57-6-36/1801/marriage/6/groom", "onisim_ivanovich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m1/godfather", "onisim_ivanovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m9/father", "onisim_ivanovich"),
       mention("r1:Журавкино/57-6-63а/1807/death/m4/relative1", "onisim_ivanovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m9/father", "onisim_ivanovich"),
       mention("r1:Журавкино/57-6-68/1809/death/m2/relative1", "onisim_ivanovich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m4/father", "onisim_ivanovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m3/father", "onisim_ivanovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m13/father", "onisim_ivanovich"),
       mention("r1:Журавкино/57-1-395/1817/marriage/10/witness2", "onisim_ivanovich"),
       mention("r1:Журавкино/57-1-395/1817/death/m5/relative1", "onisim_ivanovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m21/godfather", "onisim_ivanovich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/1/witness2", "onisim_ivanovich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/6/witness1", "onisim_ivanovich"),
       mention("r1:Журавкино/57-6-118/1826/marriage/1/witness1", "onisim_ivanovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/7/witness2", "onisim_ivanovich"),
       mention("r1:Журавкино/57-6-131/1829/marriage/6/witness2", "onisim_ivanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m48/relative1", "onisim_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member2", "mihail_ivanovich"),
       mention("r1:Журавкино/57-1-409/1842/death/m1/deceased", "mihail_ivanovich_barmin"),
       mention("r1:Журавкино/12-1-1767/1850/household/39/member1", "mihail_ivanovich_barmin"),
       name=Name(aliases=["Михаил"]))

person("nikita_savelievich_barmin",
       mention("r1:Журавкино/57-6-124/1827/birth/m39/child", "nikita_savvich"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member8", "nikita_savvatievich"),
       mention("r1:Журавкино/12-1-1767/1850/household/39/member3", "nikita_savelevich_barmin"),
       name=Name(patronymic="Савельевич", aliases=["Саввич", "Савватиевич"]))

person("anastasija_savvichna_barmina",
       mention("r1:Журавкино/57-1-404/1835/birth/f25/child", "anastasija_savvichna_barmina"),
       mention("r1:Журавкино/57-6-168/1836/death/f2/deceased", "anastasija_savvichna"))

person("dmitrij_grigorevich_barmin",
       mention("r1:Журавкино/57-6-172/1837/birth/m20/child", "dmitrij_grigorevich_barmin"),
       mention("r1:Журавкино/57-6-172/1837/death/m29/deceased", "dmitrij_grigorevich_barmin"))

person("pavel_grigorevich_barmin",
       mention("r1:Журавкино/57-1-395/1817/birth/m20/child", "pavel_grigorevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/35/member21", "pavel_grigorevich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/4/groom", "pavel_grigorevich_barmin"),
       mention("r1:Анаево/57-6-172/1837/birth/f5/father", "pavel_grigorevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m24/father", "pavel_grigorevich_barmin"),
       mention("r1:Журавкино/57-1-406/1840/birth/f1/father", "pavel_grigorevich_barmin"),
       mention("r1:Журавкино/57-1-406/1840/death/m12/relative1", "pavel_grigorevich_barmin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f4/father", "pavel_grigorevich_barmin"),
       mention("r1:Журавкино/57-1-409/1842/birth/m25/godfather", "pavel_grigorevich_barmin"),
       mention("r1:Журавкино/12-1-1767/1850/household/38/member15", "pavel_grigorevich"),
       mention("r1:Журавкино/57-6-367/1853/marriage/10/witness4", "pavel_grigorevich_barmin"))

person("ekaterina_vasilevna_barmina",
       mention("r1:Журавкино/57-6-168/1836/marriage/4/bride", "ekaterina_vasilevna"),
       mention("r1:Анаево/57-6-172/1837/birth/f5/mother", "ekaterina_fedorovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m24/mother", "ekaterina_vasilevna_barmina"),
       mention("r1:Журавкино/57-1-406/1840/birth/f1/mother", "ekaterina_fedorovna_barmina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f4/mother", "ekaterina_vasilevna_barmina"),
       mention("r1:Журавкино/12-1-1767/1850/household/38/member18", "ekaterina_fedorovna"),
       name=Name(aliases=["Федоровна"]))

person("arsenij_onisimovich",
       mention("r1:Журавкино/12-1-1385/1834/household/35/member11", "arsenij_mihajlovich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/8/groom", "arsenij_onisimovich"),
       mention("r1:Журавкино/57-6-181/1838/death/m6/relative1", "arsenij_onisimovich"),
       mention("r1:Журавкино/57-1-409/1842/birth/m25/father", "arsenij_onisimovich_barmin"),
       mention("r1:Журавкино/12-1-1767/1850/household/39/member5", "arsenij_mihajlovich_barmin"),
       reject=[Reject(Name(patronymic="Михайлович"))])

person("irina_nikiforovna",
       mention("r1:Журавкино/57-6-168/1836/marriage/8/bride", "irina_nikiforovna"),
       mention("r1:Журавкино/57-1-406/1840/birth/m2/godmother", "irina_nikiforovna_barmina"),
       mention("r1:Журавкино/57-1-409/1842/birth/m25/mother", "irina_nikiforovna_barmina"),
       mention("r1:Журавкино/12-1-1767/1850/household/39/member8", "irina_nikiforovna_barmina"))

person("ivan_pavlovich_barmin",
       mention("r1:Журавкино/57-6-181/1838/birth/m24/child", "ivan_pavlovich_barmin"),
       mention("r1:Журавкино/57-1-406/1840/death/m12/deceased", "ivan_pavlovich_barmin"))

person("ksenija_pavlovna_barmina",
       mention("r1:Журавкино/57-1-409/1842/birth/f4/child", "ksenija_pavlovna_barmina"),
       mention("r1:Журавкино/12-1-1767/1850/household/38/member20", "ksenija_pavlovna"))
