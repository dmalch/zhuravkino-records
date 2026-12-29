# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("varvara_jakovlevna_papova",
       mention("r1:Журавкино/57-6-172/1837/marriage/13/bride", "varvara_jakovlevna"),
       mention("r1:Журавкино/57-1-406/1840/birth/f24/mother", "varvara_jakovlevna_papova"),
       mention("r1:Журавкино/57-6-245/1843/birth/m14~май/mother", "varvara_jakovlevna_popova"),
       mention("r1:Журавкино/57-6-245/1843/birth/f14/mother", "varvara_jakovlevna_popova"),
       name=Name(surname="Папова"))

person("jakov_nikolaevich",
       mention("r1:Журавкино/57-6-96/1818/birth/m21/child", "jakov_nikolaevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/80/member3", "jakov_nikolaevich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/13/groom", "jakov_nikolaevich"),
       mention("r1:Журавкино/57-1-406/1840/birth/f24/father", "jakov_nikolaevich_papov"),
       mention("r1:Журавкино/57-6-245/1843/birth/m14~май/father", "jakov_nikolaevich_popov"),
       mention("r1:Журавкино/57-6-245/1843/birth/f14/father", "jakov_nikolaevich_popov"),
       mention("r1:Журавкино/12-1-1767/1850/household/90/member2", "jakov_nikolaevich"),
       name=Name(surname="Папов"))

# ai: Родилась 9.11.1840; в ревизии 1850 года (двор 90) ей 10 лет.
person("stepanida_jakovlevna_papova",
       mention("r1:Журавкино/57-1-406/1840/birth/f24/child", "stepanida_jakovlevna_papova"),
       mention("r1:Журавкино/12-1-1767/1850/household/90/member8", "stepanida_jakovlevna"))

# ai: Крещён 17.05.1843, близнец Елены; в ревизии 1850 года (двор 90) ему 8 лет, день рождения тот же.
person("semen_jakovlevich_papov",
       mention("r1:Журавкино/57-6-245/1843/birth/m14~май/child", "semen_jakovlevich_popov"),
       mention("r1:Журавкино/12-1-1767/1850/household/90/member3", "semen_jakovlevich"))
