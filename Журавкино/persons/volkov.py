# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("agafja_petrovna_vilkova",
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/3/member6", "agafja"),
       mention("r1:Журавкино/57-1-404/1835/birth/m12/mother", "agafja_petrovna_vilkova"),
       mention("r1:Журавкино/57-1-405/1839/birth/f8/mother", "agafja_petrovna_volkova"),
       mention("r1:Журавкино/57-6-225/1841/birth/m9/mother", "agafja_petrovna_volkova"),
       name=Name(aliases=["Волкова"]))
