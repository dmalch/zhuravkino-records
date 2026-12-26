# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Дочь Артемия и Евфросинии: родилась 1.09.1838 (женская № 31), умерла 1.01.1839 (женская № 1),
# ai: «полгода».
person("marfa_artemievna_bezpalova",
       mention("r1:Журавкино/57-6-181/1838/birth/f31/child", "marfa_artemievna_bezpalova"),
       mention("r1:Журавкино/57-1-405/1839/death/f1/deceased", "marfa_artemievna"))

person("jakov_romanovich_bezpalov",
       mention("r1:Журавкино/57-6-172/1837/birth/m24/child", "jakov_romanovich_bezpalov"),
       mention("r1:Журавкино/57-1-405/1839/death/m5/deceased", "jakov_romanovich_bezpalov"))
