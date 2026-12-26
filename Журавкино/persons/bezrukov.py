# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("savelij_egorovich_bezrukov",
       mention("r1:Журавкино/57-6-168/1836/birth/f23/father", "savelij_egorovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f22/father", "savelij_egorovich_bezrukov"))

person("varvara_ivanovna_bezrukova",
       mention("r1:Журавкино/57-6-168/1836/birth/f23/mother", "varvara_ivanovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f22/mother", "varvara_ivanovna_bezrukova"))
