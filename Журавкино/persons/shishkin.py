# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("rodion_borisovich_shishkin",
       mention("r1:Журавкино/12-1-688/1816/household/1в/member4", "rodion_borisovich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/1/groom", "rodion_borisovich"),
       mention("r1:Журавкино/57-1-402/1831/death/f16/relative1", "rodion_borisovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m42/godfather", "rodion_borisovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/14/member1", "rodion_borisovich"),
       mention("r1:Журавкино/57-1-404/1835/death/m6/relative1", "rodion_borisovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m31/godfather", "rodion_borisovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f9/father", "rodion_borisovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m5/godfather", "rodion_borisovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f24/father", "rodion_borisovich_shishkin"),
       mention("r1:Журавкино/57-6-181/1838/death/f15/relative1", "rodion_borisovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f37/father", "rodion_borisovich_shishkin"),
       mention("r1:Журавкино/57-1-406/1840/birth/f15/godfather", "rodion_borisovich_shishkin"),
       mention("r1:Журавкино/57-1-409/1842/birth/m17/father", "rodion_borisovich_shishkin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/15/witness4", "rodion_borisovich_shyshkin"),
       mention("r1:Журавкино/57-1-409/1842/death/m11/relative1", "rodion_borisovich_shyshkin"),
       name=Name(surname="Шишкин", aliases=["Шышкин"]))

person("praskovja_ionovna_shishkina",
       mention("r1:Журавкино/57-1-400/1828/marriage/1/bride", "praskovja_ionovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m6/godmother", "praskovja_ionovna"),
       mention("r1:Журавкино/12-1-1378/1834/household/14/member3", "praskovja"),
       mention("r1:Журавкино/57-6-168/1836/birth/f9/mother", "praskovja_ionovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m20/godmother", "praskovja_ionovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f24/mother", "praskovja_ionovna_shishkina"),
       mention("r1:Журавкино/57-1-405/1839/birth/f37/mother", "praskovja_ionovna_shishkina"),
       mention("r1:Журавкино/57-1-409/1842/birth/m17/mother", "praskovja_ionovna_shishkina"))

person("evdokija_rodionovna_shishkina",
       mention("r1:Журавкино/57-6-181/1838/birth/f24/child", "evdokija_rodionovna_shishkina"),
       mention("r1:Журавкино/57-6-181/1838/death/f15/deceased", "evdokija_rodionovna"))

person("elena_borisovna_shishkina",
       mention("r1:Журавкино/12-1-688/1816/household/1в/member10", "elena_borisovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f21/godmother", "elena_borisovna_shishkina"))

# ai: Сын Родиона Борисовича Шишкина: родился 29.05.1842 (мужская № 17), умер 22.07.1842 (мужская №
# ai: 11), «3 месяца». В записи о рождении отец назван крестьянином другого помещика, Г. Г.
# ai: Слепцова: описка.
person("fedor_rodionovich_shishkin",
       mention("r1:Журавкино/57-1-409/1842/birth/m17/child", "fedor_rodionovich_shishkin"),
       mention("r1:Журавкино/57-1-409/1842/death/m11/deceased", "fedor_rodionovich_shyshkin"),
       name=Name(aliases=["Шышкин"]))
