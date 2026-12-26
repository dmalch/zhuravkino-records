# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Reject, mention, person

person("kondratij_ivanovich",
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/3/member6", "kondratij_ivanovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/f2/father", "kondratij_ivanovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/7/witness2", "kondratij_ivanovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/4/member4", "kondratij_ivanovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/f15/father", "kondratij_ivanovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m12/godfather", "kondratij_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f15/father", "kondratij_ivanovich"),
       mention("r1:Журавкино/57-6-153/1833/death/f24/relative1", "kondratij_ivanovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/5/member3", "kondratij_ivanovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/m9/father", "kondratij_ivanovich_ekimov"),
       mention("r1:Журавкино/57-1-406/1840/marriage/1/witness2", "kondratij_ivanovich_ekimov"),
       mention("r1:Журавкино/57-6-225/1841/birth/m34/father", "kondratij_ivanovich"))

person("egor_ivanovich",
       mention("r1:Журавкино/57-1-389а/1804/birth/m23/child", "egor_ivanovich"),
       mention("r1:Авдалово/12-1-434;Авдалово/1811/household/3/member11", "egor_ivanovich"),
       mention("r1:Авдалово/12-1-687;part-4/1816/household/4/member11", "egor_ivanovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f12/father", "egor_ivanovich"),
       mention("r1:Журавкино/57-6-131/1829/death/m5/relative1", "egor_ivanovich"),
       mention("r1:Журавкино/57-1-402/1831/death/m14/relative1", "egor_ivanovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f16/father", "egor_ivanovich"),
       mention("r1:Авдалово/12-1-1386/1834/household/5/member9", "egor_ivanovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f7/father", "egor_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f2/godfather", "egor_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m12/godfather", "egor_ivanovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f11/godfather", "egor_ivanovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/m23/godfather", "egor_ivanovich_ekimov"),
       mention("r1:Журавкино/57-1-406/1840/birth/m11/father", "egor_ivanovich_ekimov"),
       mention("r1:Журавкино/57-1-406/1840/death/m15/relative1", "egor_ivanovich_ekimov"),
       mention("r1:Журавкино/57-1-406/1840/birth/f18/godfather", "egor_ivanovich_ekimov"),
       mention("r1:Журавкино/57-1-409/1842/birth/f3/godfather", "egor_ivanovich_ekimov"))

person("matrona_ivanovna_2",
       mention("r1:Журавкино/57-6-153/1833/birth/f16/mother", "matrona_ivanovna"),
       mention("r1:Авдалово/12-1-1386/1834/household/5/member10", "matrona"),
       mention("r1:Журавкино/57-1-404/1835/birth/f7/mother", "matrona_ivanovna"),
       mention("r1:Журавкино/57-1-406/1840/birth/m11/mother", "matrona_ivanovna_ekimova"))

person("ekaterina_ivanovna_7",
       mention("r1:Авдалово/12-1-687;part-4/1816/household/4/member9", "ekaterina"),
       mention("r1:Журавкино/57-6-148/1832/birth/m25/mother", "ekaterina_ivanovna"),
       mention("r1:Авдалово/12-1-1386/1834/household/6/member2", "ekaterina"),
       mention("r1:Журавкино/57-6-168/1836/birth/m19/mother", "ekaterina_karpovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f1/godmother", "ekaterina_karpovna_ekimova"),
       mention("r1:Журавкино/57-1-406/1840/birth/m13/mother", "ekaterina_korneevna_ekimova"),
       mention("r1:Журавкино/57-6-225/1841/birth/m31/godmother", "ekaterina_korneevna_ekimova"),
       name=Name(aliases=["Карповна", "Корнеевна"]))

person("pelageja_kondratevna",
       mention("r1:Авдалово/12-1-687;part-4/1816/household/4/member6", "pelageja_kondratevna"),
       mention("r1:Авдалово/12-1-1386/1834/household/5/member5", "pelageja_kondratevna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m33/godmother", "pelageja_kondratevna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f19/godmother", "pelageja_kondratevna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f25/godmother", "pelageja_kondratevna_ekimova"),
       mention("r1:Журавкино/57-6-225/1841/birth/m38/godmother", "pelageja_kondratevna_ekimova"))

person("nikita_ivanovich_ekimov",
       mention("r1:Журавкино/57-1-405/1839/birth/f1/relative1", "nikita_ivanovich"),
       mention("r1:Журавкино/57-1-406/1840/birth/m13/father", "nikita_ivanovich_ekimov"))

person("vasilij_egorovich_ekimov",
       mention("r1:Журавкино/57-1-406/1840/birth/m11/child", "vasilij_egorovich_ekimov"),
       mention("r1:Журавкино/57-1-406/1840/death/m15/deceased", "vasilij_egorovich_ekimov"))

person("agafja_ilarionovna_ekimova",
       mention("r1:Журавкино/57-6-134/1830/birth/m43/godmother", "agafja_ilarionovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m12/godmother", "agafja_ilarionovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f15/mother", "agafja_ilarionovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f23/godmother", "agafja_ilarionovna"),
       mention("r1:Авдалово/12-1-1386/1834/household/5/member4", "agafja"),
       mention("r1:Журавкино/57-1-405/1839/birth/m9/mother", "agafja_ilarionovna_ekimova"),
       mention("r1:Журавкино/57-6-225/1841/birth/m34/mother", "agafja_ilarionovna"),
       name=Name(patronymic="Илларионовна", aliases=["Ларионовна"]),
       reject=[Reject(Name(patronymic="Иларионовна"))])

person("nikita_konstantinovich_ekimov",
       mention("r1:Журавкино/57-1-405/1839/birth/f33/father", "nikita_konstantinovich_ekimov"),
       mention("r1:Журавкино/57-1-405/1839/birth/m30/godfather", "nikita_konstantinovich_ekimov"),
       mention("r1:Журавкино/57-1-409/1842/birth/m3/father", "nikita_konstantinovich_ekimov"))

person("glikerija_matveevna_ekimova",
       mention("r1:Журавкино/57-1-405/1839/birth/f33/mother", "glikerija_matveevna_ekimova"),
       mention("r1:Журавкино/57-1-409/1842/birth/m3/mother", "glikerija_matveevna_ekimova"))

person("konon_ivanovich_ekimov",
       mention("r1:Журавкино/57-1-405/1839/marriage/11/witness1", "konon_ivanovich_ekimov"),
       mention("r1:Журавкино/57-1-406/1840/birth/f11/father", "konon_ivanovich_ekimov"),
       mention("r1:Журавкино/57-1-409/1842/marriage/15/witness3", "konon_ivanovich_ekimov"))
