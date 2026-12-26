# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Крестил у Григория Васильевича Мещерякова и Евдокии Михайловны в Авдалове: 1832 (женская №
# ai: 19), 1839 (мужская № 2), 1841 (женская № 3), 1843 (женская № 11) и 1845 (женская № 35) годы.
# ai: Фамилию пишут «Трушин» и «Салдатов».
person("rodion_nikolaevich_trushin",
       mention("r1:Журавкино/57-6-148/1832/birth/f19/godfather", "rodion_nikolaevich"),
       mention("r1:Журавкино/57-1-405/1839/birth/m2/godfather", "rodion_nikolaevich_trushin"),
       mention("r1:Журавкино/57-1-405/1839/birth/m7/godfather", "rodion_nikolaevich_trushin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f3/godfather", "rodion_nikolaevich_saldatov"),
       mention("r1:Журавкино/57-1-409/1842/marriage/3/witness1", "rodion_nikolaevich_saldatov"),
       mention("r1:Журавкино/57-1-409/1842/marriage/6/witness1", "rodion_nikolaevich_saldatov"),
       mention("r1:Журавкино/57-1-409/1842/marriage/10/witness1", "rodion_nikolaevich_saldatov"),
       name=Name(surname="Трушин", aliases=["Салдатов"]))
