# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("afanasij_martinovich",
       mention("r1:Журавкино/57-6-168/1836/birth/m33/father", "afanasij_martinovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f19/father", "afanasij_martinovich_melnik"))

person("kapitolina_petrovna",
       mention("r1:Журавкино/57-6-168/1836/birth/m33/mother", "kapitolina_petrovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f19/mother", "kapitolina_petrovna_melnik"))
