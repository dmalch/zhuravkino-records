# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("dmitrij_pavlovich_saskov",
       mention("r1:Журавкино/12-1-434;part-2/1811/household/5/member6", "dmitrij_pavlovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m23/father", "dmitrij_pavlovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/6в/member1", "dmitrij_pavlovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m8/father", "dmitrij_pavlovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f26/father", "dmitrij_pavlovich_saskov"))

person("pelageja_matveevna",
       mention("r1:Журавкино/57-1-391/1810/birth/f18/child", "pelageja_matveevna"),
       mention("r1:Журавкино/12-1-688/1816/household/5/member6", "pelageja_matveevna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m23/mother", "pelageja_matveevna"),
       mention("r1:Журавкино/12-1-1378/1834/household/6в/member3", "pelageja"),
       mention("r1:Журавкино/57-6-168/1836/birth/m8/mother", "pelageja_matveevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f26/mother", "pelageja_matveevna_saskova"))
