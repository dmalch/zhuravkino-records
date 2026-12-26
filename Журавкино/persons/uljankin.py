# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("egor_egorovich_uljankin",
       mention("r1:Журавкино/57-1-405/1839/birth/m8/father", "egor_egorovich_uljankin"),
       mention("r1:Журавкино/57-6-225/1841/birth/m37/father", "egor_egorovich"),
       mention("r1:Журавкино/57-1-409/1842/death/m17/relative1", "egor_egorovich"))

person("feodosija_ivanovna_uljankina",
       mention("r1:Журавкино/57-1-405/1839/birth/m8/mother", "feodosija_ivanovna_uljankina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m37/mother", "feodosija_ivanovna"))
