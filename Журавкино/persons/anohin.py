# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("ekaterina_dmitrievna_anohina",
       mention("r1:Журавкино/57-6-172/1837/birth/f5/mother", "ekaterina_dmitrievna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f9/mother", "ekaterina_dmitrievna_anohina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f7/mother", "ekaterina_dmitrievna_anohina"))

person("artemij_davidovich_anohin",
       mention("r1:Журавкино/57-1-405/1839/birth/f9/father", "artemij_davidovich_anohin"),
       mention("r1:Журавкино/57-1-405/1839/birth/m25/godfather", "artemij_davidovich_anohin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f7/father", "artemij_davidovich_anohin"))
