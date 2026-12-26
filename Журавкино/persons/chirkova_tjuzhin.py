# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("matrona_ivanovna_boltankova",
       mention("r1:Журавкино/57-7-81/1903/marriage/9/bride", "matrona_ivanovna_chirkova_tjuzhina"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/106/person", "matrona_ivanovna_boltalkova"),
       name=Name(aliases=["Болталкова"]))
