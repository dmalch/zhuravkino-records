# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Residence, mention, person

person("evdokija_avdeevna",
       mention("r1:Журавкино/57-1-397/1823/birth/f18/godmother", "evdokija_avdeevna"),
       mention("r1:Журавкино/57-1-400/1828/birth/f37/godmother", "evdokija_avdeevna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m25/godmother", "evdokija_avdeevna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m19/godmother", "evdokija_avdeevna"),
       mention("r1:Журавкино/57-1-406/1840/birth/m13/godmother", "evdokija_avdeevna_demitkina"),
       fixed=[Residence("Авдалово")])
