# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Родился в 1819 году, венчан в 1837-м. Крестил у Василия Яковлевича и Натальи Иларионовны
# ai: Пронькиных в 1836 (мужская № 36), 1839 (женская № 20) и 1841 (мужская № 28) годах.
person("fedor_nikitich",
       mention("r1:Журавкино/57-1-396/1819/birth/m10/child", "fedor_nikitich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/8/member3", "fedor_nikitich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m36/godfather", "fedor_nikitich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/9/groom", "fedor_nikitich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m41/father", "fedor_nikitich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f20/godfather", "fedor_nikitich_avdeev"),
       mention("r1:Журавкино/57-6-225/1841/birth/m28/godfather", "fedor_nikitich"))
