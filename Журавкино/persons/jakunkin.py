# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Крепостной Г. Г. Слепцова, позже Варвары Слепцовой. Фамилию пишут «Якункин», «Якушкин» (1839,
# ai: мужская № 19), «Чиньчков» (1843, № 13) и «Чинчиков» (1846, женская № 16).
person("evlampij_prohorovich_jakunkin",
       mention("r1:Журавкино/57-6-148/1832/birth/m22/godfather", "evlampij_prohorovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m28/godfather", "evlampij_prohorovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m30/father", "evlampij_prohorovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f9/godfather", "evlampij_prohorovich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/14/witness1", "evlampij_prohorovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m5/father", "evlampij_prohorovich"),
       mention("r1:Журавкино/57-6-181/1838/death/m22/relative1", "evlampij_prohorovich_jakunkin"),
       mention("r1:Журавкино/57-1-405/1839/birth/m19/father", "evlampij_prohorovich_jakushkin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f23/father", "evlampij_prohorovich"),
       mention("r1:Журавкино/57-6-245/1843/marriage/13/witness3", "evlampij_prohorovich_chinchkov"),
       name=Name(surname="Якункин", aliases=["Чиньчков", "Якушкин"]))

person("ivan_evlampievich_jakunkin",
       mention("r1:Журавкино/57-6-181/1838/birth/m5/child", "ivan_evlampievich"),
       mention("r1:Журавкино/57-6-181/1838/death/m22/deceased", "ivan_evlampievich_jakunkin"))
