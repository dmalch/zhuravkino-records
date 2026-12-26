# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("jakov_nikolaevich_popov",
       mention("r1:Журавкино/57-6-245/1843/birth/m14~май/father", "jakov_nikolaevich_popov"),
       mention("r1:Журавкино/57-6-245/1843/birth/f14/father", "jakov_nikolaevich_popov"))

person("varvara_jakovlevna_popova",
       mention("r1:Журавкино/57-6-245/1843/birth/m14~май/mother", "varvara_jakovlevna_popova"),
       mention("r1:Журавкино/57-6-245/1843/birth/f14/mother", "varvara_jakovlevna_popova"))
