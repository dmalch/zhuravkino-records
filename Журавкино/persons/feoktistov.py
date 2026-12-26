# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("fekla_vasilevna",
       mention("r1:Журавкино/12-1-1385/1834/household/44/member2", "fekla"),
       mention("r1:Журавкино/57-1-404/1835/birth/f26/godmother", "fekla_vasilevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f5/godmother", "fekla_vasilevna"),
       mention("r1:Журавкино/57-1-405/1839/birth/m24/godmother", "fekla_vasilevna_feoktistova"),
       mention("r1:Журавкино/12-1-1767/1850/household/50/member7", "fekla_vasilevna"))

person("agafja_trofimovna_feoktistova",
       mention("r1:Журавкино/57-1-409/1842/birth/m14/godmother", "agafja_trofimovna_feoktistova"),
       mention("r1:Журавкино/57-1-409/1842/birth/f13/godmother", "agafja_trofimovna_feoktistova"))
