# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("petr_ivanovich_baldankov",
       mention("r1:Журавкино/57-6-181/1838/birth/m40/child", "petr_ivanovich_baldankov"),
       mention("r1:Журавкино/57-1-405/1839/death/m7/deceased", "petr_ivanovich_boldankov"),
       name=Name(aliases=["Болданков"]))

person("matrona_ivanovna_baldankova",
       mention("r1:Журавкино/57-7-81/1906/birth/f1/godmother", "matrona_ivanovna_baldankova"),
       mention("r1:Журавкино/57-8-87/1909/birth/m2/godmother", "matrona_ivanovna_baldankova"))
