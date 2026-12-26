# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Death, Known, Name, Reject, Residence, mention, person

# ai: Шумбасов, сын Тимофея Михайловича, венчан в 1841 году (№ 7) с Анной Петровной; их дочь Дарья,
# ai: родившаяся в 1842-м (женская № 12), записана с ними в ревизии 1850 года.
person("nazar_timofeevich",
       mention("r1:Журавкино/57-6-105/1822/birth/m22/child", "nazar_timofeevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/38/member11", "nazar_timofeevich"),
       mention("r1:Журавкино/57-6-225/1841/marriage/7/groom", "nazar_timofeevich_shunbasov"),
       mention("r1:Журавкино/57-1-409/1842/birth/f12/father", "nazar_timofeevich_shumbasov"),
       mention("r1:Журавкино/12-1-1767/1850/household/42/member10", "nazar_timofeevich"),
       name=Name(surname="Шумбасов", aliases=["Шунбасов"]),
       reject=[Reject(Birth(Date(1822, 10, 28)))])

person("efim_timofeevich_shumbasov",
       mention("r1:Журавкино/57-6-68/1809/birth/m7/child", "efim_timofeevich"),
       mention("r1:Журавкино/57-6-134/1830/marriage/5/groom", "efim_timofeevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m24/father", "efim_timofeevich_shumbasov"),
       mention("r1:Журавкино/12-1-1385/1834/household/38/member5", "efim_timofeevich"),
       mention("r1:Журавкино/57-6-181/1838/death/m24/relative1", "efim_timofeevich_shumbasov"),
       mention("r1:Журавкино/12-1-1767/1850/household/42/member2", "efim_timofeevich"))

person("matrona_daniilovna",
       mention("r1:Журавкино/57-6-100/1820/marriage/3/bride", "matrona_daniilovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f14/mother", "matrona_daniilovna_shumbasova"),
       mention("r1:Журавкино/12-1-1385/1834/household/57/member5", "matrona"),
       mention("r1:Журавкино/57-1-404/1835/birth/m28/godmother", "matrona_daniilovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f22/godmother", "matrona_daniilovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f10/godmother", "matrona_daniilovna_shumbasova"),
       mention("r1:Журавкино/57-1-405/1839/birth/m15/mother", "matrona_daniilovna_shunbasova"),
       mention("r1:Журавкино/12-1-1767/1850/household/65/member6", "matrona_daniilovna"),
       name=Name(aliases=["Шунбасова"]))

# ai: Родился в 1804 году, венчан в 1820-м. Жена Матрона Данииловна; в 1839 году (мужская № 15) он
# ai: «Шунбасов».
person("nikita_moiseevich_shumbasov",
       mention("r1:Журавкино/57-1-389а/1804/birth/m17/child", "nikita_moiseevich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/3/groom", "nikita_moiseevich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m7/father", "nikita_moiseevich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m25/godfather", "nikita_moiseevich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f31/father", "nikita_moiseevich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m47/godfather", "nikita_moiseevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m38/godfather", "nikita_moiseevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m18/godfather", "nikita_moiseevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f14/father", "nikita_moiseevich_shumbasov"),
       mention("r1:Журавкино/57-6-153/1833/birth/m24/godfather", "nikita_moiseevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f21/godfather", "nikita_moiseevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/57/member4", "nikita_moiseevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f4/godfather", "nikita_moiseevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f8/godfather", "nikita_moiseevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f25/godfather", "nikita_moiseevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f25/godfather", "nikita_moiseevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f34/godfather", "nikita_moiseevich"),
       mention("r1:Журавкино/57-1-405/1839/birth/m15/father", "nikita_moiseevich_shunbasov"),
       mention("r1:Журавкино/57-1-406/1840/marriage/7/relative1", "nikita_moiseevich_shumbasov"),
       mention("r1:Журавкино/57-6-225/1841/birth/f14/godfather", "nikita_moiseevich_shumbasov"),
       mention("r1:Журавкино/57-6-304/1847/marriage/16/witness1", "nikita_moiseevich_shumbasov"),
       mention("r1:Журавкино/12-1-1767/1850/household/65/member2", "nikita_moiseevich"),
       name=Name(surname="Шумбасов", aliases=["Шунбасов"]))

person("pimen_efimovich_shumbasov",
       mention("r1:Журавкино/57-6-153/1833/birth/m24/child", "pimen_efimovich_shumbasov"),
       mention("r1:Журавкино/12-1-1385/1834/household/38/member7", "pimen_efimovich"),
       mention("r1:Журавкино/57-6-181/1838/death/m24/deceased", "pimen_efimovich_shumbasov"),
       mention("r1:Журавкино/12-1-1767/1850/household/42/member3", "pimen_efimovich"))

person("flor_timofeevich_shumbasov",
       mention("r1:Журавкино/12-1-1385/1834/household/38/member9", "flor_timofeevich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/5/groom", "flor_timofeevich_shumbasov"),
       mention("r1:Журавкино/57-6-172/1837/birth/m32/father", "flor_timofeevich_shumbasov"),
       mention("r1:Журавкино/57-1-405/1839/birth/m22/father", "flor_timofeevich_shumbasov"),
       mention("r1:Журавкино/57-1-409/1842/birth/f14/father", "flor_timofeevich_shumbasov"),
       mention("r1:Журавкино/12-1-1767/1850/household/42/member4", "flor_timofeevich"))

person("agafja_gavriilovna_shumbasova",
       mention("r1:Журавкино/57-6-172/1837/marriage/5/bride", "agafja_gavriilovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m32/mother", "agafja_gavriilovna_shumbasova"),
       mention("r1:Журавкино/57-1-405/1839/birth/m22/mother", "agafja_gavriilovna_shumbasova"),
       mention("r1:Журавкино/57-1-409/1842/birth/f14/mother", "agafja_gavriilovna_shumbasova"),
       mention("r1:Журавкино/12-1-1767/1850/household/42/member19", "agafja_gavriilovna"))

person("daniil_florovich_shumbasov",
       mention("r1:Журавкино/57-6-172/1837/birth/m32/child", "daniil_florovich_shumbasov"),
       mention("r1:Журавкино/12-1-1767/1850/household/42/member6", "daniil_florovich"))

person("taras_nikitich",
       mention("r1:Журавкино/57-6-105/1822/birth/m7/child", "taras_nikitich"),
       mention("r1:Журавкино/12-1-1385/1834/household/57/member6", "taras_nikitich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f18/godfather", "taras_nikitich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f42/godfather", "taras_nikitich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/7/groom", "taras_nikitich_shumbasov"),
       mention("r1:Журавкино/57-6-225/1841/birth/f24/father", "taras_nikitich_shunbasov"),
       mention("r1:Журавкино/57-1-409/1842/birth/m13/godfather", "taras_nikitich_shumbasov"),
       mention("r1:Журавкино/57-1-409/1842/birth/m23/godfather", "taras_nikitich_shumbasov"),
       mention("r1:Журавкино/12-1-1767/1850/household/65/member3", "taras_nikitich"),
       name=Name(surname="Шумбасов", aliases=["Шунбасов"]))

person("feodosija_daniilovna",
       mention("r1:Журавкино/57-6-134/1830/birth/f10/godmother", "feodosija_daniilovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f23/godmother", "feodosija_daniilovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m8/godmother", "feodosija_daniilovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m25/godmother", "feodosija_daniilovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f8/godmother", "feodosija_daniilovna"),
       mention("r1:Журавкино/57-1-406/1840/marriage/7/bride", "feodosija_daniilovna_ermilkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/f24/mother", "feodosija_daniilovna_shunbasova"),
       mention("r1:Журавкино/12-1-1767/1850/household/42/member5", "feodosija_daniilovna"),
       name=Name(surname="Шумбасова", aliases=["Шунбасова"]))

person("agapit_timofeevich",
       mention("r1:Журавкино/12-1-1385/1834/household/38/member10", "agapit_timofeevich"),
       mention("r1:Журавкино/57-1-405/1839/marriage/10/groom", "agapit_timofeevich_shumbasov"),
       mention("r1:Журавкино/57-1-406/1840/birth/f22/godfather", "agapit_timofeevich_shumbasov"),
       mention("r1:Журавкино/12-1-1767/1850/household/42/member8", "agapit_timofeevich"))

person("tatjana_stepanovna_shumbasova",
       mention("r1:Журавкино/57-6-134/1830/marriage/5/bride", "tatjana_ivanovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m24/mother", "tatjana_stepanovna_shumbasova"),
       mention("r1:Журавкино/12-1-1385/1834/household/38/member6", "tatjana"),
       name=Name(aliases=["Ивановна"]))

person("vasilisa_nikitichna_2",
       mention("r1:Журавкино/57-6-153/1833/birth/f14/child", "vassa_nikitichna_shumbasova"),
       mention("r1:Журавкино/12-1-1385/1834/household/57/member9", "vasilisa_nikitichna"),
       name=Name(given="Василиса", aliases=["Васса"]))

person("karp_florovich",
       mention("r1:Журавкино/57-1-405/1839/birth/m22/child", "karp_florovich_shumbasov"),
       mention("r1:Журавкино/12-1-1767/1850/household/42/member7", "karp_florovich"))

# ai: Дочь Назара Тимофеевича и Анны Петровны, родилась в 1842 году; в ревизии 1850-го ей 10 лет, на
# ai: два года больше.
person("darja_nazarovna_shumbasova",
       mention("r1:Журавкино/57-1-409/1842/birth/f12/child", "darja_nazarovna_shumbasova"),
       mention("r1:Журавкино/12-1-1767/1850/household/42/member17", "darja_nazarovna"))

# ai: Мать — Агафья Гаврииловна, первая жена Флора Тимофеевича: так в записи о рождении 1842 года
# ai: (женская № 14). Ревизия 1850 года (двор 42) матери Ирины не называет; женой Флора в ней
# ai: записана уже Феодосия Данииловна.
person("irina_florovna_shumbasova",
       mention("r1:Журавкино/57-1-409/1842/birth/f14/child", "irina_florovna_shumbasova"),
       mention("r1:Журавкино/12-1-1767/1850/household/42/member13", "irina_florovna"),
       known=[Known(Name(surname="Кичкарова"), Death(Date(1866, 2, 3, range='after')))],
       fixed=[Residence("Каргашино")])

person("timofej_nikolaevich_shumbasov",
       mention("r1:Журавкино/57-4-1244/1915/marriage/15/groom", "timofej_nikolaevich_shumbasov"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1131/person", "timofej_nikolaevich_shumbasov"))

person("fedot_jakovlevich_shumbasov",
       mention("r1:Журавкино/57-8-87/1914/marriage/8/groom", "fedot_jakovlevich_shumbasov"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1183/person", "fedot_jakovlevich_shumbasov"))

person("_1852_03_10_flor_timofeevich_shumbasov_mk_births_8_god_parent_1",
       mention("r1:Журавкино/57-1-425а/1852/birth/m8/godfather", "flor_timofeevich_shumbasov"),
       mention("r1:Журавкино/57-1-425а/1852/birth/f8/godfather", "flor_timofeevich_shumbasov"))
