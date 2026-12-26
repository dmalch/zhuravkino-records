# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("fekla_prokopievna",
       mention("r1:Журавкино/12-1-1378/1834/household/4/member8", "fekla"),
       mention("r1:Журавкино/57-1-404/1835/birth/m25/mother", "fekla_prokopievna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m25/mother", "fekla_prokopievna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f22/godmother", "fekla_prokopievna"),
       mention("r1:Журавкино/57-1-409/1842/birth/m12/godmother", "fekla_prokopievna_mitjushina"))
