# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Reject, mention, person

person("ivan_efimovich_rotkin",
       mention("r1:Журавкино/57-6-172/1837/marriage/6/groom", "ivan_efimovich_rotkin"),
       mention("r1:Журавкино/57-1-406/1840/birth/f8/father", "ivan_efimovich"))

# ai: Из Авдалова. Дважды крестила у Ивана Ефимовича и Евдокии Андреевны, оба раза вместе с
# ai: Григорием Васильевичем: 1840 (женская № 8) и 1842 (женская № 22). В 1842 году фамилия
# ai: прочитана не полностью.
person("agafja_efimovna_rotkina",
       mention("r1:Журавкино/57-1-406/1840/birth/f8/godmother", "agafja_efimovna_rotkina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f22/godmother", "agafja_efimovna_rodina"),
       reject=[Reject(Name(surname="?родина"))])

# ai: Из Авдалова. В метрических книгах его зовут то Прохором, то Прокопием: жена Екатерина Ефимовна
# ai: и восприемники детей у обоих одни. Крещён 2.03.1813, через три дня после дня святого Прокопия;
# ai: в ревизиях 1816 и 1834 годов «Пракофий». Фамилию пишут «Роткин» и «Родин».
person("prokopij_fedorovich",
       mention("r1:Журавкино/57-6-80/1813/birth/m7/child", "prokopij_fedorovich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/6/member6", "prokopij_fedorovich"),
       mention("r1:Журавкино/57-1-402/1831/marriage/3/groom", "prohor_fedorovich"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/5/member2", "prokopij_fedorovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m12/godfather", "prokopij_fedorovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f5/father", "prohor_fedorovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m22/father", "prohor_fedorovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f8/godfather", "prohor_fedorovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f33/godfather", "prohor_fedorovich_rodin"),
       mention("r1:Журавкино/57-1-406/1840/birth/f6/father", "prokopij_fedorovich_rotkin"),
       mention("r1:Журавкино/57-1-406/1840/birth/f20/godfather", "prohor_fedorovich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/6/witness4", "prokopij_fedorovich_rotkin"),
       mention("r1:Журавкино/57-6-225/1841/birth/m9/godfather", "prokopij_fedorovich"),
       mention("r1:Журавкино/57-6-225/1841/birth/f22/father", "prohor_fedorovich"),
       mention("r1:Журавкино/57-1-409/1842/birth/m3/godfather", "prokopij_fedorovich"),
       mention("r1:Журавкино/57-1-409/1842/marriage/3/witness3", "prokopij_fedorovich_rodin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f26/godfather", "prokopij_fedorovich"),
       name=Name(given="Прокопий", surname="Роткин", aliases=["Прохор", "Родин"]))

# ai: Жена Прокопия Федоровича Роткина; венчана в 1831 году.
person("ekaterina_efimovna",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/2/member6", "ekaterina_efimovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f17/godmother", "ekaterina_efimovna"),
       mention("r1:Журавкино/57-1-402/1831/marriage/3/bride", "ekaterina_efimovna"),
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/5/member6", "ekaterina"),
       mention("r1:Журавкино/57-1-404/1835/birth/f5/mother", "ekaterina_efimovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m22/mother", "ekaterina_efimovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m41/godmother", "ekaterina_efimovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f16/godmother", "ekaterina_efimovna_rotkina"),
       mention("r1:Журавкино/57-1-405/1839/birth/f17/godmother", "ekaterina_efimovna_rotkina"),
       mention("r1:Журавкино/57-1-406/1840/birth/f6/mother", "ekaterina_efimovna_rotkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m37/godmother", "ekaterina_efimovna_rotkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/f22/mother", "ekaterina_efimovna"))
