# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Name, Reject, mention, person

person("ignatij_nikiforovich_ostapov",
       mention("r1:Журавкино/12-1-229/1795/household/44/member5", "ignatij_nikiforovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/f18/father", "ignatij_kondratevich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m24/father", "ignatij_nikiforovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m22/father", "ignatij_nikiforovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m12/father", "ignatij_nikiforovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f2/father", "ignatij_nikiforovich"),
       mention("r1:Журавкино/57-6-124/1827/death/f8/relative1", "ignatij_nikiforovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m23/father", "ignatij_nikiforovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f14/father", "ignatij_nikiforovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f10/father", "ignatij_nikiforovich_ostapov"),
       mention("r1:Журавкино/57-6-153/1833/birth/f8/father", "ignatij_nikiforovich_ostapov"),
       mention("r1:Журавкино/12-1-1385/1834/household/87/member2", "ignatij_nikiforovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f43/father", "ignatij_nikiforovich_ostapov"),
       mention("r1:Журавкино/57-1-405/1839/marriage/9/relative1", "ignatij_nikiforovich_ostapov"),
       mention("r1:Журавкино/57-6-225/1841/marriage/8/relative2", "ignatij_nikiforovich_astapov"),
       mention("r1:Журавкино/57-6-245/1843/marriage/13/relative1", "ignatij_nikiforovich_ostapov"),
       mention("r1:Журавкино/12-1-1767/1850/household/98/member1", "ignatij_nikiforovich"),
       name=Name(surname="Остапов", aliases=["Астапов"]),
       reject=[Reject(Name(patronymic="Кондратьевич"))])

person("pelageja_ignatievna_ostapova",
       mention("r1:Журавкино/12-1-229/1795/household/42/member13", "pelageja_ignatievna"),
       mention("r1:Журавкино/57-6-76/1811/birth/f9/godmother", "pelageja_ignatievna"),
       mention("r1:Журавкино/57-6-90/1816/marriage/1/witness4", "pelageja_ignatievna"),
       mention("r1:Журавкино/57-6-102/1821/birth/f26/godmother", "pelageja_ignatievna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f27/godmother", "pelageja_ignatievna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f10/mother", "pelageja_ignatievna_ostapova"),
       mention("r1:Журавкино/57-6-148/1832/marriage/16/witness4", "pelageja_ignatievna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f8/mother", "pelageja_ignatievna_ostapova"),
       mention("r1:Журавкино/12-1-1385/1834/household/87/member3", "pelageja"),
       mention("r1:Журавкино/57-1-404/1835/marriage/2/witness4", "pelageja_ignatievna"),
       mention("r1:Журавкино/57-1-404/1835/marriage/6/witness4", "pelageja_ignatievna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f43/mother", "pelageja_ignatievna_ostapova"),
       mention("r1:Журавкино/57-1-405/1839/birth/m21/godmother", "pelageja_ignatievna_ostapova"),
       mention("r1:Журавкино/57-1-406/1840/birth/f9/godmother", "pelageja_ignatievna_ostapova"))

# ai: Отчество расходится: «Константиновна» в 1832 (женская № 21), 1837 (мужская № 11), 1839
# ai: (женская № 42) и 1842 (женская № 28) годах, «Ивановна» при венчании 1829 года (№ 2) и в 1835-м
# ai: (женская № 3).
person("evdokija_ivanovna_ostapova",
       mention("r1:Журавкино/57-6-131/1829/marriage/2/bride", "evdokija_ivanovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f21/mother", "evdokija_konstantinovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/87/member9", "evdokija"),
       mention("r1:Журавкино/57-1-404/1835/birth/f3/mother", "evdokija_ivanovna_ostapova"),
       mention("r1:Журавкино/57-6-172/1837/birth/m11/mother", "evdokija_konstantinovna_ostapova"),
       mention("r1:Журавкино/57-1-405/1839/birth/f42/mother", "evdokija_konstantinovna_ostapova"),
       mention("r1:Журавкино/57-1-409/1842/birth/f28/mother", "evdokija_konstantinovna_astapova"),
       name=Name(surname="Остапова", aliases=["Ивановна", "Астапова"]))

# ai: Родилась в 1835 году, в ревизии 1850-го ей 15 лет. Евдокия Андреевна Роткина, вышедшая замуж в
# ai: 1837-м, — другая.
person("evdokija_andreevna_ostapova",
       mention("r1:Журавкино/57-1-404/1835/birth/f3/child", "evdokija_andreevna_ostapova"),
       mention("r1:Журавкино/12-1-1767/1850/household/98/member10", "evdokija_andreevna"))

person("andrej_ignatievich_ostapov",
       mention("r1:Журавкино/57-6-80/1813/birth/m24/child", "andrej_ignatievich"),
       mention("r1:Журавкино/57-6-131/1829/marriage/2/groom", "andrej_ignatievich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m14/godfather", "andrej_ignatievich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m20/godfather", "andrej_ignatievich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f21/father", "andrej_ignatievich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f5/godfather", "andrej_ignatievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/87/member8", "andrej_ignatievich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f3/father", "andrej_ignatievich_ostapov"),
       mention("r1:Журавкино/57-1-404/1835/birth/m30/godfather", "andrej_ignatievich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f13/godfather", "andrej_ignatievich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/9/witness1", "andrej_ignatievich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m11/father", "andrej_ignatievich_ostapov"),
       mention("r1:Журавкино/57-6-172/1837/birth/m16/godfather", "andrej_ignatievich"),
       mention("r1:Журавкино/57-6-181/1838/death/m16/relative1", "andrej_ignatievich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m36/godfather", "andrej_ignatievich"),
       mention("r1:Журавкино/57-1-405/1839/birth/m19/godfather", "andrej_ignatievich_ostapov"),
       mention("r1:Журавкино/57-1-405/1839/birth/f42/father", "andrej_ignatievich_ostapov"),
       mention("r1:Журавкино/57-6-225/1841/marriage/4/witness4", "andrej_ignatievich_astapov"),
       mention("r1:Журавкино/57-6-225/1841/birth/m30/godfather", "andrej_ignatievich_astapov"),
       mention("r1:Журавкино/57-1-409/1842/marriage/12/witness2", "andrej_ignatievich_astapov"),
       mention("r1:Журавкино/57-1-409/1842/birth/f28/father", "andrej_ignatievich_astapov"),
       mention("r1:Журавкино/12-1-1767/1850/household/98/member2", "andrej_ignatievich"),
       name=Name(surname="Остапов", aliases=["Астапов"]),
       reject=[Reject(Birth(Date(1813, 11, 12)))])

person("karp_ignatievich_ostapov",
       mention("r1:Журавкино/57-6-96/1818/birth/m22/child", "karp_ignatievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/87/member11", "karp_ignatievich"),
       mention("r1:Журавкино/57-6-181/1838/marriage/9/groom", "karp_ignatievich_ostapov"),
       mention("r1:Журавкино/57-1-405/1839/marriage/5/witness3", "karp_ignatievich_ostapov"),
       mention("r1:Журавкино/57-1-405/1839/birth/f14/father", "karp_ignatievich_astapov"),
       mention("r1:Журавкино/57-1-405/1839/death/f3/relative1", "karp_ignatievich_ignashkin"),
       mention("r1:Журавкино/57-1-405/1839/marriage/9/groom", "karp_ignatievich_ostapov"),
       mention("r1:Журавкино/57-6-225/1841/birth/f30/father", "karp_ignatievich_astapov"),
       mention("r1:Журавкино/12-1-1767/1850/household/98/member4", "karp_ignatievich"),
       name=Name(surname="Остапов", aliases=["Астапов", "Игнашкин"]),
       reject=[Reject(Name(surname="Остаповъ"))])

person("akilina_ignatievna_ostapova",
       mention("r1:Журавкино/57-6-153/1833/birth/f8/child", "akilina_ignatievna_ostapova"),
       mention("r1:Журавкино/12-1-1385/1834/household/87/member7", "akilina_ignatievna"))

person("kuzma_andreevich_ostapov",
       mention("r1:Журавкино/57-6-172/1837/birth/m11/child", "kuzma_andreevich_ostapov"),
       mention("r1:Журавкино/57-6-181/1838/death/m16/deceased", "kuzma_andreevich"))

# ai: Остапов, фамилию пишут и «Астапов». Родился 13.07.1823; в 1842 году, восемнадцати лет,
# ai: свидетель на венчании (№ 1) и восприемник (женская № 10).
person("emeljan_ignatievich",
       mention("r1:Журавкино/57-1-397/1823/birth/m12/child", "emeljan_ignatievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/87/member12", "emeljan_ignatievich"),
       mention("r1:Журавкино/57-1-409/1842/marriage/1/witness3", "emeljan_ignatievich_astapov"),
       mention("r1:Журавкино/57-1-409/1842/birth/f10/godfather", "emeljan_ignatievich"),
       mention("r1:Журавкино/57-6-245/1843/marriage/13/groom", "emeljan_ignatievich_ostapov"),
       mention("r1:Журавкино/12-1-1767/1850/household/98/member6", "emeljan_ignatievich"),
       name=Name(surname="Остапов", aliases=["Астапов"]))

# ai: Вторая жена Карпа Игнатьевича Остапова, венчаны в октябре 1839 года; в той записи она «Васса».
# ai: Мать его дочери 1841 года (женская № 30); в ревизии 1850-го (двор 98) записана с мужем.
person("vasilisa_mihajlovna",
       mention("r1:Журавкино/57-1-405/1839/marriage/9/bride", "vassa_mihajlovna"),
       mention("r1:Журавкино/57-6-225/1841/birth/f30/mother", "vassa_mihajlovna_astapova"),
       mention("r1:Журавкино/12-1-1767/1850/household/98/member14", "vasilisa_mihajlovna"),
       name=Name(given="Василиса", surname="Остапова", aliases=["Васса", "Астапова"]))

# ai: Первая жена Карпа Игнатьевича Остапова, венчаны 20.05.1838. Умерла 27.04.1839, в день рождения
# ai: дочери Мавры; в записи о смерти фамилия мужа «Игнашкин».
person("evdokija_semenovna_ostapova",
       mention("r1:Журавкино/57-6-181/1838/marriage/9/bride", "evdokija_semenovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f14/mother", "evdokija_semenovna_astapova"),
       mention("r1:Журавкино/57-1-405/1839/death/f3/deceased", "evdokija_semenovna_ignashkina"),
       name=Name(surname="Остапова", aliases=["Игнашкина", "Астапова"]))

person("praskovja_andreevna_4",
       mention("r1:Журавкино/57-1-405/1839/birth/f42/child", "praskovja_andreevna_ostapova"),
       mention("r1:Журавкино/12-1-1767/1850/household/98/member11", "praskovja_andreevna"))
