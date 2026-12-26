# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("akilina_semenovna_nezantsova",
       mention("r1:Журавкино/57-1-405/1839/birth/m3/mother", "akilina_semenovna_nezantsova"),
       mention("r1:Журавкино/57-1-405/1839/birth/m4/mother", "akilina_semenovna_nezantsova"))

person("kuzma_ivanovich_nezantsov",
       mention("r1:Журавкино/57-1-405/1839/birth/m3/father", "kuzma_ivanovich_nezantsov"),
       mention("r1:Журавкино/57-1-405/1839/birth/m4/father", "kuzma_ivanovich_nezantsov"))
