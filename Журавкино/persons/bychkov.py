# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Date, Death, Known, Name, mention, person

person("marfa_fedotovna_bychkova",
       mention("r1:Журавкино/57-6-102/1821/marriage/3/bride", "marfa_fedotovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m33/mother", "mavra_fedotovna_bychkova"),
       mention("r1:Журавкино/12-1-1385/1834/household/66/member6", "marfa"),
       mention("r1:Журавкино/57-6-168/1836/birth/m39/mother", "marfa_fedotovna_bychkova"),
       mention("r1:Журавкино/57-1-405/1839/birth/m16/mother", "mavra_fedotovna_bychkova"),
       mention("r1:Журавкино/57-6-225/1841/birth/m13/godmother", "marfa_fedotovna_bychkova"),
       mention("r1:Журавкино/57-1-409/1842/birth/f15/mother", "mavra_fedotovna_bychkova"),
       mention("r1:Журавкино/12-1-1767/1850/household/75/member7", "marfa_fedotovna"),
       name=Name(given="Марфа", aliases=["Мавра"]))

person("jakov_klimentovich_bychkov",
       mention("r1:Журавкино/57-6-45/1803/birth/m13/child", "jakov_klimentovich"),
       mention("r1:Журавкино/57-6-102/1821/marriage/3/groom", "jakov_klimentovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m16/father", "jakov_klimentovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m10/father", "jakov_klimentovich"),
       mention("r1:Журавкино/57-6-118/1826/death/m13/relative1", "jakov_klimentovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f19/father", "jakov_klimentovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m35/father", "jakov_klimentovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m29/godfather", "jakov_klimentovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m33/father", "jakov_klimentovich_bychkov"),
       mention("r1:Журавкино/12-1-1385/1834/household/66/member5", "jakov_klimentovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m39/father", "jakov_klimentovich_bychkov"),
       mention("r1:Журавкино/57-1-405/1839/birth/m16/father", "jakov_klimentovich_bychkov"),
       mention("r1:Журавкино/57-1-405/1839/birth/m21/godfather", "jakov_klimentovich_bychkov"),
       mention("r1:Журавкино/57-1-406/1840/marriage/2/witness1", "jakov_klimentovich_bychkov"),
       mention("r1:Журавкино/57-1-409/1842/birth/f15/father", "jakov_klimentovich_bychkov"),
       mention("r1:Журавкино/12-1-1767/1850/household/75/member2", "jakov_klimentovich"))

# ai: «Авдей» в рождении 1832 года (мужская № 33) и в ревизии 1834-го, «Андрей» в ревизии 1850-го.
person("andrej_jakovlevich_bychkov",
       mention("r1:Журавкино/57-6-148/1832/birth/m33/child", "avdej_jakovlevich_bychkov"),
       mention("r1:Журавкино/12-1-1385/1834/household/66/member10", "avdej_jakovlevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/75/member5", "andrej_jakovlevich"),
       name=Name(given="Андрей", aliases=["Авдей"]),
       known=[Known(Death(Date(1853, 10, 12, range='after')))])

person("iosif_mihajlovich_bychkov",
       mention("r1:Журавкино/57-1-404/1835/birth/m19/child", "iosif_mihajlovich_bychkov"),
       mention("r1:Журавкино/57-1-404/1835/death/m26~b/deceased", "iosif_mihajlovich_bychkov"))

person("manuil_iudich",
       mention("r1:Журавкино/57-6-102/1821/birth/m7/child", "manuil_iudich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m44/godfather", "manuil_iudich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f43/godfather", "manuil_iudich"),
       mention("r1:Журавкино/12-1-1385/1834/household/64/member7", "manuil_iudich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m19/godfather", "manuil_iudich_bychkov"),
       mention("r1:Журавкино/57-6-168/1836/birth/f7/godfather", "manuil_iudich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f7/godfather", "manuil_iudich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f3/godfather", "manuil_iudich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f6/godfather", "manuil_iudich_kasov"),
       mention("r1:Журавкино/57-1-405/1839/birth/m27/godfather", "manuil_iudich_kosov"),
       mention("r1:Журавкино/57-1-406/1840/birth/m15/godfather", "manuil_iudich_kosov"),
       mention("r1:Журавкино/57-1-406/1840/marriage/11/groom", "manuil_iudich_kosov"),
       mention("r1:Журавкино/57-6-225/1841/birth/f34/godfather", "manuil_iudich_kasov"),
       mention("r1:Журавкино/57-6-225/1841/birth/f42/godfather", "manuil_iudich_kasov"),
       mention("r1:Журавкино/12-1-1767/1850/household/73/member2", "manuil_iudich"),
       name=Name(surname="Бычков", aliases=["Косов", "Касов"]))

person("agafja_klimentovna",
       mention("r1:Журавкино/57-6-105/1822/birth/f3/child", "agafja_klimentovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m22/godmother", "agafja_klimentovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/66/member4", "agafja_klimentovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m19/godmother", "agafja_klimentovna_bychkova"),
       mention("r1:Журавкино/12-1-1767/1850/household/74/member5", "agafja_klimentovna"))

person("mihail_klimentovich_bychkov",
       mention("r1:Журавкино/12-1-1385/1834/household/66/member13", "mihail_klimentovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m19/father", "mihail_klimentovich_bychkov"),
       mention("r1:Журавкино/57-1-404/1835/death/m26~b/relative1", "mihail_klimentovich_bychkov"),
       mention("r1:Журавкино/57-6-172/1837/birth/f7/father", "mihail_klimentovich"),
       mention("r1:Журавкино/57-6-172/1837/death/f22/relative1", "mihail_klimentovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/m10/father", "mihail_klimentovich_bychkov"),
       mention("r1:Журавкино/57-6-225/1841/birth/f34/father", "mihail_klimentovich_bychkov"),
       mention("r1:Журавкино/57-1-409/1842/marriage/11/witness4", "mihail_klimentovich_bychkov"),
       mention("r1:Журавкино/12-1-1767/1850/household/76/member1", "mihail_klimentovich"))

person("mihail_jakovlevich_bychkov",
       mention("r1:Журавкино/57-6-168/1836/birth/m39/child", "mihail_jakovlevich_bychkov"),
       mention("r1:Журавкино/12-1-1767/1850/household/75/member6", "mihail_jakovlevich"))

person("irina_petrovna",
       mention("r1:Журавкино/57-1-404/1835/birth/m19/mother", "petrovna_bychkova"),
       mention("r1:Журавкино/57-6-172/1837/birth/f7/mother", "irina_petrovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/m10/mother", "irina_petrovna_bychkova"),
       mention("r1:Журавкино/57-6-225/1841/birth/f34/mother", "irina_petrovna_bychkova"),
       mention("r1:Журавкино/12-1-1767/1850/household/76/member3", "pelageja_petrovna"),
       name=Name(given="Ирина", aliases=["Пелагея"]))

person("nikolaj_mihajlovich_bychkov",
       mention("r1:Журавкино/57-8-87/1914/marriage/25/groom", "nikolaj_mihajlovich_bychkov"),
       mention("r1:Журавкино/57-4-1244/1915/birth/f33/father", "nikolaj_mihajlovich_bychkov"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/89/person", "nikolaj_mihajlovich_bychkov"))

person("manuil_mihajlovich",
       mention("r1:Журавкино/57-1-405/1839/birth/m10/child", "emmanuil_mihajlovich_bychkov"),
       mention("r1:Журавкино/12-1-1767/1850/household/76/member2", "manuil_mihajlovich"))

person("sofja_mihajlovna_bychkova",
       mention("r1:Журавкино/57-8-87/1914/marriage/25/bride", "sofja_mihajlovna_feodulova"),
       mention("r1:Журавкино/57-4-1244/1915/birth/f33/mother", "sofja_mihajlovna_bychkova"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/90/person", "sofja_mihajlovna_bychkova"))

person("irina_jakovlevna_bychkova",
       mention("r1:Журавкино/57-1-409/1842/birth/f15/child", "irina_jakovlevna_bychkova"),
       mention("r1:Журавкино/12-1-1767/1850/household/75/member8", "irina_jakovlevna"))

person("agafja_klimentovna_bychkova",
       mention("r1:Журавкино/57-1-405/1839/birth/m10/godmother", "agafja_klimentovna_bychkova"),
       mention("r1:Журавкино/57-6-225/1841/birth/f34/godmother", "agafja_klimentovna_bychkova"))
