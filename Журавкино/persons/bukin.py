# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("feodosija_efimovna_bukina",
       mention("r1:Журавкино/57-7-81/1907/marriage/4/bride", "feodosija_efimovna_bukina"),
       mention("r1:Журавкино/57-8-87/1909/birth/m2/mother", "feodosija_efimovna_tjuzhina"))

person("sergej_ivanovich_bukin",
       mention("r1:Журавкино/57-7-81/1903/marriage/14/groom", "sergej_ivanovich_bukin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/155/person", "sergej_ivanovich_bukin"))
