# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("stepan_timofeevich_semashev",
       mention("r1:Журавкино/57-7-81/1907/birth/m34/godfather", "stepan_timofeevich_semashev"),
       mention("r1:Журавкино/57-8-87/1909/birth/f21/godfather", "stepan_timofeevich_semashev"),
       mention("r1:Журавкино/57-8-87/1914/marriage/23/groom", "stepan_timofeevich_semashev"),
       mention("r1:Журавкино/57-4-1244/1915/birth/f53/father", "stepan_timofeevich_semoshev"),
       name=Name(aliases=["Семошев"]))

person("ekaterina_andreevna_zujkova",
       mention("r1:Журавкино/57-8-87/1914/marriage/23/bride", "ekaterina_andreevna_zujkova"),
       mention("r1:Журавкино/57-4-1244/1915/birth/f53/mother", "ekaterina_andreevna_semosheva"),
       name=Name(surname="Семашева", aliases=["Семошева"]))

person("evgenija_pavlovna_semasheva",
       mention("r1:Журавкино/57-8-87/1909/birth/f96/mother", "evgenija_pavlovna_semasheva"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/647/person", "evgenija_pavlovna_semashova"),
       name=Name(aliases=["Семашова"]))

person("fedor_gavriilovich_semashev",
       mention("r1:Журавкино/57-8-87/1909/birth/f96/father", "fedor_gavriilovich_semashev"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/646/person", "fedor_gavriilovich_semashov"),
       name=Name(aliases=["Семашов"]))
