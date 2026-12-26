# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Reject, mention, person

person("ivan_efimovich_rotkin",
       mention("r1:Журавкино/57-6-172/1837/marriage/6/groom", "ivan_efimovich_rotkin"),
       mention("r1:Журавкино/57-1-406/1840/birth/f8/father", "ivan_efimovich"))

person("ekaterina__rotkina",
       mention("r1:Авдалово/12-1-1378;Авдалово/1834/household/5/member6", "ekaterina"),
       mention("r1:Журавкино/57-1-405/1839/birth/f16/godmother", "ekaterina_efimovna_rotkina"),
       mention("r1:Журавкино/57-1-405/1839/birth/f17/godmother", "ekaterina_efimovna_rotkina"),
       mention("r1:Журавкино/57-1-406/1840/birth/f6/mother", "ekaterina_efimovna_rotkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m37/godmother", "ekaterina_efimovna_rotkina"))

# ai: Из Авдалова. Дважды крестила у Ивана Ефимовича и Евдокии Андреевны, оба раза вместе с
# ai: Григорием Васильевичем: 1840 (женская № 8) и 1842 (женская № 22). В 1842 году фамилия
# ai: прочитана не полностью.
person("agafja_efimovna_rotkina",
       mention("r1:Журавкино/57-1-406/1840/birth/f8/godmother", "agafja_efimovna_rotkina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f22/godmother", "agafja_efimovna_rodina"),
       reject=[Reject(Name(surname="?родина"))])
