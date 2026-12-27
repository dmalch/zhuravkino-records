# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Residence, mention, person

person("varvara_fedorovna_mescherjakova",
       mention("r1:Журавкино/57-1-405/1839/marriage/2/bride", "varvara_fedorovna_almaeva"),
       mention("r1:Журавкино/57-1-406/1840/birth/f20/mother", "varvara_fedorovna_mescherjakova"),
       mention("r1:Журавкино/57-1-409/1842/birth/f26/mother", "varvara_fedorovna"),
       name=Name(surname="Мещерякова", maiden="Алмаева"))

person("pelageja_daniilovna_almaeva",
       mention("r1:Журавкино/57-6-172/1837/birth/m5/mother", "pelageja_daniilovna_almaeva"),
       mention("r1:Журавкино/57-1-406/1840/birth/f15/mother", "pelageja_daniilovna_almaeva"))

person("stepan_zaharovich",
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/15/member13", "stepan_zaharovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m1/godfather", "stepan_zaharovich"),
       mention("r1:Журавкино/57-6-181/1838/death/m3/deceased", "stepan_zaharovich_almaev"))

person("ekaterina_timofeevna_almaeva",
       mention("r1:Журавкино/57-6-148/1832/birth/m5/mother", "ekaterina_timofeevna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/3/member10", "ekaterina"),
       mention("r1:Журавкино/57-6-168/1836/birth/m21/mother", "ekaterina_timofeevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f44/mother", "ekaterina_timofeevna_almaeva"),
       mention("r1:Журавкино/57-1-409/1842/birth/f27/mother", "ekaterina_timofeevna_almaeva"))

person("vasilij_zaharovich_almaev",
       mention("r1:Авдалово/12-1-687;part-3/1816/household/2/member12", "vasilij_zaharovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m5/father", "vasilij_zaharovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/3/member9", "vasilij_zaharovich"),
       mention("r1:Журавкино/57-1-404/1835/death/m10/relative1", "vasilij_zaharovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f9/godfather", "vasilij_zaharovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m21/father", "vasilij"),
       mention("r1:Журавкино/57-6-181/1838/birth/f24/godfather", "vasilij_zaharovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f44/father", "vasilij_zaharovich_almaev"),
       mention("r1:Журавкино/57-6-181/1838/birth/m41/godfather", "vasilij_zaharovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f37/godfather", "vasilij_zaharovich_almaev"),
       mention("r1:Журавкино/57-6-225/1841/birth/f5/godfather", "vasilij_zaharovich_almaev"),
       mention("r1:Журавкино/57-1-409/1842/marriage/3/witness4", "vasilij_zaharovich_almaev"),
       mention("r1:Журавкино/57-1-409/1842/marriage/15/witness2", "vasilij_zaharovich_almaev"),
       mention("r1:Журавкино/57-1-409/1842/birth/f27/father", "vasilij_zaharovich_almaev"),
       fixed=[Residence("Журавкино")])

person("filipp_grigorevich_almaev",
       mention("r1:Журавкино/57-6-80/1813/birth/m19/child", "filipp_grigorevich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/2/member5", "filipp_grigorevich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/2/member7", "filipp_grigorevich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m5/father", "filipp_grigorevich_almaev"),
       mention("r1:Журавкино/57-1-406/1840/birth/f15/father", "filipp_grigorevich_almaev"))

person("ksenija_kuzminichna",
       mention("r1:Журавкино/57-1-396/1819/birth/f2/child", "ksenija_kuzminichna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/8/member6", "ksenija_kuzminichna"),
       mention("r1:Журавкино/57-6-172/1837/marriage/3/bride", "ksenija_kuzminichna"),
       mention("r1:Журавкино/57-1-405/1839/birth/m31/mother", "ksenija_kuzminichna_almaeva"),
       mention("r1:Журавкино/?-?-?/1848/birth/m23/mother", "ksenija_kuzminichna_almaeva"))

person("stepan_grigorevich_almaev",
       mention("r1:Авдалово/12-1-687;part-3/1816/household/2/member6", "stepan_grigorevich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/2/member8", "stepan_grigorevich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/3/groom", "stepan_grigorevich_almaev"),
       mention("r1:Журавкино/57-1-405/1839/birth/m31/father", "stepan_grigorevich_almaev"),
       mention("r1:Журавкино/?-?-?/1848/birth/m23/father", "stepan_grigorevich_almaev"))
