# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("david_antonovich_gobzov",
       mention("r1:Журавкино/57-7-81/1903/birth/f54/father", "david_antonovich_gobzov"),
       mention("r1:Журавкино/57-7-81/1906/birth/f94/father", "david_antonovich_gobzov"),
       mention("r1:Журавкино/57-8-87/1909/birth/m55/father", "david_antonovich_gobzov"))

person("ksenija_gavriilovna_gobzova",
       mention("r1:Журавкино/57-7-81/1903/birth/f54/mother", "ksenija_gavriilovna_gobzova"),
       mention("r1:Журавкино/57-7-81/1905/birth/f25/godmother", "ksenija_gavriilovna_gobzova"),
       mention("r1:Журавкино/57-7-81/1906/birth/f94/mother", "ksenija_gavriilovna_gobzova"),
       mention("r1:Журавкино/57-7-81/1907/birth/f96/godmother", "ksenija_gavriilovna_gobzova"),
       mention("r1:Журавкино/57-8-87/1909/birth/m55/mother", "ksenija_gavriilovna_gobzova"))
