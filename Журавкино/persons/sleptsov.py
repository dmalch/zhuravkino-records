# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Known, Name, mention, person

person("anastasija_grigorevna_sleptsova",
       mention("r1:Журавкино/57-6-65/1808/birth/f18/child", "anastasija_grigorevna_sleptsova"),
       mention("r1:Журавкино/57-6-148/1832/marriage/1/bride", "anastasija_grigorevna_sleptsova"))

person("anastasija_ivanovna_sleptsova",
       mention("r1:Журавкино/57-6-96/1818/birth/f10/relative1", "anastasija_ivanovna_sleptsova"),
       mention("r1:Журавкино/57-1-396/1819/birth/f10/relative1", "anastasija_ivanovna_sleptsova"),
       mention("r1:Журавкино/57-6-114/1824/birth/m5/relative1", "anastasija_ivanovna_sleptsova"),
       mention("r1:Журавкино/57-6-118/1826/birth/f32/relative1", "anastasija_ivanovna_sleptsova"),
       mention("r1:Журавкино/57-1-400/1828/birth/m9/relative1", "anastasija_ivanovna_sleptsova"),
       mention("r1:Журавкино/57-1-400/1828/birth/m38/godmother", "anastasija_ivanovna_sleptsova"),
       known=[Known(Name(maiden="N"))])

person("anna_grigorevna_sleptsova",
       mention("r1:Журавкино/57-6-96/1818/birth/f10/godmother", "anna_grigorevna_sleptsova"),
       mention("r1:Журавкино/57-1-396/1819/birth/f10/godmother", "anna_grigorevna_sleptsova"))

person("ekaterina_grigorevna_sleptsova",
       mention("r1:Журавкино/57-6-114/1824/birth/f15/child", "ekaterina_grigorevna_sleptsova"),
       mention("r1:Журавкино/57-1-400/1828/death/f9/deceased", "ekaterina_grigorevna_sleptsova"))

person("grigorij_grigorevich_sleptsov",
       mention("r1:Журавкино/57-1-389а/1804/birth/m2/godfather", "grigorij_grigorevich_sleptsov"),
       mention("r1:Журавкино/57-6-63а/1807/birth/m1/godfather", "grigorij_grigorevich_sleptsov"),
       mention("r1:Журавкино/57-6-96/1818/birth/m15/godfather", "grigorij_grigorevich_sleptsov"),
       mention("r1:Журавкино/57-6-102/1821/birth/m5/godfather", "grigorij_grigorevich_sleptsov"),
       mention("r1:Журавкино/57-6-114/1824/birth/f15/father", "grigorij_grigorevich_sleptsov"),
       mention("r1:Журавкино/57-1-400/1828/death/f9/relative1", "grigorij_grigorevich_sleptsov"),
       mention("r1:Журавкино/57-6-134/1830/birth/m25/godfather", "grigorij_grigorevich_sleptsov"))

person("grigorij_mihajlovich_sleptsov",
       mention("r1:Журавкино/57-1-389а/1804/birth/f8/father", "grigorij_mihajlovich_sleptsov"),
       mention("r1:Журавкино/57-6-63/1806/birth/m6/father", "grigorij_mihajlovich_sleptsov"),
       mention("r1:Журавкино/57-6-65/1808/birth/f18/father", "grigorij_mihajlovich_sleptsov"),
       mention("r1:Журавкино/57-1-391/1810/birth/m2/father", "grigorij_mihajlovich_sleptsov"),
       mention("r1:Журавкино/57-1-391/1810/birth/m2/relative1", "grigorij_mihajlovich_sleptsov"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m7/father", "grigorij_mihajlovich_sleptsov"),
       mention("r1:Журавкино/57-1-395/1817/birth/m1/father", "grigorij_mihajlovich_sleptsov"),
       mention("r1:Журавкино/57-6-96/1818/death/m5/deceased", "grigorij_mihajlovich_sleptsov"),
       mention("r1:Журавкино/57-6-148/1832/marriage/1/relative1", "grigorij_mihajlovich_sleptsov"))

person("aleksej_grigorevich_sleptsov",
       mention("r1:Журавкино/57-6-63/1806/birth/m6/child", "aleksej_grigorevich_sleptsov"),
       mention("r1:Журавкино/57-6-114/1824/birth/m5/godfather", "aleksej_grigorevich_sleptsov"))

person("efim_grigorevich_sleptsov",
       mention("r1:Журавкино/57-1-395/1817/birth/m1/child", "efim_grigorevich_sleptsov"),
       mention("r1:Журавкино/57-1-400/1828/birth/m9/godfather", "efim_grigorevich_sleptsov"))

person("varvara_grigorevna_sleptsova",
       mention("r1:Журавкино/57-1-389а/1804/birth/f8/child", "varvara_grigorevna_sleptsova"),
       mention("r1:Журавкино/57-6-118/1826/birth/f32/godmother", "varvara_grigorevna_sleptsova"))

person("apollon_grigorevich_sleptsov",
       mention("r1:Журавкино/57-1-391/1810/birth/m2/godfather", "apollon_grigorevich_sleptsov"))
